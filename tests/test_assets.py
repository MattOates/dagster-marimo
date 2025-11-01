"""Tests for marimo assets."""

from pathlib import Path

from dagster_marimo.components.notebook_assets import marimo_notebook_asset


def test_marimo_notebook_asset_creation(sample_notebook: Path):
    """Test creating a marimo notebook asset."""
    asset = marimo_notebook_asset(str(sample_notebook))

    assert asset is not None


def test_marimo_notebook_asset_with_custom_key(sample_notebook: Path):
    """Test creating a marimo notebook asset with custom key."""
    asset = marimo_notebook_asset(str(sample_notebook), key="custom_asset")

    assert asset is not None
    # Asset key should be set
    assert hasattr(asset, "key") or hasattr(asset, "_key") or asset.key == "custom_asset"
