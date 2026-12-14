# Contributing

Bug reports and pull requests are welcome.

## Development

The project uses [uv](https://docs.astral.sh/uv/). This installs the package
with the test and lint tools into `.venv`:

```sh
uv sync --extra docs
```

Run the same checks CI runs before opening a pull request:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
uv run python -m django makemigrations --check --dry-run --settings tests.settings
uv export --locked --all-extras --no-emit-project --format requirements-txt > requirements.txt
uv run pip-audit --strict --disable-pip -r requirements.txt
uv run sphinx-build -W -b html docs docs/_build/html
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
