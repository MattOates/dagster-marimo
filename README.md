# dagster-marimo

Integration between [marimo](https://marimo.io) notebooks and [Dagster](https://dagster.io), enabling execution of marimo notebooks as Dagster ops and assets using Dagster's component system.

## Overview

`dagster-marimo` allows you to seamlessly integrate marimo notebooks into your Dagster pipelines. Execute entire marimo notebooks as single Dagster ops (default) or individual cells as separate ops for more granular control.

### Features

- **Notebook Execution as Ops**: Execute entire marimo notebooks as Dagster ops with automatic dependency handling
- **Cell Execution (Advanced)**: Execute individual marimo cells as separate Dagster ops
- **Asset Support**: Materialize marimo notebooks as Dagster assets
- **Dagster Components**: Leverage Dagster's component system for reusable, composable integrations
- **Automatic Dependency Resolution**: Marimo cell dependencies are automatically resolved during execution

## Installation

```bash
pip install dagster-marimo
```

Or using `uv`:

```bash
uv pip install dagster-marimo
```

## Quick Start

### Executing a Notebook as an Op

The simplest way to use `dagster-marimo` is to execute an entire marimo notebook as a single Dagster op:

```python
from dagster import job
from dagster_marimo import marimo_notebook_op

# Execute entire notebook as a single op
process_data = marimo_notebook_op(
    notebook_path="notebooks/data_processing.py"
)

@job
def my_job():
    process_data()
```

The notebook will execute all its cells in dependency order, and the output from the last cell (or all cell outputs) will be available as the op output.

### Using Dagster Components

For a more structured approach, use Dagster components:

```python
from dagster import Definitions
from dagster_marimo import MarimoComponent

# Define a marimo component
marimo_component = MarimoComponent(
    name="data_processing",
    notebook_path="notebooks/data_processing.py"
)

defs = Definitions(
    components=[marimo_component]
)
```

## Requirements

- Python >= 3.9
- Dagster >= 1.12
- Marimo >= 0.17

## Documentation

For detailed API documentation and advanced usage examples:

- **Online Documentation**: [View the full documentation](https://your-org.github.io/dagster-marimo/)
- **Local Documentation**: Build and serve locally:
  ```bash
  make docs-build  # Build documentation
  make docs-serve  # Serve locally with live reload
  ```
- **API Reference**: Auto-generated from docstrings with mkdocs

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for development setup instructions and contribution guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details.

