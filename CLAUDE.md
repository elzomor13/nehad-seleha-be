# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

**Run locally (without Docker):**
```bash
python manage.py runserver
python manage.py migrate
python manage.py createsuperuser
```

**Run with Docker (standard workflow):**
```bash
docker compose up --build        # first run or after dependency changes
docker compose up                # subsequent runs
docker compose down -v           # stop and remove volumes
```

**Django management inside the container:**
```bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py makemigrations
```

**Run tests:**
```bash
python manage.py test nehad
docker compose exec web python manage.py test nehad
```

## Architecture

The project is a Django 6 + Django REST Framework backend. Django's project config lives in `config/` (settings, urls, wsgi, asgi); the single Django app is `nehad/`.

**URL structure:**
- `/admin/` — Django admin
- `/api/` — REST API (rooted in `nehad/urls.py`)

**App layout (`nehad/`):**
- `models/` — one file per model, all exported from `models/__init__.py`. Every new model goes here and must be imported in `__init__.py`.
- `serializers.py` — DRF serializers
- `views.py` — DRF views
- `urls.py` — app-level URL patterns, included into `config/urls.py` under `api/`
- `admin.py` — all models registered here

**Models:**
- `News` — bilingual (Arabic/English) news items with a category (`SHOW_NEWS` / `THEATER_NEWS`), a poster image, and `created_by`/`updated_by` FK to `User`. These two fields are auto-populated in `NewsAdmin.save_model` and hidden from the admin form via `exclude`.
- `Inquiry` — contact/reservation submissions with type (`INFO`, `RESERVATION`, `RECOMMENDATION`, `COMPLAINT`) and read/unread status.

**Docker setup:**
- `python:3.14-slim` base image; gunicorn as the WSGI server.
- Static files are collected at image build time (`RUN SECRET_KEY=dummy python manage.py collectstatic`) and served by WhiteNoise middleware — no Nginx or static volume needed.
- `entrypoint.sh` runs `migrate` then hands off to gunicorn.
- PostgreSQL 17 is the database in Docker; SQLite is the fallback when no `DB_*` env vars are set (local dev without Docker).
- Media files (`MEDIA_ROOT`) are stored in a named Docker volume (`media_volume`).

**Environment variables** (defined in `.env` for Docker):
| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DEBUG` | `True` / `False` |
| `ALLOWED_HOSTS` | Comma-separated hosts |
| `DB_ENGINE` | e.g. `django.db.backends.postgresql` |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | Database connection |
