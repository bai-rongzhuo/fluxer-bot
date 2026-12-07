.PHONY: help build run format lint

help:
	@echo "Available targets:"
	@echo "  build  - Build the Docker image for the bot"
	@echo "  run    - Run the bot using Docker"
	@echo "  format - Format the code using ruff"
	@echo "  lint   - Lint the code using ruff and pyright"

build:
	docker build -t fluxer-bot .

run:
	docker run --rm --env-file .env  --name fluxer-bot fluxer-bot

format:
	uv run ruff format
	uv run ruff check --fix

lint:
	uv run ruff check
	uv run pyright
