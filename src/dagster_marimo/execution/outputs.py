"""Output extraction and transformation for marimo execution."""

from typing import Any


def extract_notebook_outputs(
    execution_result: dict[str, Any],
    return_all: bool = False,
) -> Any:
    """Extract outputs from notebook execution result.

    Args:
        execution_result: Dictionary of cell outputs/variables
        return_all: If True, return all outputs as dict; otherwise return last output

    Returns:
        Last cell output or dictionary of all outputs

    Example:
        >>> outputs = {"x": 1, "y": 2, "result": 3}
        >>> extract_notebook_outputs(outputs)
        3
        >>> extract_notebook_outputs(outputs, return_all=True)
        {'x': 1, 'y': 2, 'result': 3}
    """
    if not execution_result:
        return None

    if return_all:
        return execution_result

    # Return the last output (often the final result)
    # If there's a '__result__' or similar, prefer that
    if "__result__" in execution_result:
        return execution_result["__result__"]

    # Otherwise, return the last value
    return list(execution_result.values())[-1]


def extract_cell_output(output: Any) -> Any:
    """Extract output from a single cell execution.

    Args:
        output: Raw cell output

    Returns:
        Processed output value

    Example:
        >>> extract_cell_output(42)
        42
        >>> extract_cell_output({"value": 42})
        {'value': 42}
    """
    return output
