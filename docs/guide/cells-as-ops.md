# Cells as Ops

This is an advanced option for granular control over cell execution. By default, use `marimo_notebook_op` to execute the entire notebook.

## Basic Usage

```python
from dagster import job
from dagster_marimo import marimo_cell_op

# Execute a single cell
process_step = marimo_cell_op("notebooks/data.py", "cell_0")

@job
def my_job():
    process_step()
```

## Customizing the Op

You can customize the op name:

```python
from dagster import job
from dagster_marimo import marimo_cell_op

# Custom name
process_step = marimo_cell_op(
    "notebooks/data.py",
    "cell_0",
    name="custom_process_step"
)

@job
def my_job():
    process_step()
```

## When to Use This

Use cell-level execution when you need:

- Granular control over individual cell execution
- Different retry policies for different cells
- Separate dependencies for different cells
- More complex pipeline orchestration

## How It Works

1. The notebook is parsed to find the specified cell
2. The cell is executed with its dependencies
3. The cell's output is returned as the op output

## Note

This is an advanced feature. In most cases, executing the entire notebook as a single op is simpler and more practical.

