from abc import ABCMeta
from datetime import datetime, timezone
from enum import Enum
import itertools


class UserService(object):

    def __init__(self):
        self.users_by_id = {}  # key: user id, value: User

    def add_user(self, user_id, name, pass_hash):
        if user_id in self.users_by_id:
            raise ValueError('User already exists: {}'.format(user_id))
        user = User(user_id, name, pass_hash)
        user._user_service = self
        self.users_by_id[user_id] = user
        return user

    def remove_user(self, user_id):
        user = self.users_by_id.pop(user_id, None)
        if user is None:
            raise KeyError('User not found: {}'.format(user_id))
        for friend in list(user.friends_by_id.values()):
            friend.friends_by_id.pop(user_id, None)
            friend.friend_ids_to_private_chats.pop(user_id, None)
        for other_id in list(user.sent_friend_requests_by_friend_id):
            other = self.users_by_id.get(other_id)
            if other is not None:
                other.received_friend_requests_by_friend_id.pop(user_id, None)
        for other_id in list(user.received_friend_requests_by_friend_id):
            other = self.users_by_id.get(other_id)
            if other is not None:
                other.sent_friend_requests_by_friend_id.pop(user_id, None)
        for group_chat in list(user.group_chats_by_id.values()):
            if user in group_chat.users:
                group_chat.remove_user(user)
        user._user_service = None

    def add_friend_request(self, from_user_id, to_user_id):
        if from_user_id == to_user_id:
            raise ValueError('Cannot send a friend request to yourself')
        from_user = self.users_by_id[from_user_id]
        to_user = self.users_by_id[to_user_id]
        request = AddRequest(
            from_user_id,
            to_user_id,
            RequestStatus.UNREAD,
            datetime.now(timezone.utc),
        )
        from_user.send_friend_request(to_user_id, request)
        to_user.receive_friend_request(from_user_id, request)
        return request

    def approve_friend_request(self, from_user_id, to_user_id):
        from_user = self.users_by_id[from_user_id]
        to_user = self.users_by_id[to_user_id]
        to_user.approve_friend_request(from_user_id)
        from_user.friends_by_id[to_user_id] = to_user
        to_user.friends_by_id[from_user_id] = from_user

    def reject_friend_request(self, from_user_id, to_user_id):
        to_user = self.users_by_id[to_user_id]
        to_user.reject_friend_request(from_user_id)


class User(object):

    _id_counter = itertools.count(1)

    def __init__(self, user_id, name, pass_hash):
        self.user_id = user_id
        self.name = name
        self.pass_hash = pass_hash
        self.friends_by_id = {}  # key: friend id, value: User
        self.friend_ids_to_private_chats = {}  # key: friend id, value: PrivateChat
        self.group_chats_by_id = {}  # key: chat id, value: GroupChat
        self.received_friend_requests_by_friend_id = {}  # key: friend id, value: AddRequest
        self.sent_friend_requests_by_friend_id = {}  # key: friend id, value: AddRequest
        self._user_service = None

    def message_user(self, friend_id, message):
        friend = self.friends_by_id.get(friend_id)
        if friend is None:
            raise KeyError('Friend not found: {}'.format(friend_id))
        chat = self.friend_ids_to_private_chats.get(friend_id)
        if chat is None:
            chat = PrivateChat(next(self._id_counter), self, friend)
        msg = (
            message
            if isinstance(message, Message)
            else Message(next(self._id_counter), message, datetime.now(timezone.utc))
        )
        chat.messages.append(msg)
        return msg

    def message_group(self, group_id, message):
        chat = self.group_chats_by_id.get(group_id)
        if chat is None or self not in chat.users:
            raise KeyError('Group chat not found: {}'.format(group_id))
        msg = (
            message
            if isinstance(message, Message)
            else Message(next(self._id_counter), message, datetime.now(timezone.utc))
        )
        chat.messages.append(msg)
        return msg

    def send_friend_request(self, friend_id, request=None):
        if friend_id == self.user_id:
            raise ValueError('Cannot send a friend request to yourself')
        if request is None:
            if self._user_service is not None:
                return self._user_service.add_friend_request(self.user_id, friend_id)
            request = AddRequest(
                self.user_id,
                friend_id,
                RequestStatus.UNREAD,
                datetime.now(timezone.utc),
            )
        self.sent_friend_requests_by_friend_id[friend_id] = request
        return request

    def receive_friend_request(self, friend_id, request=None):
        if friend_id == self.user_id:
            raise ValueError('Cannot receive a friend request from yourself')
        if request is None:
            request = AddRequest(
                friend_id,
                self.user_id,
                RequestStatus.UNREAD,
                datetime.now(timezone.utc),
            )
        self.received_friend_requests_by_friend_id[friend_id] = request
        return request

    def approve_friend_request(self, friend_id):
        request = self.received_friend_requests_by_friend_id.get(friend_id)
        if request is None:
            raise KeyError('Friend request not found from: {}'.format(friend_id))
        request.request_status = RequestStatus.ACCEPTED
        if self._user_service is not None and friend_id in self._user_service.users_by_id:
            friend = self._user_service.users_by_id[friend_id]
            self.friends_by_id[friend_id] = friend
            friend.friends_by_id[self.user_id] = self

    def reject_friend_request(self, friend_id):
        request = self.received_friend_requests_by_friend_id.get(friend_id)
        if request is None:
            raise KeyError('Friend request not found from: {}'.format(friend_id))
        request.request_status = RequestStatus.REJECTED


class Chat(metaclass=ABCMeta):

    def __init__(self, chat_id, max_member=None):
        if type(self) is Chat:
            raise TypeError("Can't instantiate abstract class Chat")
        if max_member is not None:
            if isinstance(max_member, bool) or not isinstance(max_member, int) or max_member <= 0:
                raise ValueError('max_member must be a positive integer')
        self.chat_id = chat_id
        self.max_member = max_member
        self.users = []
        self.messages = []

    def add_user(self, user):
        if user is None:
            raise ValueError('User cannot be None')
        if user in self.users or any(u.user_id == user.user_id for u in self.users):
            return
        if self.max_member is not None and len(self.users) >= self.max_member:
            raise OverflowError('Chat has reached maximum capacity of {}'.format(self.max_member))
        self.users.append(user)

    def remove_user(self, user):
        if user in self.users:
            self.users.remove(user)


class PrivateChat(Chat):

    def __init__(self, chat_id, first_user, second_user):
        if (
            first_user is None
            or second_user is None
            or first_user == second_user
            or first_user.user_id == second_user.user_id
        ):
            raise ValueError('PrivateChat requires two distinct users')
        super(PrivateChat, self).__init__(chat_id, max_member=2)
        super(PrivateChat, self).add_user(first_user)
        super(PrivateChat, self).add_user(second_user)
        first_user.friend_ids_to_private_chats[second_user.user_id] = self
        second_user.friend_ids_to_private_chats[first_user.user_id] = self

    def add_user(self, user):
        raise ValueError('Cannot add users to an existing PrivateChat')

    def remove_user(self, user):
        raise ValueError('Cannot remove users from a PrivateChat')


class GroupChat(Chat):

    def add_user(self, user):
        super(GroupChat, self).add_user(user)
        if user in self.users:
            user.group_chats_by_id[self.chat_id] = self

    def remove_user(self, user):
        super(GroupChat, self).remove_user(user)
        if user is not None:
            user.group_chats_by_id.pop(self.chat_id, None)


class Message(object):

    def __init__(self, message_id, message, timestamp):
        self.message_id = message_id
        self.message = message
        self.timestamp = timestamp


class AddRequest(object):

    def __init__(self, from_user_id, to_user_id, request_status, timestamp):
        self.from_user_id = from_user_id
        self.to_user_id = to_user_id
        self.request_status = request_status
        self.timestamp = timestamp


class RequestStatus(Enum):

    UNREAD = 0
    READ = 1
    ACCEPTED = 2
    REJECTED = 3
