# Brainlabs Campaign Budget Tracker

A campaign budget tracking tool for account managers. Track ad spend against budgets across campaigns, with automatic status calculation.

## Features

- Add campaigns with a name, budget, and current spend
- Automatic status calculation (server-side, never stored):
  - **OK** — spend is below 80% of budget
  - **Warning** — spend is between 80% and 100% of budget
  - **Overspent** — spend meets or exceeds budget
- Status displayed as colour-coded chips (green / amber / red)
- Budgets and spend shown in GBP (£)

## Stack

| Layer | Technology |
|---|---|
| Backend | Django 5, Django REST Framework, PostgreSQL |
| Frontend | React 18, Material UI v5, Vite |
| Infrastructure | Docker, Docker Compose, Nginx, Gunicorn |

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose

## Running the app

```bash
# 1. Clone the repository
git clone <repo-url>
cd brainlabs

# 2. Create your environment file
cp .env.example .env

# 3. Build and start all services
docker compose up --build
```

Visit [http://localhost](http://localhost) in your browser.

The app is ready when you see logs from all three services (`db`, `backend`, `frontend`). The backend runs migrations automatically on startup.

## Environment variables

All configuration lives in `.env`. The defaults in `.env.example` work for local development.

| Variable | Description | Default |
|---|---|---|
| `SECRET_KEY` | Django secret key — **change this in production** | `replace-me-...` |
| `DEBUG` | Django debug mode | `False` |
| `ALLOWED_HOSTS` | Comma-separated allowed hostnames | `localhost,127.0.0.1` |
| `POSTGRES_DB` | Database name | `brainlabs` |
| `POSTGRES_USER` | Database user | `brainlabs` |
| `POSTGRES_PASSWORD` | Database password | `changeme` |
| `CORS_ALLOWED_ORIGINS` | Comma-separated allowed CORS origins | `http://localhost` |

To generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

## API

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/campaigns/` | List all campaigns |
| `POST` | `/api/campaigns/` | Create a campaign |

**Create campaign — request body:**
```json
{
  "name": "Spring Sale",
  "budget": "5000.00",
  "spend": "1200.00"
}
```

## Running tests

```bash
docker compose run --rm backend python manage.py test campaigns --verbosity=2
```

## Development

The backend source is mounted as a volume (`./backend:/app`), so code changes are picked up without rebuilding the image. You will need to restart the backend service for changes to take effect:

```bash
docker compose restart backend
```

To run a Django management command:
```bash
docker compose exec backend python manage.py <command>
```

To open a database shell:
```bash
docker compose exec db psql -U brainlabs -d brainlabs
```
