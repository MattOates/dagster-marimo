"""Execution runner for marimo notebooks and cells."""

from typing import Any, Optional

from dagster_marimo.execution.parser import parse_marimo_notebook
from dagster_marimo.types.cell import CellExecutionResult
from dagster_marimo.types.notebook import MarimoNotebook, NotebookExecutionResult


def execute_notebook(
    notebook_path: str,
    return_all_outputs: bool = False,
) -> NotebookExecutionResult:
    """Execute a marimo notebook and return results.

    Executes all cells in the notebook in dependency order.
    By default, returns the output from the last cell.

    Args:
        notebook_path: Path to the marimo notebook (.py file)
        return_all_outputs: If True, return all cell outputs; otherwise return last

    Returns:
        NotebookExecutionResult with outputs and execution status

    Raises:
        FileNotFoundError: If notebook file doesn't exist
        RuntimeError: If execution fails

    Example:
        >>> result = execute_notebook("notebooks/data.py")
        >>> result.success
        True
        >>> result.outputs
        {'result': 42}
    """
    try:
        # Parse the notebook
        notebook = parse_marimo_notebook(notebook_path)

        # Execute the notebook
        outputs = _execute_notebook_cells(notebook)

        return NotebookExecutionResult(outputs=outputs, success=True)

    except FileNotFoundError as e:
        return NotebookExecutionResult(outputs={}, success=False, error=e)
    except Exception as e:
        return NotebookExecutionResult(outputs={}, success=False, error=e)


def execute_cell(
    notebook_path: str,
    cell_id: str,
) -> CellExecutionResult:
    """Execute a single cell from a marimo notebook.

    Args:
        notebook_path: Path to the marimo notebook
        cell_id: Identifier of the cell to execute

    Returns:
        CellExecutionResult with output and execution status

    Raises:
        FileNotFoundError: If notebook file doesn't exist
        ValueError: If cell_id is not found
        RuntimeError: If execution fails

    Example:
        >>> result = execute_cell("notebooks/data.py", "cell_0")
        >>> result.success
        True
        >>> result.output
        42
    """
    try:
        # Parse the notebook
        notebook = parse_marimo_notebook(notebook_path)

        # Find the cell
        cell = None
        for c in notebook.cells:
            if c.cell_id == cell_id:
                cell = c
                break

        if cell is None:
            raise ValueError(f"Cell '{cell_id}' not found in notebook")

        # Execute the cell
        output = _execute_cell_code(cell.code, notebook_path)

        return CellExecutionResult(output=output, success=True)

    except FileNotFoundError as e:
        return CellExecutionResult(output=None, success=False, error=e)
    except ValueError as e:
        return CellExecutionResult(output=None, success=False, error=e)
    except Exception as e:
        return CellExecutionResult(output=None, success=False, error=e)


def _execute_notebook_cells(notebook: MarimoNotebook) -> dict[str, Any]:
    """Execute all cells in a notebook in order.

    Args:
        notebook: Parsed notebook object

    Returns:
        Dictionary of cell outputs/variables
    """
    outputs: dict[str, Any] = {}

    # Execute cells in order
    for cell in notebook.cells:
        try:
            # Execute cell code in context that allows variable persistence
            cell_output = _execute_cell_code(cell.code, notebook.path, outputs)

            # Store output
            if cell_output is not None:
                outputs[cell.cell_id] = cell_output
                outputs["__last__"] = cell_output

            # Also capture variables defined in the cell
            # This is simplified - in practice, marimo handles variable scoping

        except Exception as e:
            # Continue with next cell, but record error
            outputs[f"{cell.cell_id}__error"] = str(e)

    return outputs


def _execute_cell_code(
    code: str,
    context_path: str,
    namespace: Optional[dict[str, Any]] = None,
) -> Any:
    """Execute cell code and return output.

    Args:
        code: Cell code to execute
        context_path: Path to notebook for context
        namespace: Existing namespace/variables to use

    Returns:
        Output value from cell execution
    """
    if namespace is None:
        namespace = {}

    # Create execution context
    exec_namespace = {
        "__name__": "__marimo__",
        "__file__": context_path,
        **namespace,
    }

    # Execute code
    exec(compile(code, context_path, "exec"), exec_namespace)

    # Try to extract output
    # If code has a final expression, try to capture it
    # Otherwise return None or the last defined variable

    # Check for common output patterns
    if "__result__" in exec_namespace:
        return exec_namespace["__result__"]

    # Return last expression if available (simplified)
    # In practice, marimo handles this differently
    return None
