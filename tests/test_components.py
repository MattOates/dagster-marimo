"""Tests for marimo components."""

from pathlib import Path

from dagster_marimo.components.marimo_component import MarimoComponent


def test_marimo_component_creation(sample_notebook: Path):
    """Test creating a MarimoComponent."""
    component = MarimoComponent(name="test_component", notebook_path=str(sample_notebook))

    assert component.name == "test_component"
    assert component.notebook_path == str(sample_notebook)
    assert component._def is not None


def test_marimo_component_as_asset(sample_notebook: Path):
    """Test creating a MarimoComponent as asset."""
    component = MarimoComponent(
        name="test_asset", notebook_path=str(sample_notebook), as_asset=True
    )

    assert component.as_asset is True
    assert component._def is not None


def test_marimo_component_to_op(sample_notebook: Path):
    """Test converting component to op."""
    component = MarimoComponent(name="test_component", notebook_path=str(sample_notebook))

    op = component.to_op()
    assert op is not None


def test_marimo_component_to_asset(sample_notebook: Path):
    """Test converting component to asset."""
    component = MarimoComponent(name="test_component", notebook_path=str(sample_notebook))

    asset = component.to_asset()
    assert asset is not None
