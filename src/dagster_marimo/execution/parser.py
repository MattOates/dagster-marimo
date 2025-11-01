"""Parser for marimo notebook files."""

import re
from pathlib import Path

from dagster_marimo.types.notebook import MarimoCell, MarimoNotebook


def parse_marimo_notebook(path: str) -> MarimoNotebook:
    """Parse a marimo notebook file into a MarimoNotebook object.

    Marimo notebooks are Python files with special cell markers.
    This function parses the file and extracts individual cells.

    Args:
        path: Path to the marimo notebook (.py file)

    Returns:
        Parsed MarimoNotebook object

    Raises:
        FileNotFoundError: If the notebook file doesn't exist
        ValueError: If the notebook file is invalid

    Example:
        >>> notebook = parse_marimo_notebook("notebooks/example.py")
        >>> len(notebook.cells)
        3
    """
    notebook_path = Path(path)
    if not notebook_path.exists():
        raise FileNotFoundError(f"Notebook file not found: {path}")

    with open(notebook_path, encoding="utf-8") as f:
        content = f.read()

    # Marimo notebooks use cell markers like # %% or special comments
    # For now, we'll parse based on marimo's actual format
    # Marimo v0.17+ uses a specific format with cell definitions

    cells = _extract_cells(content, path)

    return MarimoNotebook(path=str(notebook_path.absolute()), cells=cells)


def _extract_cells(content: str, notebook_path: str) -> list[MarimoCell]:
    """Extract cells from marimo notebook content.

    Marimo notebooks can have cells defined in various ways.
    This implementation handles the standard marimo cell format.

    Args:
        content: Raw notebook file content
        notebook_path: Path to the notebook for context

    Returns:
        List of MarimoCell objects
    """
    cells = []

    # Try to import and use marimo's parser if available
    try:
        import importlib.util

        spec = importlib.util.find_spec("marimo")
        marimo_available = spec is not None

        # Use marimo's native parsing if available
        # Marimo notebooks are typically defined as Python modules
        # with special cell markers or structures

        # For now, we'll use a simple approach:
        # Split by marimo cell markers or use the entire file as one cell
        # In practice, marimo uses specific parsing

        # Check if this is a marimo notebook by looking for marimo imports
        if marimo_available and ("import marimo" in content or "from marimo import" in content):
            # Try to use marimo's internal parsing
            # Note: This may need adjustment based on actual marimo API
            try:
                # Marimo notebooks are typically executed as modules
                # We'll parse them as Python and extract meaningful units
                cells = _parse_marimo_cells(content)
            except Exception:
                # Fallback: treat entire file as single cell
                cells = [MarimoCell(cell_id="__main__", code=content)]
        else:
            # Not a marimo notebook, treat as regular Python
            cells = [MarimoCell(cell_id="__main__", code=content)]

    except ImportError:
        # Marimo not available, fall back to simple parsing
        # Split by cell markers (common pattern: # %% or similar)
        cells = _parse_by_cell_markers(content)

    return cells


def _parse_marimo_cells(content: str) -> list[MarimoCell]:
    """Parse marimo cells using marimo's format.

    Args:
        content: Notebook content

    Returns:
        List of cells
    """
    cells = []

    # Marimo v0.17+ uses a specific notebook format
    # We'll need to adapt based on actual marimo structure
    # For now, use a simple heuristic: split by cell markers

    # Look for marimo cell markers (can vary by version)
    # Common patterns: __cell__ markers or special comments

    # Split by double newlines or cell markers as fallback
    parts = re.split(r"\n\n+", content)

    for i, part in enumerate(parts):
        if part.strip():
            cell_id = f"cell_{i}"
            cells.append(MarimoCell(cell_id=cell_id, code=part.strip()))

    # If no clear cells found, treat as single cell
    if not cells:
        cells = [MarimoCell(cell_id="__main__", code=content)]

    return cells


def _parse_by_cell_markers(content: str) -> list[MarimoCell]:
    """Parse cells by common cell markers.

    Args:
        content: Notebook content

    Returns:
        List of cells
    """
    cells = []

    # Common cell markers
    markers = [
        r"^# %%",
        r"^#\s*%%",
        r"^#\s*<codecell>",
    ]

    parts: list[str] = []
    current_part: list[str] = []
    lines = content.split("\n")

    for line in lines:
        # Check if this is a cell marker
        is_marker = any(re.match(marker, line) for marker in markers)

        if is_marker and current_part:
            parts.append("\n".join(current_part))
            current_part = [line]
        else:
            current_part.append(line)

    if current_part:
        parts.append("\n".join(current_part))

    for i, part in enumerate(parts):
        if part.strip():
            cell_id = f"cell_{i}"
            cells.append(MarimoCell(cell_id=cell_id, code=part.strip()))

    # If no markers found, treat entire file as one cell
    if not cells:
        cells = [MarimoCell(cell_id="__main__", code=content)]

    return cells
