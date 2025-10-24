.PHONY: test lint type docs ci-local

test:
	pytest -q

lint:
	black --check . && isort --check-only . && flake8 .

type:
	mypy src

ci-local: lint type test
