"""Tests for marimo ops."""

from pathlib import Path

from dagster import job

from dagster_marimo.components.cell_ops import marimo_cell_op
from dagster_marimo.components.notebook_ops import marimo_notebook_op


def test_marimo_notebook_op_creation(sample_notebook: Path):
    """Test creating a marimo notebook op."""
    op = marimo_notebook_op(str(sample_notebook))

    assert op is not None
    assert op.name.endswith("_notebook")


def test_marimo_notebook_op_with_custom_name(sample_notebook: Path):
    """Test creating a marimo notebook op with custom name."""
    op = marimo_notebook_op(str(sample_notebook), name="custom_op")

    assert op.name == "custom_op"


def test_marimo_cell_op_creation(sample_notebook: Path):
    """Test creating a marimo cell op."""
    # First parse to get cell ID
    from dagster_marimo.execution.parser import parse_marimo_notebook

    notebook = parse_marimo_notebook(str(sample_notebook))
    if notebook.cells:
        cell_id = notebook.cells[0].cell_id
        op = marimo_cell_op(str(sample_notebook), cell_id)

        assert op is not None


def test_marimo_cell_op_with_custom_name(sample_notebook: Path):
    """Test creating a marimo cell op with custom name."""
    from dagster_marimo.execution.parser import parse_marimo_notebook

    notebook = parse_marimo_notebook(str(sample_notebook))
    if notebook.cells:
        cell_id = notebook.cells[0].cell_id
        op = marimo_cell_op(str(sample_notebook), cell_id, name="custom_cell_op")

        assert op.name == "custom_cell_op"


def test_marimo_notebook_op_in_job(sample_notebook: Path):
    """Test using marimo notebook op in a Dagster job."""
    op = marimo_notebook_op(str(sample_notebook))

    @job
    def test_job():
        op()

    # Job creation should succeed
    assert test_job is not None
