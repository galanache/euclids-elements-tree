import json
import tempfile
import unittest
from pathlib import Path
from repository.statement_repository import StatementRepository

class TestStatementRepository(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.file_path = Path(directory.name) / "test_statements.json"
        self.repository = StatementRepository(str(self.file_path))
        self.postulate = {"identifier": "P1", "title": "Postulate", "category": "postulate", "description": "A postulate.", "dependencies": []}
        self.proposition = {"identifier": "I.1", "title": "Proposition", "category": "proposition", "description": "A proposition.", "dependencies": ["P1"]}

    def _write_data(self, data):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file)

    def test_load_graph_with_forward_dependency(self):
        self._write_data([self.proposition, self.postulate])
        graph = self.repository.load_graph()
        self.assertEqual(len(graph.get_all_statements()), 2)
        self.assertEqual(graph.get_statement("I.1").title, "Proposition")
        self.assertEqual(graph.get_dependencies("I.1"), ["P1"])
        self.assertEqual(graph.get_dependencies("P1"), [])

    def test_load_empty_graph(self):
        self._write_data([])
        self.assertEqual(self.repository.load_graph().get_all_statements(), [])

    def test_invalid_file_path_type(self):
        with self.assertRaises(TypeError):
            StatementRepository(123)

    def test_empty_file_path(self):
        with self.assertRaises(ValueError):
            StatementRepository("   ")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.repository.load_graph()

    def test_invalid_json(self):
        self.file_path.write_text("{invalid JSON", encoding="utf-8")
        with self.assertRaises(json.JSONDecodeError):
            self.repository.load_graph()

    def test_non_list_root(self):
        self._write_data(self.postulate)
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_non_dictionary_entry(self):
        self._write_data([123])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_missing_required_fields(self):
        for field in self.postulate:
            with self.subTest(field=field):
                entry = self.postulate.copy()
                del entry[field]
                self._write_data([entry])
                with self.assertRaises(ValueError):
                    self.repository.load_graph()

    def test_dependencies_not_list(self):
        self.proposition["dependencies"] = "P1"
        self._write_data([self.postulate, self.proposition])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_invalid_statement_attribute(self):
        self.postulate["title"] = ""
        self._write_data([self.postulate])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_invalid_statement_attribute_type(self):
        self.postulate["title"] = 123
        self._write_data([self.postulate])
        with self.assertRaises(TypeError):
            self.repository.load_graph()

    def test_duplicate_statement_id(self):
        self._write_data([self.postulate, self.postulate])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_unknown_dependency(self):
        self._write_data([self.proposition])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_invalid_dependency_type(self):
        self.proposition["dependencies"] = [123]
        self._write_data([self.postulate, self.proposition])
        with self.assertRaises(TypeError):
            self.repository.load_graph()

    def test_duplicate_dependency(self):
        self.proposition["dependencies"] = ["P1", "P1"]
        self._write_data([self.postulate, self.proposition])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_cyclic_dependency(self):
        self.postulate["dependencies"] = ["I.1"]
        self._write_data([self.postulate, self.proposition])
        with self.assertRaises(ValueError):
            self.repository.load_graph()

    def test_load_project_data(self):
        file_path = Path(__file__).resolve().parents[1] / "data" / "euclid.json"
        graph = StatementRepository(str(file_path)).load_graph()
        self.assertEqual(graph.get_statement("P1").category, "postulate")
        self.assertEqual(graph.get_dependencies("P1"), [])
        expected_ids = {f"I.Def.{n}" for n in range(1, 24)} | {f"P{n}" for n in range(1, 6)} | {f"CN{n}" for n in range(1, 6)} | {f"I.{n}" for n in range(1, 49)}
        actual_ids = {statement.identifier for statement in graph.get_all_statements()}
        self.assertTrue(expected_ids.issubset(actual_ids))
        self.assertCountEqual(graph.get_dependencies("I.1"), ["P1", "P3", "I.Def.15", "I.Def.20", "CN1"])
        self.assertCountEqual(graph.get_dependencies("I.47"), ["I.46", "I.31", "P1", "I.Def.22", "I.14", "P4", "CN2", "I.4", "I.41"])
