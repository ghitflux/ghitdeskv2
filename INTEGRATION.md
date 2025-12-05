# Integration Branch

This branch contains both backend and frontend for full-stack development.

## Structure

- **Backend**: `./backend` - Django 5.0 + DRF multi-tenant API
- **Frontend**: `./frontend` - React 19.2 + Vite application
- **Docker**: `docker-compose.yml` - PostgreSQL database

## Purpose

Use this branch for:
- Full-stack feature development
- End-to-end integration testing
- Frontend-backend coordination
- Complete application deployments

## Other Branches

- **main**: Source of truth with both backend and frontend
- **repoback**: Backend-only development (frontend directory excluded)
- **repofront**: This integration branch

## Quick Start

1. Start PostgreSQL: `docker-compose up -d postgres`
2. Backend: `cd backend && python manage.py runserver`
3. Frontend: `cd frontend && npm run dev`

See [README.md](README.md) for full setup instructions.
