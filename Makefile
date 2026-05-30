.PHONY: help setup up down logs clean test

help:
	@echo "Community Issue Reporting Platform - Development Commands"
	@echo ""
	@echo "make setup    - Initial setup (create .env files, start databases)"
	@echo "make up       - Start all services with Docker Compose"
	@echo "make down     - Stop all services"
	@echo "make logs     - View logs from all services"
	@echo "make clean    - Remove all containers and volumes"
	@echo "make test     - Run all tests"
	@echo ""

setup:
	@bash setup.sh

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

clean:
	docker-compose down -v
	rm -rf backend/__pycache__
	rm -rf backend/.pytest_cache
	rm -rf frontend/node_modules
	rm -rf frontend/dist

test:
	@echo "Running backend tests..."
	cd backend && pytest
	@echo "Running frontend tests..."
	cd frontend && npm test
