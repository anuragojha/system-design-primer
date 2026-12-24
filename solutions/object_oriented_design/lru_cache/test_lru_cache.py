import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.lru_cache.lru_cache import (  # noqa: E402
    Cache,
    LinkedList,
    Node,
)


class LruCacheTest(unittest.TestCase):

    def test_invalid_and_zero_capacity(self):
        with self.assertRaises(ValueError):
            Cache(-1)
        with self.assertRaises(TypeError):
            Cache(True)
        with self.assertRaises(TypeError):
            Cache(1.5)

        zero_cache = Cache(0)
        zero_cache.set('results', 'query')
        self.assertEqual(zero_cache.size, 0)
        self.assertIsNone(zero_cache.get('query'))
        self.assertIsNone(zero_cache.linked_list.head)
        self.assertIsNone(zero_cache.linked_list.tail)

    def test_single_capacity_eviction_and_update(self):
        cache = Cache(1)
        cache.set('r1', 'q1')
        self.assertEqual(cache.get('q1'), 'r1')
        cache.set('r1_updated', 'q1')
        self.assertEqual(cache.get('q1'), 'r1_updated')
        self.assertEqual(cache.size, 1)

        cache.set('r2', 'q2')
        self.assertIsNone(cache.get('q1'))
        self.assertEqual(cache.get('q2'), 'r2')
        self.assertEqual(cache.size, 1)

    def test_lru_ordering_on_get_and_set(self):
        cache = Cache(3)
        cache.set('r1', 'q1')
        cache.set('r2', 'q2')
        cache.set('r3', 'q3')

        # Promote q1 (tail -> head), then update q2 (middle -> head).
        # Order from head to tail becomes: q2, q1, q3 (q3 is LRU).
        self.assertEqual(cache.get('q1'), 'r1')
        cache.set('r2_new', 'q2')
        cache.set('r4', 'q4')

        self.assertIsNone(cache.get('q3'))
        self.assertEqual(cache.get('q1'), 'r1')
        self.assertEqual(cache.get('q2'), 'r2_new')
        self.assertEqual(cache.get('q4'), 'r4')

    def test_query_api_signature_and_falsy_results(self):
        cache = Cache(2)
        cache.set([], 'empty_query')
        self.assertEqual(cache.get('empty_query'), [])

    def test_linked_list_operations(self):
        ll = LinkedList()
        self.assertIsNone(ll.remove_from_tail())
        ll.append_to_front(None)
        ll.move_to_front(None)

        n1 = Node('q1', 'r1')
        n2 = Node('q2', 'r2')
        n3 = Node('q3', 'r3')
        ll.append_to_front(n1)
        ll.append_to_front(n2)
        ll.append_to_front(n3)

        # Current order: n3 <-> n2 <-> n1
        ll.move_to_front(n2)
        self.assertIs(ll.head, n2)
        self.assertIs(ll.tail, n1)
        ll.move_to_front(n1)
        self.assertIs(ll.head, n1)
        self.assertIs(ll.tail, n3)

        removed = ll.remove_from_tail()
        self.assertIs(removed, n3)
        self.assertIsNone(removed.prev)
        self.assertIsNone(removed.next)

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'lru_cache.py').read_text(encoding='utf-8')
        nb_raw = (here / 'lru_cache.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile lru_cache.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'lru_cache.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()
