"""Regression tests for repeated reachability, single-machine shortest-path, and sharded UserGraphService queries."""
from collections import deque
import contextlib
import io
import json
from pathlib import Path
import re
import unittest

try:
    from .social_graph_snippets import (
        Graph,
        LookupService,
        Person,
        PersonServer,
        State,
        UserGraphService,
    )
except ImportError:
    try:
        from solutions.system_design.social_graph.social_graph_snippets import (
            Graph,
            LookupService,
            Person,
            PersonServer,
            State,
            UserGraphService,
        )
    except ImportError:
        from social_graph_snippets import (
            Graph,
            LookupService,
            Person,
            PersonServer,
            State,
            UserGraphService,
        )


class Node:
    # Searching by identity must not require nodes to be hashable.
    __hash__ = None

    def __init__(self, key):
        self.key = key
        self.adj_nodes = {}
        self.visit_state = State.unvisited

    def connect(self, other):
        self.adj_nodes[other.key] = other


class ReachabilityTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph()
        self.a, self.b, self.c, self.d = [Node(key) for key in "abcd"]
        self.a.connect(self.b)
        self.b.connect(self.c)
        self.c.connect(self.a)

    def search(self, source, dest):
        with contextlib.redirect_stdout(io.StringIO()):
            return self.graph.bfs(source, dest)

    def test_repeated_search_finds_same_destination(self):
        self.assertTrue(self.search(self.a, self.c))
        self.assertTrue(self.search(self.a, self.c))

    def test_search_after_early_return_finds_other_destination(self):
        self.assertTrue(self.search(self.a, self.b))
        self.assertTrue(self.search(self.a, self.c))

    def test_previsited_nodes_do_not_block_new_search(self):
        self.b.visit_state = State.visited
        self.assertTrue(self.search(self.a, self.c))

    def test_search_leaves_node_states_unchanged(self):
        self.assertTrue(self.search(self.a, self.c))
        self.assertTrue(all(node.visit_state == State.unvisited for node in (self.a, self.b, self.c)))

    def test_unreachable_destination_in_cycle(self):
        self.assertFalse(self.search(self.a, self.d))
        self.assertFalse(self.search(self.a, self.d))
        self.assertTrue(self.search(self.a, self.c))

    def test_source_is_destination(self):
        self.assertTrue(self.search(self.a, self.a))

    def test_missing_endpoints(self):
        self.assertFalse(self.search(None, self.a))
        self.assertFalse(self.search(self.a, None))


class ShortestPathTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        snippet = readme.split("```python\n", 1)[1].split("```", 1)[0]
        namespace = {"Graph": Graph, "State": State, "deque": deque}
        exec(compile(snippet, "social_graph/README.md", "exec"), namespace)
        cls.graph_class = namespace["Graph"]

    def setUp(self):
        self.graph = self.graph_class()
        self.a, self.b, self.c, self.d = [Node(key) for key in "abcd"]
        self.a.connect(self.b)
        self.b.connect(self.c)
        self.c.connect(self.a)

    def test_repeated_shortest_path(self):
        self.assertEqual(self.graph.shortest_path(self.a, self.c), ["a", "b", "c"])
        self.assertEqual(self.graph.shortest_path(self.a, self.c), ["a", "b", "c"])
        self.assertEqual(Graph().shortest_path(self.a, self.c), ["a", "b", "c"])

    def test_shortest_path_after_early_return(self):
        self.assertEqual(self.graph.shortest_path(self.a, self.b), ["a", "b"])
        self.assertEqual(self.graph.shortest_path(self.a, self.c), ["a", "b", "c"])

    def test_unreachable_then_reachable(self):
        self.assertIsNone(self.graph.shortest_path(self.a, self.d))
        self.assertEqual(self.graph.shortest_path(self.a, self.c), ["a", "b", "c"])

    def test_shortest_path_leaves_node_states_unchanged(self):
        self.graph.shortest_path(self.a, self.c)
        self.assertTrue(all(node.visit_state == State.unvisited for node in (self.a, self.b, self.c)))

    def test_missing_or_identical_endpoints(self):
        self.assertIsNone(self.graph.shortest_path(None, self.a))
        self.assertIsNone(self.graph.shortest_path(self.a, None))
        self.assertEqual(self.graph.shortest_path(self.a, self.a), ["a"])


class UserGraphServiceTests(unittest.TestCase):
    def _build_service(self, lookup_cls, server_cls, person_cls, service_cls):
        lookup_service = lookup_cls()
        server_1 = server_cls()
        server_2 = server_cls()

        p100 = person_cls(100, "foo", [53, 999])
        p53 = person_cls(53, "bar", [100, 1234])
        p1234 = person_cls(1234, "baz", [53])
        p2000 = person_cls(2000, "isolated", [])

        for person in (p100, p53):
            server_1.add_person(person)
            lookup_service.lookup[person.id] = server_1
        for person in (p1234, p2000):
            server_2.add_person(person)
            lookup_service.lookup[person.id] = server_2

        return service_cls(lookup_service)

    def setUp(self):
        self.service = self._build_service(
            LookupService, PersonServer, Person, UserGraphService
        )

    def test_sharded_shortest_path_and_non_interned_ids(self):
        dest_id = int("123" + "4")
        self.assertEqual(self.service.shortest_path(100, dest_id), [100, 53, 1234])
        self.assertEqual(self.service.shortest_path(100, dest_id), [100, 53, 1234])

    def test_same_source_and_dest_by_value_equality(self):
        self.assertEqual(self.service.shortest_path(int("123" + "4"), 1234), [1234])

    def test_unreachable_or_unknown_person(self):
        self.assertIsNone(self.service.shortest_path(100, 2000))
        self.assertIsNone(self.service.shortest_path(404, 1234))
        self.assertIsNone(self.service.shortest_path(None, 1234))
        self.assertIsNone(self.service.shortest_path(100, None))

    def test_readme_distributed_snippets_and_json_parity(self):
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        blocks = [b.split("```", 1)[0] for b in readme.split("```python\n")[1:]]
        self.assertEqual(len(blocks), 5)
        namespace = {"deque": deque}
        for block in blocks[1:5]:
            exec(compile(block, "social_graph/README.md", "exec"), namespace)
        readme_service = self._build_service(
            namespace["LookupService"],
            namespace["PersonServer"],
            namespace["Person"],
            namespace["UserGraphService"],
        )
        self.assertEqual(
            readme_service.shortest_path(100, int("123" + "4")), [100, 53, 1234]
        )

        json_blocks = re.findall(r'```(?:json)?\n(\[.*?\])\n```', readme, flags=re.S)
        self.assertEqual(len(json_blocks), 1)
        self.assertEqual(len(json.loads(json_blocks[0])), 3)


if __name__ == "__main__":
    unittest.main()
