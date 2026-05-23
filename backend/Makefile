.PHONY: help install dev prod test lint format clean docker-build docker-up docker-down

help:
	@echo "Q SYNC Backend - Available Commands"
	@echo "===================================="
	@echo "make install          - Install dependencies"
	@echo "make dev              - Run development server"
	@echo "make prod             - Run production server"
	@echo "make test             - Run tests"
	@echo "make lint             - Run code linting"
	@echo "make format           - Format code with black"
	@echo "make clean            - Remove cache and artifacts"
	@echo "make docker-build     - Build Docker image"
	@echo "make docker-up        - Start Docker containers"
	@echo "make docker-down      - Stop Docker containers"

install:
	pip install -r requirements.txt

dev:
	python run.py

prod:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4

test:
	pytest -v

lint:
	flake8 app --max-line-length=120

format:
	black app

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete

docker-build:
	docker build -t qsync-backend:latest .

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f backend
