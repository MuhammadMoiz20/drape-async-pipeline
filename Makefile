.PHONY: test install dev

install:
	pip install -e ".[dev,redis]"

test:
	pytest -q

dev:
	python -m drape.cli --handler examples.print_handler:handler
