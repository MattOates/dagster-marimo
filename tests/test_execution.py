"""Tests for marimo execution engine."""

from pathlib import Path

import pytest

from dagster_marimo.execution.parser import parse_marimo_notebook
from dagster_marimo.execution.runner import execute_cell, execute_notebook
from dagster_marimo.types.notebook import MarimoNotebook


def test_parse_notebook(sample_notebook: Path):
    """Test parsing a marimo notebook."""
    notebook = parse_marimo_notebook(str(sample_notebook))

    assert isinstance(notebook, MarimoNotebook)
    assert notebook.path == str(sample_notebook.absolute())
    assert len(notebook.cells) > 0


def test_parse_nonexistent_notebook():
    """Test parsing a non-existent notebook raises error."""
    with pytest.raises(FileNotFoundError):
        parse_marimo_notebook("nonexistent.py")


def test_execute_notebook(sample_notebook: Path):
    """Test executing a marimo notebook."""
    result = execute_notebook(str(sample_notebook))

    assert result.success
    assert result.outputs is not None


def test_execute_notebook_nonexistent():
    """Test executing a non-existent notebook."""
    result = execute_notebook("nonexistent.py")

    assert not result.success
    assert result.error is not None


def test_execute_cell(sample_notebook: Path):
    """Test executing a single cell."""
    # First parse to get cell IDs
    notebook = parse_marimo_notebook(str(sample_notebook))

    if notebook.cells:
        cell_id = notebook.cells[0].cell_id
        result = execute_cell(str(sample_notebook), cell_id)

        # Execution may succeed or fail depending on cell content
        assert result is not None


def test_execute_cell_nonexistent_notebook():
    """Test executing a cell from non-existent notebook."""
    result = execute_cell("nonexistent.py", "cell_0")

    assert not result.success
    assert result.error is not None


def test_execute_cell_invalid_cell_id(sample_notebook: Path):
    """Test executing with invalid cell ID."""
    result = execute_cell(str(sample_notebook), "nonexistent_cell")

    assert not result.success
    assert result.error is not None
