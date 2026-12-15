.PHONY: test run web

test:
	uv run python -m pytest

run:
	uv run --env-file .env python main.py

web:
	uv run python -m streamlit run src/app.py
