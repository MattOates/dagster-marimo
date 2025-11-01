"""Dagster assets for executing marimo notebooks."""

from typing import Any, Optional

from dagster import AssetExecutionContext, asset

from dagster_marimo.execution.outputs import extract_notebook_outputs
from dagster_marimo.execution.runner import execute_notebook


def marimo_notebook_asset(
    notebook_path: str,
    key: Optional[str] = None,
    return_all_outputs: bool = False,
) -> Any:
    """Create a Dagster asset that executes a marimo notebook.

    Args:
        notebook_path: Path to the marimo notebook (.py file)
        key: Optional asset key (defaults to notebook filename)
        return_all_outputs: If True, return all cell outputs; otherwise return last

    Returns:
        AssetDefinition that executes the notebook

    Example:
        >>> from dagster import Definitions
        >>> from dagster_marimo import marimo_notebook_asset
        >>>
        >>> data_asset = marimo_notebook_asset("notebooks/data.py")
        >>>
        >>> defs = Definitions(assets=[data_asset])
    """
    from pathlib import Path

    if key is None:
        # Generate key from notebook path
        notebook_name = Path(notebook_path).stem
        key = f"{notebook_name}_notebook"

    @asset(key=key)
    def _notebook_asset(context: AssetExecutionContext) -> Any:
        """Execute marimo notebook as Dagster asset."""
        result = execute_notebook(
            notebook_path=notebook_path,
            return_all_outputs=return_all_outputs,
        )

        if not result.success:
            if result.error:
                raise RuntimeError(
                    f"Failed to execute marimo notebook '{notebook_path}': {result.error}"
                ) from result.error
            raise RuntimeError(f"Failed to execute marimo notebook '{notebook_path}'")

        output = extract_notebook_outputs(result.outputs, return_all=return_all_outputs)

        # Return output (metadata can be added via asset metadata parameter)
        return output

    return _notebook_asset
