.PHONY: install run build debug clean test lint lint-strict

PYTHON ?= python3

install:
	uv sync

run:
	uv run $(PYTHON) a_maze_ing.py config.txt

build:
	uv build --wheel -o .

debug:
	uv run $(PYTHON) -m pdb a_maze_ing.py config.txt

test:
	uv run pytest -q

clean:
	$(PYTHON) -c "import pathlib, shutil; [shutil.rmtree(p) if p.is_dir() else p.unlink() for p in pathlib.Path('.').rglob('__pycache__') if '.venv' not in p.parts]; [shutil.rmtree(pathlib.Path(d), ignore_errors=True) for d in ('.mypy_cache', '.pytest_cache', '.ruff_cache')]"

lint:
	uv run flake8 .
	uv run mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	uv run flake8 .
	uv run mypy . --strict
