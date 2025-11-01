"""Dagster ops for executing individual marimo cells."""

from typing import Any, Optional

from dagster import Config, OpDefinition, op
from pydantic import ConfigDict

from dagster_marimo.execution.outputs import extract_cell_output
from dagster_marimo.execution.runner import execute_cell


class MarimoCellOpConfig(Config):
    """Configuration for marimo cell op execution."""

    model_config = ConfigDict()

    notebook_path: Optional[str] = None
    cell_id: Optional[str] = None


def marimo_cell_op(
    notebook_path: str,
    cell_id: str,
    name: Optional[str] = None,
) -> OpDefinition:
    """Create a Dagster op that executes a single marimo cell.

    This is an advanced option for granular control over cell execution.
    By default, use marimo_notebook_op to execute the entire notebook.

    Args:
        notebook_path: Path to the marimo notebook
        cell_id: Identifier of the cell to execute
        name: Optional name for the op (defaults to cell_id)

    Returns:
        OpDefinition that executes the cell

    Example:
        >>> from dagster import job
        >>> from dagster_marimo import marimo_cell_op
        >>>
        >>> process_step = marimo_cell_op("notebooks/data.py", "cell_0")
        >>>
        >>> @job
        ... def my_job():
        ...     process_step()
    """
    if name is None:
        name = f"{cell_id}_cell"

    # Store defaults for use in the op
    _default_notebook_path = notebook_path
    _default_cell_id = cell_id

    @op(name=name)
    def _cell_op(config: MarimoCellOpConfig) -> Any:
        """Execute single marimo cell as Dagster op."""
        # Use config values if provided, otherwise use function defaults
        config_notebook_path = config.notebook_path or _default_notebook_path
        config_cell_id = config.cell_id or _default_cell_id

        result = execute_cell(notebook_path=config_notebook_path, cell_id=config_cell_id)

        if not result.success:
            if result.error:
                raise RuntimeError(
                    f"Failed to execute cell '{config_cell_id}' in notebook '{config_notebook_path}': {result.error}"
                ) from result.error
            raise RuntimeError(
                f"Failed to execute cell '{config_cell_id}' in notebook '{config_notebook_path}'"
            )

        return extract_cell_output(result.output)

    return _cell_op
