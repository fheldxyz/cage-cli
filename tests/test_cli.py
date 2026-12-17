import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout

from cage_cli.__main__ import main


def run_cli(*args: str) -> str:
    with redirect_stdout(io.StringIO()) as output:
        main(args)
    return output.getvalue()


class CommandTests(unittest.TestCase):
    def test_list(self):
        self.assertIn("tutte-coxeter", run_cli("list"))

    def test_adjacency(self):
        self.assertEqual(
            run_cli("show", "K4"), "0: 1 2 3\n1: 0 2 3\n2: 0 1 3\n3: 0 1 2\n"
        )

    def test_edges(self):
        self.assertEqual(
            run_cli("show", "k4", "-f", "edges"), "0 1\n0 2\n0 3\n1 2\n1 3\n2 3\n"
        )

    def test_json(self):
        graph = json.loads(run_cli("show", "Petersen", "--format", "json"))
        self.assertEqual(graph["order"], 10)
        self.assertEqual(len(graph["edges"]), 15)

    def test_dot(self):
        dot = run_cli("show", "k3-3", "-f", "dot")
        self.assertTrue(dot.startswith('graph "k3-3" {'))
        self.assertEqual(dot.count(" -- "), 9)
        self.assertTrue(dot.endswith("}\n"))

    def test_unknown(self):
        with (
            redirect_stderr(io.StringIO()) as errors,
            self.assertRaises(SystemExit) as result,
        ):
            run_cli("show", "unknown")
        self.assertEqual(result.exception.code, 2)
        self.assertIn("Unknown cage", errors.getvalue())
