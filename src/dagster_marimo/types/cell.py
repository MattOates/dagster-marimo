"""Type definitions for marimo cell execution."""

from typing import Any, Optional


class CellExecutionResult:
    """Result of executing a single marimo cell."""

    def __init__(
        self,
        output: Any,
        success: bool = True,
        error: Optional[Exception] = None,
    ):
        """Initialize cell execution result.

        Args:
            output: Output value from the cell
            success: Whether execution was successful
            error: Error if execution failed
        """
        self.output = output
        self.success = success
        self.error = error
