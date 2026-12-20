import unittest
from domain.dependency_graph import DependencyGraph
from domain.statement import Statement

class TestDependencyGraph(unittest.TestCase):
    def setUp(self):
        self.graph = DependencyGraph()
        self.a = Statement("A", "Statement A", "postulate", "Example statement A.")
        self.b = Statement("B", "Statement B", "proposition", "Example statement B.")
        self.c = Statement("C", "Statement C", "proposition", "Example statement C.")
        self.d = Statement("D", "Statement D", "proposition", "Example statement D.")
        for statement in [self.a, self.b, self.c, self.d]:
            self.graph.add_statement(statement)

    def test_empty_graph(self):
        self.assertEqual(DependencyGraph().get_all_statements(), [])

    def test_add_and_get_statement(self):
        self.assertIs(self.graph.get_statement("A"), self.a)
        self.assertEqual(self.graph.get_dependencies("A"), [])

    def test_add_invalid_statement_type(self):
        with self.assertRaises(TypeError):
            self.graph.add_statement("E")
        self.assertEqual(len(self.graph.get_all_statements()), 4)

    def test_duplicate_statement(self):
        self.graph.add_dependency("B", "A")
        with self.assertRaises(ValueError):
            self.graph.add_statement(Statement("B", "Other title", "proposition", "Other text."))
        self.assertIs(self.graph.get_statement("B"), self.b)
        self.assertEqual(self.graph.get_dependencies("B"), ["A"])

    def test_get_unknown_statement(self):
        with self.assertRaises(ValueError):
            self.graph.get_statement("E")

    def test_get_statement_invalid_identifier_type(self):
        with self.assertRaises(TypeError):
            self.graph.get_statement([])

    def test_get_all_statements(self):
        self.assertEqual(self.graph.get_all_statements(), [self.a, self.b, self.c, self.d])

    def test_get_all_statements_returns_new_list(self):
        statements = self.graph.get_all_statements()
        statements.clear()
        self.assertEqual(len(self.graph.get_all_statements()), 4)

    def test_add_multiple_dependencies(self):
        self.graph.add_dependency("C", "A")
        self.graph.add_dependency("C", "B")
        self.assertEqual(self.graph.get_dependencies("C"), ["A", "B"])
        self.assertEqual(self.graph.get_dependencies("A"), [])

    def test_get_direct_dependencies_only(self):
        self.graph.add_dependency("B", "A")
        self.graph.add_dependency("C", "B")
        self.assertEqual(self.graph.get_dependencies("C"), ["B"])

    def test_get_dependencies_returns_copy(self):
        self.graph.add_dependency("B", "A")
        dependencies = self.graph.get_dependencies("B")
        dependencies.append("C")
        self.assertEqual(self.graph.get_dependencies("B"), ["A"])

    def test_get_dependencies_unknown_statement(self):
        with self.assertRaises(ValueError):
            self.graph.get_dependencies("E")

    def test_get_dependencies_invalid_type(self):
        with self.assertRaises(TypeError):
            self.graph.get_dependencies(123)

    def test_add_dependency_unknown_statement(self):
        with self.assertRaises(ValueError):
            self.graph.add_dependency("E", "A")

    def test_add_dependency_unknown_prerequisite(self):
        with self.assertRaises(ValueError):
            self.graph.add_dependency("B", "E")
        self.assertEqual(self.graph.get_dependencies("B"), [])

    def test_add_dependency_invalid_identifier_types(self):
        with self.assertRaises(TypeError):
            self.graph.add_dependency(123, "A")
        with self.assertRaises(TypeError):
            self.graph.add_dependency("B", 123)

    def test_duplicate_dependency(self):
        self.graph.add_dependency("B", "A")
        with self.assertRaises(ValueError):
            self.graph.add_dependency("B", "A")
        self.assertEqual(self.graph.get_dependencies("B"), ["A"])

    def test_self_dependency(self):
        with self.assertRaises(ValueError):
            self.graph.add_dependency("A", "A")
        self.assertEqual(self.graph.get_dependencies("A"), [])

    def test_direct_cycle(self):
        self.graph.add_dependency("B", "A")
        with self.assertRaises(ValueError):
            self.graph.add_dependency("A", "B")
        self.assertEqual(self.graph.get_dependencies("A"), [])

    def test_indirect_cycle(self):
        self.graph.add_dependency("B", "A")
        self.graph.add_dependency("C", "B")
        with self.assertRaises(ValueError):
            self.graph.add_dependency("A", "C")
        self.assertEqual(self.graph.get_dependencies("A"), [])
        self.assertEqual(self.graph.get_dependencies("C"), ["B"])

    def test_shared_prerequisite_does_not_create_cycle(self):
        self.graph.add_dependency("B", "A")
        self.graph.add_dependency("C", "A")
        self.graph.add_dependency("C", "B")
        self.graph.add_dependency("D", "C")
        self.assertEqual(self.graph.get_dependencies("D"), ["C"])
