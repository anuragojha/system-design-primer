from abc import ABCMeta, abstractmethod
from collections import deque
from enum import Enum


class Rank(Enum):

    OPERATOR = 0
    SUPERVISOR = 1
    DIRECTOR = 2


class Employee(metaclass=ABCMeta):

    def __init__(self, employee_id, name, rank, call_center=None):
        self.employee_id = employee_id
        self.name = name
        self.rank = rank
        self.call = None
        self.call_center = call_center

    def set_call_center(self, call_center):
        self.call_center = call_center

    def take_call(self, call):
        """Assume the employee will always successfully take the call."""
        if call is None:
            return
        self.call = call
        self.call.employee = self
        self.call.state = CallState.IN_PROGRESS

    def complete_call(self):
        if self.call is None:
            return
        call = self.call
        call.state = CallState.COMPLETE
        self.call = None
        if self.call_center is not None:
            self.call_center.notify_call_completed(call)
        else:
            call.employee = None

    @abstractmethod
    def escalate_call(self):
        pass

    def _escalate_call(self):
        if self.call is None:
            return
        call = self.call
        call.state = CallState.READY
        self.call = None
        if self.call_center is not None:
            self.call_center.notify_call_escalated(call)
        else:
            call.employee = None


class Operator(Employee):

    def __init__(self, employee_id, name, call_center=None):
        super(Operator, self).__init__(employee_id, name, Rank.OPERATOR, call_center)

    def escalate_call(self):
        if self.call is None:
            return
        self.call.rank = Rank.SUPERVISOR
        self._escalate_call()


class Supervisor(Employee):

    def __init__(self, employee_id, name, call_center=None):
        super(Supervisor, self).__init__(employee_id, name, Rank.SUPERVISOR, call_center)

    def escalate_call(self):
        if self.call is None:
            return
        self.call.rank = Rank.DIRECTOR
        self._escalate_call()


class Director(Employee):

    def __init__(self, employee_id, name, call_center=None):
        super(Director, self).__init__(employee_id, name, Rank.DIRECTOR, call_center)

    def escalate_call(self):
        raise NotImplementedError('Directors must be able to handle any call')


class CallState(Enum):

    READY = 0
    IN_PROGRESS = 1
    COMPLETE = 2


class Call(object):

    def __init__(self, rank=Rank.OPERATOR):
        if rank not in (Rank.OPERATOR, Rank.SUPERVISOR, Rank.DIRECTOR):
            raise ValueError('Invalid call rank: {}'.format(rank))
        self.state = CallState.READY
        self.rank = rank
        self.employee = None


class CallCenter(object):

    def __init__(self, operators, supervisors, directors):
        self.operators = list(operators)
        self.supervisors = list(supervisors)
        self.directors = list(directors)
        self.queued_calls = deque()
        for employee in self.operators + self.supervisors + self.directors:
            employee.set_call_center(self)

    def add_employee(self, employee):
        if employee is None:
            raise ValueError('Employee cannot be None')
        if employee.rank == Rank.OPERATOR:
            self.operators.append(employee)
        elif employee.rank == Rank.SUPERVISOR:
            self.supervisors.append(employee)
        elif employee.rank == Rank.DIRECTOR:
            self.directors.append(employee)
        else:
            raise ValueError('Invalid employee rank: {}'.format(employee.rank))
        employee.set_call_center(self)
        self._dispatch_next_queued_call(employee)

    def dispatch_call(self, call):
        if call is None:
            return
        if call.rank not in (Rank.OPERATOR, Rank.SUPERVISOR, Rank.DIRECTOR):
            raise ValueError('Invalid call rank: {}'.format(call.rank))
        employee = None
        if call.rank == Rank.OPERATOR:
            employee = self._dispatch_call(call, self.operators)
        if call.rank in (Rank.OPERATOR, Rank.SUPERVISOR) and employee is None:
            employee = self._dispatch_call(call, self.supervisors)
        if employee is None:
            employee = self._dispatch_call(call, self.directors)
        if employee is None:
            self.queued_calls.append(call)

    def _dispatch_call(self, call, employees):
        for employee in employees:
            if employee.call is None:
                employee.take_call(call)
                return employee
        return None

    def notify_call_escalated(self, call):
        if call is None:
            return
        previous_employee = call.employee
        if previous_employee is not None and previous_employee.call is call:
            previous_employee.call = None
        call.employee = None
        call.state = CallState.READY
        self.dispatch_call(call)
        if previous_employee is not None:
            self._dispatch_next_queued_call(previous_employee)

    def notify_call_completed(self, call):
        if call is None:
            return
        previous_employee = call.employee
        if previous_employee is not None and previous_employee.call is call:
            previous_employee.call = None
        call.employee = None
        call.state = CallState.COMPLETE
        if previous_employee is not None:
            self._dispatch_next_queued_call(previous_employee)

    def dispatch_queued_call_to_newly_freed_employee(self, call, employee):
        if call is None or employee is None or employee.call is not None:
            return False
        if employee.rank.value < call.rank.value:
            return False
        if call in self.queued_calls:
            self.queued_calls.remove(call)
        employee.take_call(call)
        return True

    def _dispatch_next_queued_call(self, employee):
        if employee is None or employee.call is not None:
            return
        for queued_call in list(self.queued_calls):
            if self.dispatch_queued_call_to_newly_freed_employee(queued_call, employee):
                return
