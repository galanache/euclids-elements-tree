from domain.statement import Statement

class DependencyGraph:
    """Store mathematical statements and their direct dependencies as a DAG."""

    def __init__(self):
        """Initialize an empty graph with no statements or dependencies."""
        self._statements: dict[str, Statement] = {}
        self._dependencies: dict[str, list[str]] = {} # the list of nodes on which the current node depends on

    def add_statement(self, statement: Statement):
        """Add a statement with no dependencies.

        Raise TypeError if statement is not a Statement, or ValueError if its ID already exists.
        """
        if not isinstance(statement, Statement):
            raise TypeError("Expected a Statement object.")
        if statement.identifier in self._statements:
            raise ValueError("A statement with this identifier already exists.")
        self._statements[statement.identifier] = statement
        self._dependencies[statement.identifier] = []

    def _validate_identifier(self, identifier: str):
        """Raise TypeError for a non-string ID or ValueError for an ID not in the graph."""
        if not isinstance(identifier, str):
            raise TypeError("The identifier must be a string.")
        if identifier not in self._statements:
            raise ValueError("Statement doesn't exist.")

    def get_statement(self, identifier: str) -> Statement:
        """Return the statement with the given ID, raising TypeError or ValueError for invalid IDs."""
        self._validate_identifier(identifier)
        return self._statements[identifier]

    def _has_dependency_path(self, start: str, target: str) -> bool:
        """Check whether target is reachable from start by following prerequisites using DFS.

        Both IDs must already exist. A path of zero edges is allowed, so start == target is true.
        """
        stack = [start]
        visited = set()
        while stack:
            current = stack.pop()
            if current == target:
                return True
            if current not in visited:
                visited.add(current)
                stack.extend(self._dependencies[current])
        return False

    def add_dependency(self, statement_id: str, dependency_id: str):
        """Record that statement_id directly depends on dependency_id.

        Raise TypeError for non-string IDs or ValueError for unknown IDs,
        duplicate dependencies, self-dependencies or cycles. The graph remains unchanged on failure.
        """
        self._validate_identifier(statement_id)
        self._validate_identifier(dependency_id)
        if dependency_id in self._dependencies[statement_id]:
            raise ValueError("This dependency already exists.")
        if self._has_dependency_path(dependency_id, statement_id):
            raise ValueError("This dependency would create a cycle.")
        self._dependencies[statement_id].append(dependency_id)

    def get_all_statements(self) -> list[Statement]:
        """Return a new list of all statements in insertion order."""
        return list(self._statements.values())

    def get_dependencies(self, identifier: str) -> list[str]:
        """Return a copy of the direct prerequisite IDs, raising TypeError or ValueError for invalid IDs."""
        self._validate_identifier(identifier)
        return self._dependencies[identifier].copy()
