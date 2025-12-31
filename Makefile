.PHONY: setup test lint fmt

setup:
	python -m pip install -e .[dev]
	torchvision --help >/dev/null
	echo "Env ready"

test:
	pytest

lint:
	ruff check src problems tests

fmt:
	black src problems tests
