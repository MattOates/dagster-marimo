"""Type definitions for marimo notebooks."""

from typing import Any, Optional


class MarimoNotebook:
    """Represents a parsed marimo notebook."""

    def __init__(self, path: str, cells: Optional[list["MarimoCell"]] = None):
        """Initialize a marimo notebook.

        Args:
            path: Path to the notebook file
            cells: List of cells in the notebook
        """
        self.path = path
        self.cells = cells or []


class MarimoCell:
    """Represents a cell in a marimo notebook."""

    def __init__(
        self,
        cell_id: str,
        code: str,
        outputs: Optional[dict[str, Any]] = None,
    ):
        """Initialize a marimo cell.

        Args:
            cell_id: Unique identifier for the cell
            code: Source code of the cell
            outputs: Cell outputs/variables
        """
        self.cell_id = cell_id
        self.code = code
        self.outputs = outputs or {}


class NotebookExecutionResult:
    """Result of executing a marimo notebook."""

    def __init__(
        self,
        outputs: dict[str, Any],
        success: bool = True,
        error: Optional[Exception] = None,
    ):
        """Initialize execution result.

        Args:
            outputs: Dictionary of cell outputs/variables
            success: Whether execution was successful
            error: Error if execution failed
        """
        self.outputs = outputs
        self.success = success
        self.error = error
