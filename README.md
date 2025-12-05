# GhitDesk v2 - Multi-Tenant Help Desk Platform

Modern multi-tenant help desk platform built with Django and React.

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose

### Setup

1. **Clone repository**
   ```bash
   git clone <repository-url>
   cd ghitdesk_v2
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start PostgreSQL**
   ```bash
   docker-compose up -d postgres
   ```

4. **Setup backend**
   ```bash
   cd backend
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   python manage.py migrate_schemas --shared
   python manage.py createsuperuser --schema=public
   python manage.py runserver
   ```

5. **Create tenant** (new terminal)
   ```bash
   curl -X POST http://localhost:8000/api/tenants/create/ \
     -H "Content-Type: application/json" \
     -d "{\"name\":\"My Company\",\"slug\":\"mycompany\",\"domain\":\"mycompany.localhost\"}"

   # Update .env: VITE_TENANT=mycompany
   ```

6. **Setup frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

7. **Access application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000/api
   - Django Admin: http://localhost:8000/admin

## Architecture

- **Backend**: Django 5.0 + DRF + django-tenants
- **Frontend**: React 19.2 + Vite + TypeScript
- **Database**: PostgreSQL 15 (Docker)
- **Authentication**: JWT
- **Multi-tenancy**: Schema-per-tenant isolation

## Project Structure

```
ghitdesk_v2/
├── backend/               # Django backend
│   ├── apps/             # Django apps
│   │   ├── organizations/  # Tenant management
│   │   ├── accounts/       # User management
│   │   ├── tickets/        # Ticketing system
│   │   ├── tasks/          # Task management
│   │   ├── contacts/       # Contact management
│   │   ├── events/         # Calendar events
│   │   ├── automations/    # Workflow automation
│   │   └── ai/             # AI integrations
│   └── backend/          # Django settings
├── frontend/             # React frontend
│   ├── components/       # React components
│   ├── services/         # API services
│   └── types.ts          # TypeScript types
└── docker-compose.yml    # Docker services
```

## Development Branches

- `main`: Production-ready (both backend + frontend)
- `repoback`: Backend-only development
- `repofront`: Full-stack integration

## API Endpoints

### Authentication
- `POST /api/auth/token/` - Obtain JWT token
- `POST /api/auth/token/refresh/` - Refresh token
- `GET /api/auth/me/` - Current user info

### Tenant Management
- `POST /api/tenants/create/` - Create new tenant
- `GET/POST /api/organizations/` - Organization CRUD

### Resources
- `GET/POST/PATCH/DELETE /api/tickets/` - Ticket management
- `GET/POST/PATCH/DELETE /api/tasks/` - Task management
- `GET/POST/PATCH/DELETE /api/contacts/` - Contact management
- `GET/POST/PATCH/DELETE /api/events/` - Event management
- `GET/POST /api/automations/flows/` - Automation flows

### Tenant Resolution

**Production**: Subdomain (`{tenant}.domain.com`)

**Development**: X-Tenant header
```bash
curl http://localhost:8000/api/tickets/ \
  -H "X-Tenant: acme" \
  -H "Authorization: Bearer <token>"
```

## Troubleshooting

### PostgreSQL Connection Failed

```bash
# Check Docker status
docker-compose ps
docker-compose logs postgres

# Recreate container (NEVER use SQLite fallback!)
docker-compose down -v
docker-compose up -d postgres
```

### CORS Errors

Verify `.env`:
```bash
CORS_ALLOW_ALL=true  # Development only
CORS_ALLOWED_ORIGINS=http://localhost:5173
```

### Migration Issues

```bash
# Development only - reset migrations
docker-compose down -v
docker-compose up -d postgres
python manage.py migrate_schemas --shared
```

## License

Proprietary - All rights reserved
