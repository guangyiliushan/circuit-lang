# Contributing to CircuitLang

Thanks for your interest in contributing! This short guide helps you set up the environment and make high-quality contributions.

## Development Setup

- Python 3.10+
- Recommended tools: `poetry` or `pip` + `venv`
- Suggested commands (to be finalized once pyproject is available):
  - Lint: `ruff . && black --check . && isort --check-only .`
  - Type check (optional): `mypy .`
  - Tests: `pytest`

## Code Style

- Formatting: black, isort
- Lint: ruff (or flake8)
- Typing: prefer type hints; mypy optional in early phase
- Keep functions/classes small and focused; follow existing patterns

## Testing

- Add unit tests for new features and bug fixes
- Cover core logic (Entity/Port/Net), validators, and exporters
- For exporters, prefer golden-file comparisons for generated artifacts

## Commit and PR Process

- Use feature branches: `feature/<topic>` or `fix/<issue>`
- PR description should include: Problem / Solution / Impact / QA Steps
- Conventional Commits recommended
- Make sure CI (lint → type-check → tests → build) passes

## Reporting Issues

- Provide environment info, steps to reproduce, expected vs actual results
- Include minimal reproducer code if possible

## License

By contributing, you agree that your contributions will be licensed under the project’s LICENSE.