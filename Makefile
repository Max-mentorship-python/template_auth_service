.PHONY: up down build logs test lint lint-fix format help

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f

test:
	python -m pytest tests/ -v

lint:
	python -m ruff check .

lint-fix:
	python -m ruff check . --fix

format:
	python -m ruff format .

help:
	@echo "Project commands:"
	@echo "  make up              - Start the service"
	@echo "  make down            - Stop the service"
	@echo "  make build           - Build the image"
	@echo "  make logs            - Show logs"
	@echo "  make test            - Run tests"
	@echo "  make lint            - Run linter"
	@echo "  make lint-fix        - Fix linter issues"
	@echo "  make format          - Format code"