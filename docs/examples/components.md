# Components Example

This example shows how to use `MarimoComponent` with Dagster's component system.

## Example

```python
from dagster import Definitions
from dagster_marimo import MarimoComponent

# Define a marimo component
marimo_component = MarimoComponent(
    name="data_processing",
    notebook_path="examples/notebooks/data_processing.py"
)

# Create definitions with the component
defs = Definitions(
    components=[marimo_component]
)
```

## Using the Component

Once defined, you can use the component in your Dagster definitions. The component provides a reusable way to integrate marimo notebooks into your pipelines.

