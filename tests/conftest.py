"""Pytest configuration and fixtures."""

from pathlib import Path

import pytest


@pytest.fixture
def temp_notebook_dir(tmp_path: Path) -> Path:
    """Create a temporary directory for test notebooks."""
    return tmp_path / "notebooks"


@pytest.fixture
def sample_notebook(temp_notebook_dir: Path) -> Path:
    """Create a sample marimo notebook for testing."""
    notebook_path = temp_notebook_dir / "sample.py"
    notebook_path.parent.mkdir(parents=True, exist_ok=True)

    # Create a simple marimo notebook
    notebook_content = """# Simple test notebook
x = 1
y = 2
result = x + y
result
"""
    notebook_path.write_text(notebook_content)
    return notebook_path


@pytest.fixture
def multi_cell_notebook(temp_notebook_dir: Path) -> Path:
    """Create a multi-cell marimo notebook for testing."""
    notebook_path = temp_notebook_dir / "multi_cell.py"
    notebook_path.parent.mkdir(parents=True, exist_ok=True)

    # Create a notebook with multiple cells
    notebook_content = """# Cell 1
data = [1, 2, 3, 4, 5]

# Cell 2
processed = [x * 2 for x in data]

# Cell 3
result = sum(processed)
result
"""
    notebook_path.write_text(notebook_content)
    return notebook_path
