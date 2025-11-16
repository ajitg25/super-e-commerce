.PHONY: install run dev test clean help

help:  ## Show available commands
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install:  ## Install dependencies with Poetry
	poetry install

run:  ## Run the development server
	poetry run python main.py

dev: run  ## Alias for run

test:  ## Run tests (when implemented)
	poetry run pytest

format:  ## Format code with Black
	poetry run black .

lint:  ## Run Ruff linter
	poetry run ruff check .

clean:  ## Clean cache and temporary files
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .mypy_cache .ruff_cache
	rm -rf dist build *.egg-info

shell:  ## Activate Poetry shell
	poetry shell

update:  ## Update dependencies
	poetry update

