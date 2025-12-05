# GhitDesk Backend (Django + DRF + django-tenants)

## Setup rápido
1) Criar e ativar virtualenv (opcional)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

2) Expor variáveis de ambiente (exemplo local)
```bash
export POSTGRES_DB=ghitdesk
export POSTGRES_USER=ghitdesk
export POSTGRES_PASSWORD=ghitdesk
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432
export DJANGO_SECRET_KEY=change-me
export VITE_API_URL=http://localhost:8000/api
```

3) Criar esquema público e tabelas compartilhadas
```bash
python manage.py migrate_schemas --shared
```

4) Criar um tenant (org) e schema dedicado
```bash
python manage.py migrate_schemas --tenant    # roda migrations em todos os tenants existentes

# via API (dev): cria org + domínio + schema
curl -X POST http://localhost:8000/api/tenants/create/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Acme Inc","slug":"acme","domain":"acme.localhost"}'
```

5) Criar superuser no schema público
```bash
python manage.py createsuperuser --schema=public
```

6) Rodar servidor
```bash
python manage.py runserver
```

### Resumo de rotas base
- Autenticação JWT: `POST /api/auth/token/`, `POST /api/auth/token/refresh/`, `GET /api/auth/me/`
- Usuários: `/api/auth/users/`
- Organizações/Domínios: `/api/organizations/`, `/api/domains/`, `POST /api/tenants/create/`
- Tickets: `/api/tickets/` (+ `POST /api/tickets/{id}/add_message/`, `GET /api/tickets/metrics/summary/`)
- Conversas/Mensagens: `/api/conversations/`, `/api/messages/`
- Tasks/Subtasks: `/api/tasks/`, `/api/subtasks/`
- Contacts: `/api/contacts/`
- Events: `/api/events/`
- Automations: `/api/automations/flows/`, `/api/automations/nodes/`, `/api/automations/connections/`

### Tenant resolution
- Produção: subdomínio (`{org}.dominio.com`) via `TenantRoutingMiddleware`.
- Dev: header `X-Tenant: <slug/schema>` como atalho.
