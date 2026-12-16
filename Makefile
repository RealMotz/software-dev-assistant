.PHONY: test run cli

test:
	uv run python -m pytest

run:
	uv run --env-file .env python -m streamlit run main.py

cli:
	uv run --env-file .env python -m src.cli
