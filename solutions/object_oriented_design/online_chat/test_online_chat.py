import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.online_chat.online_chat import (  # noqa: E402
    Chat,
    GroupChat,
    PrivateChat,
    RequestStatus,
    User,
    UserService,
)


class OnlineChatTest(unittest.TestCase):

    def test_chat_abc_and_private_chat_invariants(self):
        with self.assertRaises(TypeError):
            Chat(1)
        with self.assertRaises(ValueError):
            GroupChat(1, max_member=0)
        with self.assertRaises(ValueError):
            GroupChat(1, max_member=-2)

        alice = User(1, 'Alice', 'h1')
        bob = User(2, 'Bob', 'h2')
        charlie = User(3, 'Charlie', 'h3')

        with self.assertRaises(ValueError):
            PrivateChat(10, alice, alice)
        with self.assertRaises(ValueError):
            PrivateChat(10, alice, User(1, 'AliceClone', 'h1'))
        with self.assertRaises(ValueError):
            PrivateChat(10, alice, None)

        private_chat = PrivateChat(10, alice, bob)
        self.assertEqual(private_chat.users, [alice, bob])
        self.assertIs(alice.friend_ids_to_private_chats[2], private_chat)
        self.assertIs(bob.friend_ids_to_private_chats[1], private_chat)

        with self.assertRaises(ValueError):
            private_chat.add_user(charlie)
        with self.assertRaises(ValueError):
            private_chat.remove_user(alice)

    def test_group_chat_deduplication_capacity_and_sync(self):
        alice = User(1, 'Alice', 'h1')
        bob = User(2, 'Bob', 'h2')
        charlie = User(3, 'Charlie', 'h3')

        group = GroupChat(20, max_member=2)
        group.add_user(alice)
        group.add_user(alice)  # Duplicate add is ignored.
        self.assertEqual(len(group.users), 1)
        self.assertIs(alice.group_chats_by_id[20], group)

        group.add_user(bob)
        with self.assertRaises(OverflowError):
            group.add_user(charlie)
        self.assertNotIn(20, charlie.group_chats_by_id)

        group.remove_user(bob)
        self.assertNotIn(20, bob.group_chats_by_id)
        group.remove_user(bob)  # Removing absent user is a safe no-op.

    def test_user_service_friend_requests_messaging_and_removal(self):
        svc = UserService()
        alice = svc.add_user(1, 'Alice', 'h1')
        bob = svc.add_user(2, 'Bob', 'h2')
        charlie = svc.add_user(3, 'Charlie', 'h3')

        with self.assertRaises(ValueError):
            svc.add_user(1, 'Duplicate', 'h')
        with self.assertRaises(ValueError):
            svc.add_friend_request(1, 1)

        req_ab = svc.add_friend_request(1, 2)
        self.assertEqual(req_ab.request_status, RequestStatus.UNREAD)
        svc.approve_friend_request(1, 2)
        self.assertEqual(req_ab.request_status, RequestStatus.ACCEPTED)
        self.assertIn(2, alice.friends_by_id)
        self.assertIn(1, bob.friends_by_id)

        req_ac = alice.send_friend_request(3)
        svc.reject_friend_request(1, 3)
        self.assertEqual(req_ac.request_status, RequestStatus.REJECTED)
        self.assertNotIn(3, alice.friends_by_id)

        msg = alice.message_user(2, 'Hello Bob')
        self.assertEqual(msg.message, 'Hello Bob')
        self.assertEqual(len(bob.friend_ids_to_private_chats[1].messages), 1)

        group = GroupChat(99)
        group.add_user(alice)
        group.add_user(bob)
        bob.message_group(99, 'Hi group')
        self.assertEqual(len(group.messages), 1)

        with self.assertRaises(KeyError):
            charlie.message_group(99, 'Not a member')

        svc.remove_user(2)
        self.assertNotIn(2, svc.users_by_id)
        self.assertNotIn(2, alice.friends_by_id)
        self.assertNotIn(2, alice.friend_ids_to_private_chats)
        self.assertNotIn(bob, group.users)

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'online_chat.py').read_text(encoding='utf-8')
        nb_raw = (here / 'online_chat.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile online_chat.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'online_chat.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()
