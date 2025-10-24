# Contributing

## Development Setup
1. Create a virtual environment; install `-r requirements.txt`; `pip install -e .`
2. Install git hooks: `pre-commit install`
3. Run tests: `pytest -q`

## Branch / Commit
- Feature branches: `feat/<short-name>`
- Conventional commits are encouraged (e.g., `feat:`, `fix:`, `docs:`).
- Add or update tests with code changes.

## Pull Requests
- Link issues, describe motivation, include perf/accuracy deltas.
- Ensure `make ci-local` passes. CI must be green to merge.

## Reporting Issues
Use the issue template. Provide:
- OS, Python version, exact commands
- Minimal reproducible example
