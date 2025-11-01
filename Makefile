.PHONY: help install install-dev format lint type-check test test-cov clean build docs-install docs-build docs-serve

# Default target
help:
	@echo "Available targets:"
	@echo "  make install       - Install package and dependencies"
	@echo "  make install-dev   - Install package with dev dependencies"
	@echo "  make format        - Format code with ruff"
	@echo "  make lint          - Lint code with ruff"
	@echo "  make type-check    - Type check with mypy"
	@echo "  make test          - Run tests with pytest"
	@echo "  make test-cov      - Run tests with coverage"
	@echo "  make test-doctest  - Run doctests"
	@echo "  make check         - Run lint, type-check, and test"
	@echo "  make clean         - Clean build artifacts"
	@echo "  make build         - Build package with uv"
	@echo "  make docs-install  - Install docs dependencies"
	@echo "  make docs-build    - Build documentation"
	@echo "  make docs-serve    - Serve documentation locally"
	@echo "  make all           - Run format, lint, type-check, and test"

# Install package and dependencies (sync project)
install:
	uv sync

# Install package with dev dependencies
install-dev:
	uv sync --extra dev

# Format code
format:
	uv run ruff format .

# Check formatting (CI)
format-check:
	uv run ruff format --check .

# Lint code
lint:
	uv run ruff check .

# Type check
type-check:
	uv run mypy src/

# Run tests
test:
	uv run pytest

# Run tests with coverage
test-cov:
	uv run pytest --cov=dagster_marimo --cov-report=term-missing --cov-report=html

# Run doctests
test-doctest:
	uv run pytest --doctest-modules --doctest-plus

# Run all checks (lint, type-check, test)
check: lint type-check test

# Run all checks including format
all: format check

# Clean build artifacts
clean:
	rm -rf build dist *.egg-info .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage
	find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true

# Build package
build:
	uv build

# Install docs dependencies and serve
docs-install:
	uv sync --extra dev --extra docs

# Build documentation
docs-build:
	uv run mkdocs build

# Serve documentation locally
docs-serve:
	uv run mkdocs serve

