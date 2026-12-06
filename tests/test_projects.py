"""Small standard-library tests for portfolio logic.

Run: python -m unittest discover -s tests -v
"""
import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load_module(name, relative_path):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


graph = load_module("graph_project", "projects/social-graph-explorer/main.py")
records = load_module("lap_project", "projects/lap-time-records/main.py")


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "Alice": {"Bob", "Charlie"},
            "Bob": {"Alice"},
            "Charlie": {"Alice", "David"},
            "David": {"Charlie"},
            "Isolated": set(),
        }

    def test_friends_of_friends(self):
        self.assertEqual(graph.potential_connections("Bob", self.graph), {"Charlie"})

    def test_shortest_distance(self):
        self.assertEqual(graph.shortest_distance("Bob", "David", self.graph), 3)
        self.assertIsNone(graph.shortest_distance("Bob", "Isolated", self.graph))

    def test_connections_are_symmetric(self):
        network = {}
        graph.add_connection(network, "A", "B")
        self.assertIn("B", network["A"])
        self.assertIn("A", network["B"])


class RecordTests(unittest.TestCase):
    def test_text_file_roundtrip(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "records.txt")
            original = [("10", 23), ("20", 29)]
            records.write_data(original, path)
            self.assertEqual(records.read_data(path), original)

    def test_incomplete_record(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.txt"
            path.write_text("10\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                records.read_data(str(path))


if __name__ == "__main__":
    unittest.main()
