.PHONY: dev test
init:
	uv sync
dev:
	uv run uvicorn src.main:app --reload
test:
	uv run pytest