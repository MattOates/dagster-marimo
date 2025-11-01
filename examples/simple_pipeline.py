"""Simple example pipeline using marimo notebook as Dagster op."""

from dagster import job

from dagster_marimo import marimo_notebook_op

# Execute a marimo notebook as a single op
process_data = marimo_notebook_op("examples/notebooks/data_processing.py")


@job
def simple_pipeline():
    """Simple pipeline executing a marimo notebook."""
    process_data()


if __name__ == "__main__":
    # This is just an example - actual execution would use Dagster's CLI
    print("Example pipeline definition. Use Dagster CLI to execute.")
