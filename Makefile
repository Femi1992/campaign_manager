.PHONY: help build up up-detach down restart logs test migrate shell-backend shell-db clean

help:
	@echo "Usage: make <target>"
	@echo ""
	@echo "  build          Build all Docker images"
	@echo "  up             Start all services with logs in console (Ctrl+C to stop)"
	@echo "  up-detach      Start all services in background"
	@echo "  down           Stop all services"
	@echo "  restart        Restart all services"
	@echo "  logs           Tail logs for all services (Ctrl+C to exit)"
	@echo "  logs-backend   Tail backend logs only"
	@echo "  logs-frontend  Tail frontend logs only"
	@echo ""
	@echo "  test           Run Django tests inside the backend container"
	@echo "  migrate        Run Django migrations inside the backend container"
	@echo ""
	@echo "  shell-backend  Open a bash shell in the backend container"
	@echo "  shell-db       Open a psql shell in the database container"
	@echo ""
	@echo "  clean          Stop services and remove volumes (destroys DB data)"

# ── Docker Compose ────────────────────────────────────────────────────────────

build:
	docker compose build

up:
	docker compose up

up-detach:
	docker compose up -d

down:
	docker compose down

restart:
	docker compose down && docker compose up

logs:
	docker compose logs -f

logs-backend:
	docker compose logs -f backend

logs-frontend:
	docker compose logs -f frontend

# ── Django ────────────────────────────────────────────────────────────────────

test:
	docker compose run --rm backend python manage.py test campaigns --verbosity=2

migrate:
	docker compose run --rm backend python manage.py migrate

# ── Shells ────────────────────────────────────────────────────────────────────

shell-backend:
	docker compose run --rm backend bash

shell-db:
	docker compose exec db psql -U $${POSTGRES_USER:-brainlabs} -d $${POSTGRES_DB:-brainlabs}

# ── Cleanup ───────────────────────────────────────────────────────────────────

clean:
	docker compose down -v
