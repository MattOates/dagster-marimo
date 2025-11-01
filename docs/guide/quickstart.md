# Quick Start Guide

This guide will help you get started with `dagster-marimo` quickly.

## Executing a Notebook as an Op

The simplest way to use `dagster-marimo` is to execute an entire marimo notebook as a single Dagster op:

```python
from dagster import job
from dagster_marimo import marimo_notebook_op

# Execute entire notebook as a single op
process_data = marimo_notebook_op("notebooks/data_processing.py")

@job
def my_job():
    process_data()
```

The notebook will execute all its cells in dependency order, and the output from the last cell (or all cell outputs) will be available as the op output.

## Using Dagster Components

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

## Advanced: Executing Individual Cells

For more granular control, you can execute individual cells as separate ops:

```python
from dagster import job
from dagster_marimo import marimo_cell_op

# Execute a single cell
process_step = marimo_cell_op("notebooks/data.py", "cell_0")

@job
def my_job():
    process_step()
```

## Next Steps

- Learn about [notebooks as ops](notebooks-as-ops.md)
- Explore [notebooks as assets](notebooks-as-assets.md)
- Understand [components](components.md)
- Check out [examples](../examples/simple-pipeline.md)

