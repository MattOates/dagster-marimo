"""Example using MarimoComponent with Dagster."""

from dagster import Definitions

from dagster_marimo import MarimoComponent

# Define a marimo component
marimo_component = MarimoComponent(
    name="data_processing", notebook_path="examples/notebooks/data_processing.py"
)

# Create definitions with the component
defs = Definitions(components=[marimo_component])


if __name__ == "__main__":
    print("Example component definition. Use Dagster CLI to execute.")
