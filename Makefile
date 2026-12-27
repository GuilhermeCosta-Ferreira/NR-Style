.PHONY: format lint types test dev

format:
	poetry run black .

lint:
	poetry run pylint src scripts tests

types:
	poetry run pyright

test:
	poetry run pytest

dev: format lint types test
