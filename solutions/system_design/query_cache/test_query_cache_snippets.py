# -*- coding: utf-8 -*-

import pathlib
import re
import unittest

try:
    from .query_cache_snippets import (
        Cache,
        LinkedList,
        Node,
        QueryApi,
    )
except ImportError:
    try:
        from solutions.system_design.query_cache.query_cache_snippets import (
            Cache,
            LinkedList,
            Node,
            QueryApi,
        )
    except ImportError:
        from query_cache_snippets import Cache, LinkedList, Node, QueryApi


class ReverseIndex(object):

    def __init__(self, results):
        self.results = results
        self.queries = []

    def process_search(self, query):
        self.queries.append(query)
        return self.results


class NormalizingQueryApi(QueryApi):
    """Provide a parser because the solution leaves parsing to the reader."""

    def parse_query(self, query):
        return query.strip().lower()


class QueryApiTest(unittest.TestCase):

    def test_cache_miss_stores_results_under_normalized_query(self):
        cache = Cache(MAX_SIZE=2)
        results = ['title and snippet']
        reverse_index = ReverseIndex(results)
        api = NormalizingQueryApi(
            memory_cache=cache,
            reverse_index_service=reverse_index,
        )

        self.assertEqual(api.process_query('  SYSTEM DESIGN  '), results)
        self.assertEqual(cache.get('system design'), results)
        self.assertEqual(reverse_index.queries, ['system design'])

    def test_repeated_query_uses_cached_results(self):
        cache = Cache(MAX_SIZE=2)
        results = 'a hashable result'
        reverse_index = ReverseIndex(results)
        api = NormalizingQueryApi(cache, reverse_index)

        self.assertEqual(api.process_query('System Design'), results)
        self.assertEqual(api.process_query('system design'), results)
        self.assertEqual(reverse_index.queries, ['system design'])

    def test_empty_result_list_is_a_cache_hit(self):
        cache = Cache(MAX_SIZE=2)
        cache.set([], 'no matches')
        reverse_index = ReverseIndex(['unexpected search'])
        api = NormalizingQueryApi(cache, reverse_index)

        self.assertEqual(api.process_query('No Matches'), [])
        self.assertEqual(reverse_index.queries, [])


class CacheTest(unittest.TestCase):

    def test_lru_evicts_least_recently_used_entry(self):
        cache = Cache(MAX_SIZE=2)
        cache.set(['r1'], 'q1')
        cache.set(['r2'], 'q2')
        self.assertEqual(cache.get('q1'), ['r1'])
        cache.set(['r3'], 'q3')

        self.assertIsNone(cache.get('q2'))
        self.assertEqual(cache.get('q1'), ['r1'])
        self.assertEqual(cache.get('q3'), ['r3'])
        self.assertEqual(cache.size, 2)

    def test_updating_existing_key_refreshes_value_and_recency(self):
        cache = Cache(MAX_SIZE=2)
        cache.set(['old'], 'q1')
        cache.set(['r2'], 'q2')
        cache.set(['new'], 'q1')
        cache.set(['r3'], 'q3')

        self.assertEqual(cache.get('q1'), ['new'])
        self.assertIsNone(cache.get('q2'))
        self.assertEqual(cache.get('q3'), ['r3'])
        self.assertEqual(cache.size, 2)

    def test_single_item_zero_and_negative_capacity_caches(self):
        single = Cache(MAX_SIZE=1)
        single.set(['r1'], 'q1')
        single.set(['r2'], 'q2')
        self.assertIsNone(single.get('q1'))
        self.assertEqual(single.get('q2'), ['r2'])

        for non_positive in (0, -1):
            disabled = Cache(MAX_SIZE=non_positive)
            disabled.set(['r1'], 'q1')
            self.assertIsNone(disabled.get('q1'))
            self.assertEqual(disabled.size, 0)

    def test_linked_list_pointer_invariants(self):
        ll = LinkedList()
        ll.remove_from_tail()
        ll.move_to_front(None)
        n1, n2, n3 = Node('q1', 1), Node('q2', 2), Node('q3', 3)
        ll.append_to_front(n1)
        ll.append_to_front(n2)
        ll.append_to_front(n3)
        ll.move_to_front(n1)
        self.assertIs(ll.head, n1)
        self.assertIs(ll.tail, n2)
        self.assertIsNone(ll.head.prev)
        self.assertIsNone(ll.tail.next)

    def test_readme_snippets_execute_end_to_end(self):
        readme = pathlib.Path(__file__).with_name('README.md').read_text(encoding='utf-8')
        blocks = re.findall(r'```python\n(.*?)```', readme, re.S)
        self.assertEqual(len(blocks), 4)
        namespace = {}
        for block in blocks:
            exec(compile(block, 'query_cache/README.md', 'exec'), namespace)
        cache = namespace['Cache'](MAX_SIZE=2)
        cache.set(['r1'], 'q1')
        cache.set(['r2'], 'q2')
        cache.get('q1')
        cache.set(['r3'], 'q3')
        self.assertIsNone(cache.get('q2'))
        self.assertEqual(cache.get('q1'), ['r1'])


if __name__ == '__main__':
    unittest.main()
