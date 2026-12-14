# Repository Guidelines

## Project Structure & Module Organization

`main.py` is the command-line entry point: it reads prompts, initializes a LangChain chat model, and prints the response. `src/` is the package location for additional application code. Keep tests in `tests/`, alongside `tests/test_main.py`. Dependencies and Python requirements live in `pyproject.toml`; `uv.lock` records resolved dependencies. The repository currently has no dedicated assets directory.

## Build, Test, and Development Commands

Use Python 3.15 or newer and `uv` to manage the environment and dependencies.

- `uv sync` installs project and development dependencies.
- `make run` loads `.env` and starts the interactive application.
- `make test` runs the pytest suite through `uv`.
- `uv run ruff check .` checks Python code with Ruff.
- `uv run ruff format --check .` checks formatting; use `uv run ruff format .` to apply it.

There is no separate build target in the Makefile.

## Coding Style & Naming Conventions

Follow the existing Python style: four-space indentation, snake_case for modules and functions, and descriptive names. Group standard-library imports before third-party imports. Use Ruff for linting and formatting; its configuration defaults apply unless the project adds explicit settings.

## Testing Guidelines

Use pytest, name files `test_*.py`, and name test functions `test_*`. Use test-driven development (TDD): write a failing test for the desired behavior before implementing it, then make it pass and refactor. Structure every test using Arrange, Act, Assert (AAA).

Use black-box tests that verify observable behavior rather than implementation details. Isolate environment variables, input, and external model calls with `monkeypatch` or mocks as needed; tests should not require provider credentials or network access. No coverage threshold is currently configured.

## Commit & Pull Request Guidelines

The repository has no commit history yet, so no established commit convention can be inferred. Write concise, imperative commit subjects describing the change. In pull requests, explain the behavior changed, link any relevant issue, and report the checks run. Include screenshots when a change affects a visual interface.

## Configuration & Secrets

Copy `.env.example` to `.env` and set `LLM_PROVIDER`, `LLM_MODEL`, and the relevant provider API key. Keep credentials in the ignored `.env` file; update `.env.example` with placeholders when configuration changes.

## Agent skills

### Issue tracker

Issues and specs are tracked as local Markdown files in `.scratch/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Triage uses the five default label names as status values. See `docs/agents/triage-labels.md`.

### Domain docs

This repository uses a single-context layout. See `docs/agents/domain.md`.
