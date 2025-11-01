# dagster-marimo

Integration between [marimo](https://marimo.io) notebooks and [Dagster](https://dagster.io), enabling execution of marimo notebooks as Dagster ops and assets.

## Overview

`dagster-marimo` allows you to seamlessly integrate marimo notebooks into your Dagster pipelines. Execute entire marimo notebooks as single Dagster ops (default) or individual cells as separate ops for more granular control.

## Features

- **Notebook Execution as Ops**: Execute entire marimo notebooks as Dagster ops with automatic dependency handling
- **Cell Execution (Advanced)**: Execute individual marimo cells as separate Dagster ops
- **Asset Support**: Materialize marimo notebooks as Dagster assets
- **Dagster Components**: Leverage Dagster's component system for reusable, composable integrations
- **Automatic Dependency Resolution**: Marimo cell dependencies are automatically resolved during execution

## Quick Start

### Installation

```bash
pip install dagster-marimo
```

Or using `uv`:

```bash
uv pip install dagster-marimo
```

### Basic Usage

Execute a marimo notebook as a Dagster op:

```python
from dagster import job
from dagster_marimo import marimo_notebook_op

# Execute entire notebook as a single op
process_data = marimo_notebook_op("notebooks/data_processing.py")

@job
def my_job():
    process_data()
```

## Requirements

- Python >= 3.9
- Dagster >= 0.12
- Marimo >= 0.17

## Documentation

- [Installation Guide](installation.md)
- [User Guide](guide/quickstart.md)
- [API Reference](api/components.md)
- [Examples](examples/simple-pipeline.md)

## Contributing

We welcome contributions! Please see the [CONTRIBUTING.md](https://github.com/your-org/dagster-marimo/blob/main/CONTRIBUTING.md) file in the repository for development setup instructions and contribution guidelines.

## License

MIT License - see the [LICENSE](https://github.com/your-org/dagster-marimo/blob/main/LICENSE) file in the repository for details.

