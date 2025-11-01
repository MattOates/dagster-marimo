# Contributing to dagster-marimo

Thank you for your interest in contributing to `dagster-marimo`! This document provides guidelines and instructions for contributing.

## Development Setup

### Prerequisites

- Python >= 3.9
- [UV](https://github.com/astral-sh/uv) (recommended) or pip

### Initial Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-org/dagster-marimo.git
   cd dagster-marimo
   ```

2. Install UV (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

3. Sync dependencies (UV handles virtual environment automatically):
   ```bash
   uv sync --extra dev
   ```

4. Install pre-commit hooks:
   ```bash
   pre-commit install
   ```

## Project Structure

```
dagster-marimo/
├── src/
│   └── dagster_marimo/      # Main package
│       ├── __init__.py
│       ├── components/       # Dagster components
│       │   ├── __init__.py
│       │   ├── marimo_component.py
│       │   ├── notebook_ops.py
│       │   ├── cell_ops.py
│       │   └── notebook_assets.py
│       ├── execution/        # Execution engine
│       │   ├── __init__.py
│       │   ├── runner.py
│       │   ├── parser.py
│       │   └── outputs.py
│       └── types/            # Type definitions
│           ├── __init__.py
│           ├── notebook.py
│           └── cell.py
├── tests/                    # Test suite
│   ├── conftest.py
│   ├── test_components.py
│   ├── test_execution.py
│   ├── test_ops.py
│   ├── test_assets.py
│   ├── test_doctest.py
│   └── fixtures/             # Test fixtures (marimo notebooks)
├── examples/                 # Example notebooks and pipelines
├── docs/                     # Documentation
├── pyproject.toml            # Project configuration
└── CONTRIBUTING.md           # This file
```

## Running Tests

We use a Makefile to ensure consistent commands between local development and CI.

### Quick Commands

Run all checks (format, lint, type-check, test):

```bash
make all
```

Run all checks except formatting:

```bash
make check
```

### Individual Commands

Run the full test suite:

```bash
make test
```

Run tests with coverage:

```bash
make test-cov
```

Run doctests:

```bash
make test-doctest
```

Run specific test files (direct pytest):

```bash
pytest tests/test_ops.py
```

## Code Quality

### Using the Makefile

We provide a Makefile with common development tasks. This ensures the same commands work locally and in CI.

See all available commands:

```bash
make help
```

### Linting

We use [ruff](https://github.com/astral-sh/ruff) for linting:

```bash
# Format code
make format

# Check for linting issues
make lint
```

Or manually:

```bash
# Check for issues
ruff check .

# Auto-fix issues
ruff check --fix .

# Format code
ruff format .
```

### Type Checking

We use [mypy](https://mypy.readthedocs.io/) for type checking:

```bash
make type-check
```

Or manually:

```bash
mypy src/
```

### Pre-commit Hooks

Pre-commit hooks will automatically run linting and type checking before commits. You can also run them manually:

```bash
pre-commit run --all-files
```

## Code Style

- Follow PEP 8 style guidelines
- Use Python 3.9+ features (lowercase type annotations, `|` unions)
- Maximum line length: 100 characters
- Use type hints for all function signatures
- Write docstrings for all public APIs using Google-style format
- Include doctest examples in docstrings where appropriate

### Example Docstring

```python
def marimo_notebook_op(notebook_path: str) -> OpDefinition:
    """Execute a marimo notebook as a Dagster op.

    Args:
        notebook_path: Path to the marimo notebook (.py file)

    Returns:
        A Dagster op definition that executes the notebook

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
    ...
```

## Adding New Features

1. Create a feature branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes following the code style guidelines

3. Add tests for your changes (see Testing section)

4. Update documentation as needed

5. Run all quality checks:
   ```bash
   make all
   ```
   
   Or run checks individually:
   ```bash
   make format
   make lint
   make type-check
   make test
   ```

6. Commit your changes with clear commit messages

7. Push and create a pull request

## Testing Guidelines

- Write tests for all new functionality
- Include doctest examples in docstrings for public APIs
- Aim for high test coverage (>80%)
- Use fixtures for common test data (see `tests/fixtures/`)
- Test both success and error cases

## Documentation

### Docstrings

All public APIs should have docstrings with:
- Description of what the function/class does
- Args/Parameters section listing all parameters
- Returns section describing the return value
- Example section with doctest-compatible examples (where applicable)
- Raises section if exceptions are raised

### Documentation Generation

Documentation is auto-generated from docstrings using mkdocs with mkdocstrings:

```bash
# Sync docs dependencies
make docs-install

# Build documentation
make docs-build

# Serve documentation locally (with live reload)
make docs-serve
```

Or manually:

```bash
# Sync docs dependencies
uv sync --extra docs

# Build documentation
uv run mkdocs build

# Serve documentation locally (with live reload)
uv run mkdocs serve
```

Documentation structure:
- User guides in `docs/guide/`
- API reference in `docs/api/` (auto-generated from docstrings)
- Examples in `docs/examples/`

Documentation is automatically validated - doctest examples in docstrings are tested as part of the test suite. The documentation site is built to the `site/` directory and should be committed for GitHub Pages deployment.

## Architecture and Design Decisions

### Execution Model

- **Default**: Entire notebook executes as a single op
  - Simplest and most practical for most use cases
  - Automatic dependency resolution between cells
  - Returns last cell output or dictionary of all outputs

- **Advanced**: Individual cells as separate ops
  - For more granular control
  - Requires explicit cell identification
  - Useful for complex dependencies

### Component System

We leverage Dagster's component system to provide:
- Reusable integrations
- Composable pipeline definitions
- Clean resource management
- Standardized configuration

### Error Handling

All errors from marimo execution are properly propagated to Dagster with:
- Clear error messages
- Stack trace preservation
- Dagster-specific error context

## Release Process

1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md` (if applicable)
3. Create a git tag:
   ```bash
   git tag -a v0.1.0 -m "Release v0.1.0"
   git push origin v0.1.0
   ```

4. Build package:
   ```bash
   uv build
   ```

5. Publish to PyPI (GitHub Actions will handle this automatically on tag push)

## Questions?

If you have questions or need help, please:
- Open an issue on GitHub
- Check existing issues and discussions
- Review the documentation

Thank you for contributing!

