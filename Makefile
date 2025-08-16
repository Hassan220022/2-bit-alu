.PHONY: help install test lint format clean docs build

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install Python dependencies
	pip install -r requirements.txt

install-dev: ## Install development dependencies
	pip install -r requirements.txt
	pip install pytest black flake8

test: ## Run unit tests
	python -m pytest tests/ -v

lint: ## Run linting
	flake8 src/ tests/
	black --check src/ tests/

format: ## Format code
	black src/ tests/

clean: ## Clean build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf src/__pycache__/
	rm -rf tests/__pycache__/
	rm -rf .pytest_cache/
	rm -rf temp_html/
	find . -name "*.pyc" -delete

docs: ## Generate documentation PDFs
	python convert_all_docs.py

build: ## Build the package
	python setup.py sdist bdist_wheel

run-simulator: ## Run the command-line simulator
	python src/alu_simulator.py

run-visualizer: ## Run the GUI visualizer
	python src/alu_visualizer.py

all: install-dev test lint docs ## Run all checks and build docs