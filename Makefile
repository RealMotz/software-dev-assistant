.PHONY: test run

test:
	uv run python -m pytest

run:
	uv run --env-file .env python main.py
