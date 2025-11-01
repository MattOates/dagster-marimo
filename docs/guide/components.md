# Dagster Components

Use `MarimoComponent` for a reusable, composable integration pattern that works with Dagster's component system.

## Basic Usage

```python
from dagster import Definitions
from dagster_marimo import MarimoComponent

# Define a marimo component
marimo_component = MarimoComponent(
    name="data_processing",
    notebook_path="notebooks/data_processing.py"
)

defs = Definitions(components=[marimo_component])
```

## Component as Asset

You can create components as assets:

```python
from dagster import Definitions
from dagster_marimo import MarimoComponent

# Component as asset
marimo_component = MarimoComponent(
    name="data_processing",
    notebook_path="notebooks/data_processing.py",
    as_asset=True
)

defs = Definitions(components=[marimo_component])
```

## Converting Components

You can convert between ops and assets:

```python
from dagster_marimo import MarimoComponent

component = MarimoComponent(
    name="data_processing",
    notebook_path="notebooks/data_processing.py"
)

# Convert to op
op = component.to_op()

# Convert to asset
asset = component.to_asset()
```

## Benefits

- **Reusability**: Define once, use multiple times
- **Composability**: Combine with other Dagster components
- **Flexibility**: Easily switch between ops and assets

