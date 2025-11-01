"""Dagster component for marimo integration."""

from typing import Any

from dagster_marimo.components.notebook_assets import marimo_notebook_asset
from dagster_marimo.components.notebook_ops import marimo_notebook_op


class MarimoComponent:
    """Dagster component for marimo notebook integration.

    This component provides a reusable way to integrate marimo notebooks
    into Dagster pipelines. It supports both ops and assets.

    Args:
        name: Name of the component
        notebook_path: Path to the marimo notebook
        return_all_outputs: If True, return all cell outputs; otherwise return last
        as_asset: If True, create as asset; otherwise create as op

    Example:
        >>> from dagster import Definitions
        >>> from dagster_marimo import MarimoComponent
        >>>
        >>> component = MarimoComponent(
        ...     name="data_processing",
        ...     notebook_path="notebooks/data.py"
        ... )
        >>>
        >>> defs = Definitions(components=[component])
    """

    def __init__(
        self,
        name: str,
        notebook_path: str,
        return_all_outputs: bool = False,
        as_asset: bool = False,
    ):
        """Initialize marimo component.

        Args:
            name: Name of the component
            notebook_path: Path to the marimo notebook
            return_all_outputs: If True, return all cell outputs; otherwise return last
            as_asset: If True, create as asset; otherwise create as op
        """
        self.name = name
        self.notebook_path = notebook_path
        self.return_all_outputs = return_all_outputs
        self.as_asset = as_asset

        # Create the underlying op or asset
        if as_asset:
            self._def = marimo_notebook_asset(
                notebook_path=notebook_path,
                key=name,
                return_all_outputs=return_all_outputs,
            )
        else:
            self._def = marimo_notebook_op(
                notebook_path=notebook_path,
                name=name,
                return_all_outputs=return_all_outputs,
            )

    def to_op(self) -> Any:
        """Convert component to Dagster op definition.

        Returns:
            OpDefinition for executing the notebook
        """
        if not self.as_asset:
            return self._def
        # If it's an asset, create equivalent op
        return marimo_notebook_op(
            notebook_path=self.notebook_path,
            name=self.name,
            return_all_outputs=self.return_all_outputs,
        )

    def to_asset(self) -> Any:
        """Convert component to Dagster asset definition.

        Returns:
            AssetDefinition for executing the notebook
        """
        if self.as_asset:
            return self._def
        # If it's an op, create equivalent asset
        return marimo_notebook_asset(
            notebook_path=self.notebook_path,
            key=self.name,
            return_all_outputs=self.return_all_outputs,
        )

    def __call__(self) -> Any:
        """Return the underlying definition.

        Returns:
            OpDefinition or AssetDefinition
        """
        return self._def
