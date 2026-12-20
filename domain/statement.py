class Statement:
    """Represent a mathematical statement from Euclid's Elements."""

    def __init__(self, identifier: str, title: str, category: str, description: str):
        """Create a statement with an identifier, title, category and full text.

        Raise TypeError for non-string attributes and ValueError for empty text
        or an unsupported category. Identifier uniqueness is enforced by the graph.
        """
        self._validate_text(identifier, "identifier")
        self._validate_text(title, "title")
        self._validate_category(category)
        self._validate_text(description, "description")
        self.identifier = identifier
        self.title = title
        self.category = category
        self.description = description

    @staticmethod
    def _validate_text(value: str, field_name: str):
        """Raise TypeError for non-string values or ValueError for blank text."""
        if not isinstance(value, str):
            raise TypeError(f"{field_name} must be a string.")
        if not value.strip():
            raise ValueError(f"{field_name} cannot be empty.")

    @staticmethod
    def _validate_category(category: str):
        """Require a string belonging to the four supported statement categories.

        Raise TypeError for non-string values or ValueError for unsupported categories.
        """
        if not isinstance(category, str):
            raise TypeError("The category must be a string")
        if category not in ["definition", "postulate", "common_notion", "proposition"]:
            raise ValueError("Category can only be of type 'definition', 'postulate', 'common_notion' or 'proposition'")
