.PHONY: test run

test:
	uv run pytest

run:
	uv run --env-file .env python main.py
