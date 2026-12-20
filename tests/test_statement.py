import unittest
from domain.statement import Statement

class TestStatement(unittest.TestCase):
    def test_valid_statement(self):
        statement = Statement("P1", "Straight line", "postulate", "Draw a straight line between two points.")
        self.assertEqual(statement.identifier, "P1")
        self.assertEqual(statement.title, "Straight line")
        self.assertEqual(statement.category, "postulate")
        self.assertEqual(statement.description, "Draw a straight line between two points.")

    def test_empty_identifier(self):
        with self.assertRaises(ValueError):
            Statement("", "Straight line", "postulate", "Draw a straight line between two points.")

    def test_invalid_identifier_type(self):
        with self.assertRaises(TypeError):
            Statement(123, "Straight line", "postulate", "Draw a straight line between two points.")

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            Statement("P1", "", "postulate", "Draw a straight line between two points.")

    def test_invalid_title_type(self):
        with self.assertRaises(TypeError):
            Statement("P1", 123, "postulate", "Draw a straight line between two points.")

    def test_empty_description(self):
        with self.assertRaises(ValueError):
            Statement("P1", "Straight line", "postulate", "")

    def test_invalid_description_type(self):
        with self.assertRaises(TypeError):
            Statement("P1", "Straight line", "postulate", 123)

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            Statement("P1", "Straight line", "banana", "Draw a straight line between two points.")

    def test_invalid_category_type(self):
        with self.assertRaises(TypeError):
            Statement("P1", "Straight line", 123, "Draw a straight line between two points.")

    def test_empty_category(self):
        with self.assertRaises(ValueError):
            Statement("P1", "Straight line", "", "Draw a straight line between two points.")

    def test_whitespace_only(self):
        with self.assertRaises(ValueError):
            Statement("   ", "Straight line", "postulate", "Draw a straight line between two points.")

    def test_all_valid_categories(self):
        for category in ["definition", "postulate", "common_notion", "proposition"]:
            statement = Statement("example", "Example", category, "Example description.")
            self.assertEqual(statement.category, category)
