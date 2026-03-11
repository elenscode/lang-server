# Repository Guidelines

## Project Structure & Module Organization
This repository is a Python service managed with `uv`. Core code lives under `lang_server/`:

- `lang_server/app.py`: FastAPI app factory.
- `lang_server/api/`: OpenAI-compatible routes and Pydantic schemas.
- `lang_server/services/`: facade and chat orchestration logic.
- `lang_server/registry/`: static model-to-graph registration.
- `lang_server/graphs/`: adapter contracts and LangGraph implementations.
- `tests/`: unit and API tests.

Use `main.py` only as a thin local entrypoint. Keep LangGraph-specific state mapping inside `lang_server/graphs/`, not in the API layer.

## Build, Test, and Development Commands
Use `uv` for dependency management and command execution:

- `uv sync --group dev`: install runtime and development dependencies.
- `uv run lang-server`: start the FastAPI server.
- `uv run pytest`: run the test suite.
- `uv run python -m compileall lang_server tests main.py`: quick syntax validation.

Let `uv` manage the virtual environment; do not commit `.venv/`.

## Coding Style & Naming Conventions
Follow normal Python conventions:

- Use 4-space indentation and UTF-8 text files.
- Prefer `snake_case` for functions, variables, and module names.
- Use `PascalCase` for classes.
- Keep functions focused and avoid mixing CLI bootstrapping with business logic in `main.py`.

Write code that is compatible with `ruff`/`black` style expectations so those tools can be added later without large rewrites.

## Testing Guidelines
Tests use `pytest`. When adding coverage:

- Place them under `tests/`.
- Name files `test_<feature>.py`.
- Cover both expected behavior and failure paths.

For new endpoints or graph adapters, include at least one API-level test and one failure-path test.

## Commit & Pull Request Guidelines
The Git history is still early, so use short, imperative commit messages such as `feat: add workflow adapter` or `fix: reject unsupported stream requests`.

Pull requests should include:

- A brief description of the change and its motivation.
- Test notes with the commands you ran.
- Linked issue references when applicable.

Keep PRs narrow in scope so review stays fast and behavioral changes are easy to verify.
