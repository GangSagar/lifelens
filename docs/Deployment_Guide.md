# Deployment Guide: LifeLens

## Table of Contents
1. [Local Development Environment Setup](#1-local-development-environment-setup)
2. [Docker Compose Configuration](#2-docker-compose-configuration)
3. [Cloud Hosting (Vercel & Render)](#3-cloud-hosting-vercel--render)
4. [Environment Variables Reference](#4-environment-variables-reference)
5. [Backup & Recovery Strategy](#5-backup--recovery-strategy)

---

## 1. Local Development Environment Setup

To run LifeLens locally without cloud dependencies:
1.  **Clone workspace**: Navigate to your workspace directory.
2.  **Spin up local PostgreSQL and Redis services** using Docker Compose.
3.  **Run backend**: Spin up virtualenv, execute migrations, and run server:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver
    ```
4.  **Run frontend**: Install node dependencies and spin up dev server:
    ```bash
    npm install
    npm run dev
    ```

---

## 2. Docker Compose Configuration

We provide a `docker-compose.yml` file in the root for single-command deployments:

```yaml
version: '3.8'

services:
  db:
    image: postgres:15-alpine
    container_name: lifelens-db
    environment:
      POSTGRES_DB: lifelens
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: local_dev_password
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    container_name: lifelens-cache
    ports:
      - "6379:6379"

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: lifelens-backend
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - ./backend:/app
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgres://postgres:local_dev_password@db:5432/lifelens
      - REDIS_URL=redis://redis:6379/0
      - DEBUG=True
    depends_on:
      - db
      - redis

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: lifelens-frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
    depends_on:
      - backend

volumes:
  pgdata:
```

---

## 3. Cloud Hosting (Vercel & Render)

### 3.1 Frontend: Vercel
*   Configure project framework: `Next.js`.
*   Link Github repository.
*   Bind environment variables (`NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`, `NEXT_PUBLIC_API_URL`).
*   Deploy via automated webhook triggered on commits to `main` branch.

### 3.2 Backend: Render
*   Deploy as a **Web Service** with runtime `Python 3`.
*   Build Command: `pip install -r backend/requirements.txt`.
*   Start Command: `gunicorn backend.config.wsgi:application --bind 0.0.0.0:$PORT`.
*   Bind environment variables (Database credentials, Clerk keys, secret tokens).

### 3.3 Database: Neon PostgreSQL
*   Generate Neon PostgreSQL instance.
*   Retrieve connection string (`postgres://...`).
*   Paste connections details to Render environment variables.

---

## 4. Environment Variables Reference

### Backend variables
*   `DATABASE_URL`: Neon PostgreSQL connection string.
*   `CLERK_FRONTEND_API`: Clerk project identifier.
*   `CLERK_JWKS_URL`: JWKS endpoint to verify frontend JWTs.
*   `GEMINI_API_KEY`: API key for Gemini LLM summaries (Optional).
*   `OLLAMA_ENDPOINT`: API host for local Ollama summaries (Optional).
*   `ALLOWED_HOSTS`: Domain authorization checklist.
*   `SECRET_KEY`: Django secret key.

---

## 5. Backup & Recovery Strategy

Since self-hosters and analytics users store years of sensitive behavioral history, backups are automated via cron scripts:
*   **Database Export**: Periodically run `pg_dump` on Neon databases:
    ```bash
    pg_dump $DATABASE_URL -F c -b -v -f "/backups/lifelens_db_backup_$(date +%F).dump"
    ```
*   **Frequency**: Daily snapshots retained for 7 days; weekly snapshots retained for 4 weeks.
*   **Restoration**: Restore database via:
    ```bash
    pg_restore -d $DATABASE_URL --clean --no-acl --no-owner /backups/lifelens_db_backup_xxxx.dump
    ```
