import json
from domain.statement import Statement
from domain.dependency_graph import DependencyGraph

class StatementRepository:
    """Load mathematical statements and their dependencies from a JSON file."""

    def __init__(self, file_path: str):
        """Store a non-blank string path, raising TypeError or ValueError if invalid."""
        if not isinstance(file_path, str):
            raise TypeError("The file path must be a string.")
        if not file_path.strip():
            raise ValueError("The file path cannot be empty.")
        self._file_path = file_path

    def _read_data(self) -> list:
        """Read and decode the JSON file, requiring a list at the top level.

        Raise OSError for file access errors, JSONDecodeError for invalid JSON or ValueError for a non-list root.
        """
        with open(self._file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("Expected a list of statements.")
        return data

    @staticmethod
    def _validate_entry(entry: dict):
        """Require a dictionary with every necessary field and a list of dependencies.

        Raise ValueError if the entry does not meet the required structure.
        """
        if not isinstance(entry, dict):
            raise ValueError("Each statement must be a dictionary.")
        required_fields = ["identifier", "title", "category", "description", "dependencies"]
        for field in required_fields:
            if field not in entry:
                raise ValueError(f"Missing field: {field}")
        if not isinstance(entry["dependencies"], list):
            raise ValueError("Dependencies must be a list.")

    def load_graph(self) -> DependencyGraph:
        """Build and return a validated dependency graph, regardless of record order.

        Load all statements before adding their dependencies. Propagate file,
        format and domain validation errors instead of returning an incomplete graph.
        """
        data = self._read_data()
        graph = DependencyGraph()
        for entry in data:
            self._validate_entry(entry)
            statement = Statement(entry["identifier"], entry["title"], entry["category"], entry["description"])
            graph.add_statement(statement)
        for entry in data:
            for dependency in entry["dependencies"]:
                graph.add_dependency(entry["identifier"], dependency)
        return graph
