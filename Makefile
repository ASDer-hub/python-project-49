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

brain-calc:
	uv run brain-calc

brain-gcd:
	uv run brain-gcd

brain-progression:
	uv run brain-progression

brain-prime:
	uv run brain-prime

.PHONY: install brain-games brain-even build package-install lint brain-prime brain-progression brain-gcd brain-calc