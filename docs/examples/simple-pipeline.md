# Simple Pipeline Example

This example shows a simple Dagster pipeline that executes a marimo notebook.

## Notebook (`notebooks/data_processing.py`)

```python
# Data processing steps
# Load data
data = [1, 2, 3, 4, 5]

# Process data
processed = [x * 2 for x in data]

# Calculate result
result = sum(processed)

# Return result (last expression is the output)
result
```

## Dagster Pipeline

```python
from dagster import job
from dagster_marimo import marimo_notebook_op

# Execute a marimo notebook as a single op
process_data = marimo_notebook_op("examples/notebooks/data_processing.py")

@job
def simple_pipeline():
    """Simple pipeline executing a marimo notebook."""
    process_data()
```

## Running the Pipeline

```bash
dagster job execute -m simple_pipeline -j simple_pipeline
```

