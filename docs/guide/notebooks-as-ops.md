# Notebooks as Ops

This is the default and recommended way to execute marimo notebooks. The entire notebook executes as a single Dagster op, with all cells running in dependency order.

## Basic Usage

```python
from dagster import job
from dagster_marimo import marimo_notebook_op

# Execute entire notebook
process_data = marimo_notebook_op("notebooks/data_processing.py")

@job
def my_job():
    process_data()
```

## Customizing the Op

You can customize the op name and output behavior:

```python
from dagster import job
from dagster_marimo import marimo_notebook_op

# Custom name
process_data = marimo_notebook_op(
    "notebooks/data_processing.py",
    name="custom_process_data"
)

# Return all outputs
process_data = marimo_notebook_op(
    "notebooks/data_processing.py",
    return_all_outputs=True
)

@job
def my_job():
    process_data()
```

## How It Works

1. The notebook is parsed to identify cells
2. Cells are executed in dependency order
3. By default, the last cell's output is returned
4. If `return_all_outputs=True`, a dictionary of all cell outputs is returned

## Examples

See the [examples section](../examples/simple-pipeline.md) for more complete examples.

