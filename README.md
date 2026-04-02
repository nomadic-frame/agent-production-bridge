# Agent Production Bridge

A plug-and-play integration layer that transforms any agent prototype into production-ready infrastructure in <2 weeks.

## Features

- **Automated Legacy Integration Adapter Generator**: Scans REST APIs, GraphQL, databases and auto-generates adapter code
- **Quality Guardrails Engine**: Real-time hallucination detection, infinite loop prevention, quality monitoring
- **Visual Orchestration Workflow Builder**: No-code drag-and-drop interface with pre-built templates
- **Real-Time Observability Dashboard**: Decision chains, cost tracking, failure analysis
- **One-Click Production Deployment**: Automated provisioning with auto-scaling and rollback

## Quick Start

```bash
# Clone and setup
git clone <repo-url>
cd agent-production-bridge
cp .env.example .env
# Edit .env with your credentials

# Run with Docker
docker-compose up -d

# Access the dashboard
open http://localhost:3000
```

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  Web UI │ REST API │ CLI │ Visual Builder                       │
└────────────────────────┬────────────────────────────────────────┘
                         │
              ┌──────────┴──────────┐
              │   API Gateway        │
              └──────────┬──────────┘
                         │
┌────────────────────────┼────────────────────────────────────────┐
│  Adapter Generator │ Quality Guardrails │ Orchestration (Temporal)│
│  Observability     │ Deployment         │ Agent Runtime           │
└────────────────────────┼────────────────────────────────────────┘
                         │
              ┌──────────┴──────────┐
              │  PostgreSQL │ Redis │
              └─────────────────────┘
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `DATABASE_URL` | PostgreSQL connection string | Yes |
| `REDIS_URL` | Redis connection string | Yes |
| `TEMPORAL_HOST` | Temporal server host | Yes |
| `JWT_SECRET` | Secret for JWT tokens | Yes |

## Supported Integrations

- Salesforce REST API
- SAP ERP OData API
- PostgreSQL, MySQL
- Custom REST APIs (OpenAPI 3.0+)

## License

MIT
