# Notebooks as Assets

Execute marimo notebooks as Dagster assets for materialization and lineage tracking.

## Basic Usage

```python
from dagster import Definitions
from dagster_marimo import marimo_notebook_asset

# Create an asset from a notebook
data_asset = marimo_notebook_asset("notebooks/data_processing.py")

defs = Definitions(assets=[data_asset])
```

## Customizing the Asset

You can customize the asset key and output behavior:

```python
from dagster import Definitions
from dagster_marimo import marimo_notebook_asset

# Custom key
data_asset = marimo_notebook_asset(
    "notebooks/data_processing.py",
    key="custom_data_asset"
)

# Return all outputs
data_asset = marimo_notebook_asset(
    "notebooks/data_processing.py",
    return_all_outputs=True
)

defs = Definitions(assets=[data_asset])
```

## Benefits

- **Materialization**: Track when notebooks were executed
- **Lineage**: Understand data dependencies
- **Observability**: Monitor notebook execution in Dagster UI

## How It Works

1. The notebook is parsed and executed
2. Output is materialized as an asset
3. Execution metadata is tracked in Dagster

