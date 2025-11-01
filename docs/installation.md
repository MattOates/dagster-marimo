# Installation

## Requirements

- Python >= 3.9
- Dagster >= 0.12
- Marimo >= 0.17

## Install from PyPI

The recommended way to install `dagster-marimo` is from PyPI:

```bash
pip install dagster-marimo
```

Or using `uv`:

```bash
uv pip install dagster-marimo
```

## Install from Source

If you want to install the latest development version:

```bash
git clone https://github.com/your-org/dagster-marimo.git
cd dagster-marimo
pip install -e .
```

Or using `uv`:

```bash
git clone https://github.com/your-org/dagster-marimo.git
cd dagster-marimo
uv sync
```

## Install with Development Dependencies

For development, install with dev dependencies:

```bash
pip install -e ".[dev]"
```

Or using `uv`:

```bash
uv sync --extra dev
```

## Verify Installation

After installation, verify it works:

```python
import dagster_marimo
print(dagster_marimo.__version__)
```

You should see the version number printed.

