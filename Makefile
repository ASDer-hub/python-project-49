WHEEL = $(wildcard dist/*.whl)

install:
	uv sync

brain-games:
	uv run brain-games

build:
	uv build

package-install:
	uv tool install $(WHEEL)

lint:
	uv run ruff check src

brain-even:
	uv run brain-even

.PHONY: install brain-games brain-even