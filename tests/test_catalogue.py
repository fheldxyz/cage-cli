import unittest
from collections import deque

from cage_cli import Cage, get_cage, list_cages


def shortest_cycle(graph: Cage) -> int:
    # Remove each edge in turn and find the shortest path between its endpoints.
    lengths = []
    for start, end in graph.edges:
        queue = deque([(start, 0)])
        seen = {start}
        while queue:
            u, distance = queue.popleft()
            if u == end:
                lengths.append(distance + 1)
                break
            for v in graph.adjacency[u]:
                if v not in seen and (u, v) != (start, end):
                    seen.add(v)
                    queue.append((v, distance + 1))
    return min(lengths)


class CatalogueTests(unittest.TestCase):
    def test_cubic_cages(self):
        expected = {
            "k4": (3, 4),
            "k3-3": (4, 6),
            "petersen": (5, 10),
            "heawood": (6, 14),
            "mcgee": (7, 24),
            "tutte-coxeter": (8, 30),
        }
        self.assertEqual([graph.name for graph in list_cages()], list(expected))
        for name, (girth, order) in expected.items():
            with self.subTest(name=name):
                graph = get_cage(name)
                self.assertEqual(graph.order, order)
                self.assertEqual(graph.degree, 3)
                self.assertEqual(graph.girth, girth)
                self.assertEqual(len(graph.edges), 3 * order // 2)
                for u, row in enumerate(graph.adjacency):
                    self.assertEqual(len(row), 3)
                    self.assertEqual(row, tuple(sorted(set(row))))
                    self.assertNotIn(u, row)
                    for v in row:
                        self.assertIn(v, range(order))
                        self.assertIn(u, graph.adjacency[v])
                reached = {0}
                pending = [0]
                while pending:
                    new = set(graph.adjacency[pending.pop()]) - reached
                    reached.update(new)
                    pending.extend(new)
                self.assertEqual(len(reached), order)
                self.assertEqual(shortest_cycle(graph), girth)

    def test_lookup(self):
        self.assertEqual(get_cage(" McGee ").name, "mcgee")
        with self.assertRaises(ValueError):
            get_cage("unknown")
