import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.call_center.call_center import (  # noqa: E402
    Call,
    CallCenter,
    CallState,
    Director,
    Operator,
    Rank,
    Supervisor,
)


class CallCenterTest(unittest.TestCase):

    def test_default_call_rank_and_none_guards(self):
        default_call = Call()
        self.assertEqual(default_call.rank, Rank.OPERATOR)
        self.assertEqual(default_call.state, CallState.READY)
        with self.assertRaises(ValueError):
            Call('invalid')

        op = Operator(1, 'Op')
        sup = Supervisor(2, 'Sup')
        director = Director(3, 'Dir')
        cc = CallCenter([op], [sup], [director])

        # Idle complete/escalate and None dispatches are safe no-ops.
        op.complete_call()
        op.escalate_call()
        sup.escalate_call()
        op.take_call(None)
        cc.dispatch_call(None)
        cc.notify_call_completed(None)
        cc.notify_call_escalated(None)
        self.assertFalse(cc.dispatch_queued_call_to_newly_freed_employee(None, op))

        with self.assertRaises(NotImplementedError):
            director.escalate_call()

    def test_escalation_to_available_higher_ranks(self):
        op = Operator(1, 'Op')
        sup = Supervisor(2, 'Sup')
        director = Director(3, 'Dir')
        cc = CallCenter([op], [sup], [director])

        call = Call()
        cc.dispatch_call(call)
        self.assertIs(call.employee, op)
        self.assertEqual(call.state, CallState.IN_PROGRESS)

        op.escalate_call()
        self.assertIsNone(op.call)
        self.assertEqual(call.rank, Rank.SUPERVISOR)
        self.assertIs(call.employee, sup)
        self.assertEqual(call.state, CallState.IN_PROGRESS)

        sup.escalate_call()
        self.assertIsNone(sup.call)
        self.assertEqual(call.rank, Rank.DIRECTOR)
        self.assertIs(call.employee, director)

        director.complete_call()
        self.assertIsNone(director.call)
        self.assertIsNone(call.employee)
        self.assertEqual(call.state, CallState.COMPLETE)

    def test_queued_dispatch_avoids_head_of_line_blocking_and_handles_add_employee(self):
        op = Operator(1, 'Op')
        sup = Supervisor(2, 'Sup')
        director = Director(3, 'Dir')
        cc = CallCenter([op], [sup], [director])

        c1 = Call()
        c2 = Call(Rank.SUPERVISOR)
        c3 = Call(Rank.DIRECTOR)
        for call in (c1, c2, c3):
            cc.dispatch_call(call)

        # Queue a SUPERVISOR call ahead of an OPERATOR call.
        q_sup = Call(Rank.SUPERVISOR)
        q_op = Call(Rank.OPERATOR)
        cc.dispatch_call(q_sup)
        cc.dispatch_call(q_op)
        self.assertEqual(list(cc.queued_calls), [q_sup, q_op])

        # Escalating c1 frees op (who skips q_sup and takes q_op) and queues c1.
        op.escalate_call()
        self.assertIsNone(c1.employee)
        self.assertEqual(c1.state, CallState.READY)
        self.assertEqual(c1.rank, Rank.SUPERVISOR)
        self.assertIs(op.call, q_op)
        self.assertEqual(list(cc.queued_calls), [q_sup, c1])

        sup.complete_call()
        self.assertIs(sup.call, q_sup)
        self.assertEqual(list(cc.queued_calls), [c1])

        # Adding a new supervisor immediately drains c1 from the queue.
        sup2 = Supervisor(4, 'Sup2')
        cc.add_employee(sup2)
        self.assertIs(sup2.call, c1)
        self.assertEqual(len(cc.queued_calls), 0)

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'call_center.py').read_text(encoding='utf-8')
        nb_raw = (here / 'call_center.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        constraints_md = ''.join(nb['cells'][2]['source'])
        self.assertNotIn('is no available', constraints_md)
        self.assertIn('If there are no available operators', constraints_md)
        self.assertIn('If there are no available supervisors', constraints_md)

        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile call_center.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'call_center.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()
