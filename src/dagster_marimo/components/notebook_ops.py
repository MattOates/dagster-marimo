"""Dagster ops for executing marimo notebooks."""

from typing import Any, Optional

from dagster import Config, OpDefinition, op
from pydantic import ConfigDict

from dagster_marimo.execution.outputs import extract_notebook_outputs
from dagster_marimo.execution.runner import execute_notebook


class MarimoNotebookOpConfig(Config):
    """Configuration for marimo notebook op execution."""

    model_config = ConfigDict()

    notebook_path: Optional[str] = None
    return_all_outputs: bool = False


def marimo_notebook_op(
    notebook_path: str,
    name: Optional[str] = None,
    return_all_outputs: bool = False,
) -> OpDefinition:
    """Create a Dagster op that executes a marimo notebook.

    This is the default and recommended way to execute marimo notebooks.
    The entire notebook executes as a single op, with all cells running
    in dependency order.

    Args:
        notebook_path: Path to the marimo notebook (.py file)
        name: Optional name for the op (defaults to notebook filename)
        return_all_outputs: If True, return all cell outputs; otherwise return last

    Returns:
        OpDefinition that executes the notebook

    Example:
        >>> from dagster import job
        >>> from dagster_marimo import marimo_notebook_op
        >>>
        >>> process_data = marimo_notebook_op("notebooks/data.py")
        >>>
        >>> @job
        ... def my_job():
        ...     process_data()
    """
    from pathlib import Path

    if name is None:
        # Generate name from notebook path
        notebook_name = Path(notebook_path).stem
        name = f"{notebook_name}_notebook"

    # Store defaults for use in the op
    _default_notebook_path = notebook_path
    _default_return_all = return_all_outputs

    @op(name=name)
    def _notebook_op(config: MarimoNotebookOpConfig) -> Any:
        """Execute marimo notebook as Dagster op."""
        # Use config values if provided, otherwise use function defaults
        config_notebook_path = (
            config.notebook_path if config.notebook_path is not None else _default_notebook_path
        )
        config_return_all = config.return_all_outputs

        result = execute_notebook(
            notebook_path=config_notebook_path,
            return_all_outputs=config_return_all,
        )

        if not result.success:
            if result.error:
                raise RuntimeError(
                    f"Failed to execute marimo notebook '{config_notebook_path}': {result.error}"
                ) from result.error
            raise RuntimeError(f"Failed to execute marimo notebook '{config_notebook_path}'")

        return extract_notebook_outputs(result.outputs, return_all=config_return_all)

    return _notebook_op
