# BLUEPRINT.md — Agent Production Bridge

## Purpose
A plug-and-play integration layer that transforms any agent prototype into production-ready infrastructure in <2 weeks, featuring automated legacy integration adapters, quality guardrails, orchestration simplification, and real-time observability.

**Status:** BLUEPRINT_DONE — Ready for CODER  
**Priority:** HIGH | Revenue: $2.4M ARR potential  
**Build Time:** 4 weeks  
**Created:** 2026-04-02

---

## Architecture Overview

### High-Level Design
```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT LAYER                                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐ │
│  │ Web UI       │  │ REST API     │  │ CLI          │  │ Visual Builder   │ │
│  │ (React)      │  │ (FastAPI)    │  │ (Python)     │  │ (React + D3.js)  │ │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └────────┬─────────┘ │
└─────────┼────────────────┼────────────────┼─────────────────┼──────────┘
          │                │                │                 │
          └────────────────┴────────────────┴─────────────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    │   API GATEWAY LAYER        │
                    │   (FastAPI + Auth)         │
                    └─────────────┬─────────────┘
                                  │
┌─────────────────────────────────────────────────────────────────────────────┐
│                          CORE SERVICES LAYER                                 │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────────┐  │
│  │ Adapter          │  │ Quality          │  │ Orchestration            │  │
│  │ Generator        │  │ Guardrails       │  │ Engine                   │  │
│  │ Service          │  │ Service          │  │ (Temporal.io)            │  │
│  │                  │  │                  │  │                          │  │
│  │ • REST Scanner   │  │ • Hallucination  │  │ • Workflow Runner        │  │
│  │ • GraphQL Parser │  │   Detection      │  │ • Agent Routing          │  │
│  │ • DB Connector   │  │ • Loop Detection │  │ • State Management       │  │
│  │ • Code Gen       │  │ • Confidence     │  │ • Human-in-Loop          │  │
│  │   (Node/Py)      │  │   Scoring        │  │   Handoff                │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────────────┘  │
│                                                                             │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────────┐  │
│  │ Observability    │  │ Deployment       │  │ Agent Runtime            │  │
│  │ Service          │  │ Service          │  │ (Abstracted)             │  │
│  │                  │  │                  │  │                          │  │
│  │ • Decision Chain │  │ • AWS/GCP/Azure  │  │ • LangChain/LangGraph    │  │
│  │ • Cost Tracking  │  │ • Auto-Scaling   │  │ • Custom Agents          │  │
│  │ • Failure Analysis│  │ • Load Balancer │  │ • External Agents        │  │
│  │ • Reporting      │  │ • Health Checks  │  │                          │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
                                  │
┌─────────────────────────────────────────────────────────────────────────────┐
│                              DATA LAYER                                      │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────────┐  │
│  │ PostgreSQL       │  │ Redis            │  │ Pinecone                 │  │
│  │ (Metadata/Config)│  │ (Cache/Session)  │  │ (Vector Store)           │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
                                  │
┌─────────────────────────────────────────────────────────────────────────────┐
│                          EXTERNAL INTEGRATIONS                               │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │ Salesforce │  │ SAP ERP    │  │ PostgreSQL │  │ Custom API │            │
│  └────────────┘  └────────────┘  └────────────┘  └────────────┘            │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Service Communication Pattern
- **Synchronous:** FastAPI REST APIs for CRUD operations
- **Asynchronous:** Temporal.io for durable workflow execution
- **Event-Driven:** Redis pub/sub for real-time updates
- **Streaming:** WebSocket for live observability dashboard

---

## File Structure

```
/data/.openclaw/workspace-neo/ventures/builds/agent-production-bridge/
├── README.md                              # Project overview and quick start
├── docker-compose.yml                     # Local development orchestration
├── Dockerfile                             # Container definition
├── requirements.txt                       # Python dependencies
├── package.json                           # Node.js dependencies (adapter gen)
│
├── config/
│   ├── settings.yaml                      # Application configuration
│   ├── logging.yaml                       # Log configuration
│   └── security.yaml                      # RBAC, encryption settings
│
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py                        # FastAPI application entry
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── adapters.py                # Adapter CRUD endpoints
│   │   │   ├── guardrails.py              # Guardrails config endpoints
│   │   │   ├── workflows.py               # Workflow CRUD endpoints
│   │   │   ├── deployments.py             # Deployment endpoints
│   │   │   ├── observability.py           # Metrics/query endpoints
│   │   │   └── auth.py                    # Authentication endpoints
│   │   └── middleware/
│   │       ├── __init__.py
│   │       ├── auth.py                    # JWT validation
│   │       └── rate_limit.py              # Rate limiting
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── adapter_generator/
│   │   │   ├── __init__.py
│   │   │   ├── scanner.py                 # System scanner (REST/GraphQL/DB)
│   │   │   ├── parser.py                  # OpenAPI/GraphQL schema parser
│   │   │   ├── generator.py               # Code generation engine
│   │   │   ├── templates/
│   │   │   │   ├── rest_adapter.py.j2     # REST adapter template
│   │   │   │   ├── graphql_adapter.py.j2  # GraphQL adapter template
│   │   │   │   └── db_adapter.py.j2       # Database adapter template
│   │   │   └── auth/
│   │   │       ├── oauth_handler.py
│   │   │       ├── api_key_handler.py
│   │   │       └── sso_handler.py
│   │   │
│   │   ├── guardrails/
│   │   │   ├── __init__.py
│   │   │   ├── engine.py                  # Main guardrails orchestrator
│   │   │   ├── hallucination_detector.py  # Confidence + pattern detection
│   │   │   ├── loop_detector.py           # Infinite loop detection
│   │   │   ├── quality_monitor.py         # Output quality tracking
│   │   │   ├── auto_corrector.py          # Self-healing logic
│   │   │   └── models/
│   │   │       ├── confidence_scorer.py
│   │   │       └── pattern_matcher.py
│   │   │
│   │   ├── orchestration/
│   │   │   ├── __init__.py
│   │   │   ├── temporal_client.py         # Temporal.io client
│   │   │   ├── workflow_engine.py         # Workflow execution
│   │   │   ├── agent_router.py            # Smart agent delegation
│   │   │   ├── state_manager.py           # Workflow state persistence
│   │   │   └── human_in_loop.py           # Human approval workflow
│   │   │
│   │   ├── observability/
│   │   │   ├── __init__.py
│   │   │   ├── decision_logger.py         # Decision chain tracking
│   │   │   ├── cost_tracker.py            # Token cost breakdown
│   │   │   ├── failure_analyzer.py        # Root cause analysis
│   │   │   ├── metrics_collector.py       # Prometheus metrics
│   │   │   └── reporter.py                # PDF/CSV report generation
│   │   │
│   │   └── deployment/
│   │       ├── __init__.py
│   │       ├── aws_deployer.py            # AWS ECS/EKS deployment
│   │       ├── gcp_deployer.py            # GCP Cloud Run/GKE deployment
│   │       ├── azure_deployer.py          # Azure AKS deployment
│   │       ├── load_balancer.py           # Auto LB configuration
│   │       ├── health_checker.py          # Health check + self-healing
│   │       └── rollback_engine.py         # Version rollback
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── adapters.py                    # Adapter Pydantic models
│   │   ├── workflows.py                   # Workflow Pydantic models
│   │   ├── guardrails.py                  # Guardrails config models
│   │   ├── deployments.py                 # Deployment models
│   │   └── observability.py               # Metrics/event models
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── connection.py                  # Database connection manager
│   │   ├── migrations/
│   │   │   ├── 001_initial_schema.sql
│   │   │   └── 002_add_guardrails.sql
│   │   └── repositories/
│   │       ├── adapter_repo.py
│   │       ├── workflow_repo.py
│   │       └── deployment_repo.py
│   │
│   └── core/
│       ├── __init__.py
│       ├── config.py                      # Configuration loader
│       ├── security.py                    # Encryption, RBAC
│       └── exceptions.py                  # Custom exceptions
│
├── web/
│   ├── package.json
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── index.js
│   │   ├── App.js
│   │   ├── components/
│   │   │   ├── WorkflowBuilder/
│   │   │   │   ├── index.js
│   │   │   │   ├── Canvas.js            # Drag-and-drop canvas
│   │   │   │   ├── NodePalette.js       # Available node types
│   │   │   │   ├── NodeTypes/
│   │   │   │   │   ├── AgentNode.js
│   │   │   │   │   ├── DecisionNode.js
│   │   │   │   │   ├── HumanNode.js
│   │   │   │   │   └── ApiNode.js
│   │   │   │   └── PropertiesPanel.js
│   │   │   ├── Dashboard/
│   │   │   │   ├── index.js
│   │   │   │   ├── LiveMetrics.js
│   │   │   │   ├── DecisionChain.js
│   │   │   │   ├── CostBreakdown.js
│   │   │   │   └── FailureAnalysis.js
│   │   │   ├── AdapterGenerator/
│   │   │   │   ├── index.js
│   │   │   │   ├── SystemScanner.js
│   │   │   │   ├── AuthConfig.js
│   │   │   │   └── CodePreview.js
│   │   │   └── Guardrails/
│   │   │       ├── index.js
│   │   │       ├── RulesEditor.js
│   │   │       └── EventLog.js
│   │   ├── services/
│   │   │   ├── api.js                   # API client
│   │   │   └── websocket.js             # WebSocket connection
│   │   └── styles/
│   │       └── index.css
│   └── build/                             # Production build output
│
├── tests/
│   ├── unit/
│   │   ├── test_adapter_generator.py
│   │   ├── test_guardrails.py
│   │   ├── test_orchestration.py
│   │   └── test_observability.py
│   ├── integration/
│   │   ├── test_api_endpoints.py
│   │   ├── test_salesforce_integration.py
│   │   ├── test_sap_integration.py
│   │   └── test_postgres_integration.py
│   ├── e2e/
│   │   ├── test_full_workflow.py
│   │   └── test_deployment_flow.py
│   └── fixtures/
│       ├── sample_openapi.yaml
│       ├── sample_workflow.json
│       └── test_agents/
│
├── infrastructure/
│   ├── terraform/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   └── modules/
│   │       ├── ecs/
│   │       ├── eks/
│   │       └── networking/
│   ├── kubernetes/
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   ├── configmap.yaml
│   │   ├── secret.yaml
│   │   └── hpa.yaml                       # Horizontal Pod Autoscaler
│   └── temporal/
│       ├── docker-compose.yml
│       └── config/
│
├── docs/
│   ├── API.md
│   ├── DEPLOYMENT.md
│   ├── INTEGRATION_GUIDE.md
│   └── ARCHITECTURE.md
│
└── scripts/
    ├── setup.sh                           # Initial setup
    ├── migrate.sh                         # Database migrations
    ├── deploy.sh                          # Deployment script
    └── test.sh                            # Test runner
```

---

## MVP Features (5) with Acceptance Criteria

### Feature 1: Automated Legacy Integration Adapter Generator

**Description:** Scans existing systems via REST APIs, GraphQL, or database connections and auto-generates production-ready adapter code.

**Acceptance Criteria:**
1. Scanner accepts REST API OpenAPI specs, GraphQL introspection queries, or database connection strings as input
2. Generates Python or Node.js adapter code within 5 minutes of scanning completion
3. Automatically detects and configures authentication (OAuth 2.0, API keys, SSO/SAML)
4. Generated code includes idempotency keys, exponential backoff retry logic, and circuit breaker patterns
5. Successfully tested against: Salesforce REST API, SAP OData API, PostgreSQL database (query + write operations)
6. Generated adapters pass flake8/pylint (Python) or ESLint (Node.js) with zero errors
7. Code includes type hints/TypeScript definitions and comprehensive docstrings

**Test Criteria:**
| Test ID | Test Description | Input | Expected Output | Pass/Fail |
|---------|------------------|-------|-----------------|-----------|
| ADT-001 | Salesforce REST adapter generation | OpenAPI spec URL | Python adapter with auth | |
| ADT-002 | PostgreSQL adapter generation | Connection string | Node.js adapter with pooling | |
| ADT-003 | OAuth 2.0 auto-config | Auth endpoint | Token refresh logic | |
| ADT-004 | Retry logic verification | Simulated 5xx error | 3 retries with backoff | |
| ADT-005 | Idempotency test | Duplicate POST request | Single write, 200 OK | |
| ADT-006 | SAP OData integration | Metadata document | Working CRUD operations | |
| ADT-007 | Code quality check | Generated files | Zero linting errors | |

---

### Feature 2: Quality Guardrails Engine

**Description:** Real-time quality monitoring system that detects hallucinations, infinite loops, and output degradation with auto-correction capabilities.

**Acceptance Criteria:**
1. Hallucination detection uses combined confidence scoring + semantic consistency checks (flags <0.7 confidence)
2. Infinite loop detection triggers after 5 consecutive actions with >90% similarity score
3. Output quality tracking establishes baseline from first 100 successful outputs; triggers alert on >15% variance
4. Auto-correction attempts 3 recovery strategies before escalating to human (rephrase, context injection, model swap)
5. All guardrail events logged with timestamp, agent ID, input hash, output sample, decision, and confidence scores
6. Dashboard shows real-time guardrail events with one-click approve/reject actions for human-in-the-loop
7. Guardrails add <100ms latency to agent response time

**Test Criteria:**
| Test ID | Test Description | Input | Expected Output | Pass/Fail |
|---------|------------------|-------|-----------------|-----------|
| GUA-001 | Hallucination detection | Low confidence output (<0.7) | Warning flag raised | |
| GUA-002 | Loop detection trigger | 5 identical agent actions | Loop interruption + alert | |
| GUA-003 | Quality degradation alert | 15% variance from baseline | Dashboard notification | |
| GUA-004 | Auto-correction success | Flagged hallucination | Corrected output, no human | |
| GUA-005 | Auto-correction failure | Uncorrectable output | Human escalation | |
| GUA-006 | Latency benchmark | 1000 test requests | <100ms avg overhead | |
| GUA-007 | Event log completeness | Guardrail trigger | All fields populated | |

---

### Feature 3: Visual Orchestration Workflow Builder

**Description:** No-code drag-and-drop interface for defining multi-agent workflows with pre-built templates and test mode.

**Acceptance Criteria:**
1. Canvas supports drag-and-drop of 6 node types: Agent, API Call, Decision, Human Approval, Delay, End
2. Pre-built templates available: Support Bot Flow, Data Enrichment Flow, Multi-Agent Review Flow
3. Auto-delegation logic routes tasks to agents based on skill tags (skill matching algorithm with confidence threshold)
4. Workflow exports to JSON schema that can be executed by Temporal.io
5. Test mode allows step-through execution with sample inputs showing data flow at each node
6. Undo/redo stack persists 50 actions
7. Real-time validation shows connection errors (type mismatches, missing required fields) before deployment

**Test Criteria:**
| Test ID | Test Description | Input | Expected Output | Pass/Fail |
|---------|------------------|-------|-----------------|-----------|
| ORC-001 | Create workflow from template | Support Bot template | Working 4-node workflow | |
| ORC-002 | Drag-and-drop functionality | Agent node to canvas | Node placed, properties editable | |
| ORC-003 | Auto-delegation routing | Task with "nlp" skill tag | Routed to NLP agent | |
| ORC-004 | JSON export | Valid workflow | Executable JSON schema | |
| ORC-005 | Test mode execution | Sample customer query | Step-by-step trace visible | |
| ORC-006 | Validation error display | Missing API endpoint | Red highlight + error message | |
| ORC-007 | Undo/redo functionality | 10 canvas actions | Correct state restoration | |

---

### Feature 4: Real-Time Observability Dashboard

**Description:** Comprehensive monitoring dashboard showing live decision chains, cost tracking, failure analysis, and exportable reports.

**Acceptance Criteria:**
1. Decision chain visualization shows every agent action with timestamp, input, output, and duration (<2s load time)
2. Token cost tracking broken down by model (GPT-4, Claude, etc.), function type, and user/session
3. Failure mode analysis automatically categorizes failures: API timeout, rate limit, hallucination, config error, unknown
4. Human-in-the-loop touchpoints clearly marked with approve/deny buttons that trigger webhook callbacks
5. Export to PDF includes summary metrics, cost breakdown, and top 5 failure reasons
6. Export to CSV includes raw event log (configurable date range, filters)
7. Dashboard updates in real-time via WebSocket with <500ms latency from event to display

**Test Criteria:**
| Test ID | Test Description | Input | Expected Output | Pass/Fail |
|---------|------------------|-------|-----------------|-----------|
| OBS-001 | Decision chain load | 1000 agent actions | Visual tree <2s load | |
| OBS-002 | Cost breakdown accuracy | Known token usage | Match within 5% | |
| OBS-003 | Failure categorization | Simulated API timeout | Correctly labeled | |
| OBS-004 | Human approval action | Click "Approve" | Webhook fires, workflow resumes | |
| OBS-005 | PDF export | Last 7 days data | Valid PDF file generated | |
| OBS-006 | CSV export | Filtered events | Valid CSV with headers | |
| OBS-007 | Real-time update | New agent action | Display updates <500ms | |

---

### Feature 5: One-Click Production Deployment

**Description:** Automated deployment pipeline that provisions cloud infrastructure, configures scaling, and provides instant rollback capability.

**Acceptance Criteria:**
1. Single "Deploy" button triggers full provisioning: container build, registry push, infrastructure creation, service start
2. Supports AWS ECS/EKS, GCP Cloud Run/GKE, Azure AKS (provider selected via dropdown)
3. Auto-configures application load balancer with SSL termination (Let's Encrypt)
4. Auto-scaling configured: scale up at 70% CPU, scale down at 30% CPU, min 2 replicas, max 20 replicas
5. Each deployed workflow receives unique API endpoint: `https://{workflow-id}.run.agentbridge.io/v1/execute`
6. Health checks run every 10s; failed checks trigger automatic container restart within 30s
7. Rollback to previous version completes in <60 seconds with zero-downtime deployment strategy

**Test Criteria:**
| Test ID | Test Description | Input | Expected Output | Pass/Fail |
|---------|------------------|-------|-----------------|-----------|
| DEP-001 | AWS deployment | Deploy button click | Service live on AWS | |
| DEP-002 | GCP deployment | Provider = GCP | Service live on GCP | |
| DEP-003 | Load balancer config | Deploy to AWS | HTTPS endpoint with valid cert | |
| DEP-004 | Auto-scaling trigger | 80% CPU for 5 min | New replica created | |
| DEP-005 | Unique endpoint generation | Deploy workflow "abc123" | URL contains "abc123" | |
| DEP-006 | Health check restart | Kill container process | Auto-restart <30s | |
| DEP-007 | Rollback speed | Initiate rollback | Previous version live <60s | |

---

## Build Sequence

### Phase 1: Foundation (Week 1)
**Goal:** Working skeleton with database, API layer, and one integration working end-to-end

| Step | Task | Deliverable | Est. Hours | Dependencies |
|------|------|-------------|------------|--------------|
| 1.1 | Set up project structure and Docker environment | docker-compose.yml running | 4 | None |
| 1.2 | Initialize PostgreSQL schema and migrations | Migration scripts + connection layer | 4 | 1.1 |
| 1.3 | Implement FastAPI skeleton with auth middleware | /health endpoint returns 200 | 4 | 1.1 |
| 1.4 | Build REST API scanner for OpenAPI specs | Scanner module + tests | 8 | 1.3 |
| 1.5 | Create Python adapter template and generator | Generated Salesforce adapter | 8 | 1.4 |
| 1.6 | Test end-to-end: scan → generate → execute | Working Salesforce integration | 8 | 1.5 |
| **Week 1 Total** | | | **36** | |

### Phase 2: Quality Guardrails (Week 2)
**Goal:** Full guardrails engine with hallucination detection and loop prevention

| Step | Task | Deliverable | Est. Hours | Dependencies |
|------|------|-------------|------------|--------------|
| 2.1 | Set up Pinecone vector store connection | Vector store client working | 4 | 1.2 |
| 2.2 | Implement confidence scoring model | Confidence scorer with 0-1 range | 6 | 2.1 |
| 2.3 | Build hallucination detection engine | Detection with <0.7 threshold | 8 | 2.2 |
| 2.4 | Implement infinite loop detector | Loop detection after 5 iterations | 6 | 2.3 |
| 2.5 | Create quality baseline tracker | Baseline establishment logic | 4 | 2.3 |
| 2.6 | Build auto-correction strategies | 3 recovery strategies | 8 | 2.4, 2.5 |
| 2.7 | Integrate guardrails API endpoints | /guardrails/events endpoint | 4 | 2.6 |
| **Week 2 Total** | | | **40** | |

### Phase 3: Orchestration & Builder (Week 3)
**Goal:** Visual workflow builder with Temporal.io integration

| Step | Task | Deliverable | Est. Hours | Dependencies |
|------|------|-------------|------------|--------------|
| 3.1 | Set up Temporal.io server and client | Temporal running locally | 4 | 1.1 |
| 3.2 | Implement workflow execution engine | Workflow runner with state | 8 | 3.1 |
| 3.3 | Build agent router with skill matching | Smart delegation logic | 6 | 3.2 |
| 3.4 | Create React app skeleton with D3.js | Basic canvas rendering | 4 | None |
| 3.5 | Build drag-and-drop node palette | 6 node types draggable | 8 | 3.4 |
| 3.6 | Implement workflow serialization | JSON export/import | 6 | 3.5 |
| 3.7 | Add test mode with step-through | Visual execution trace | 6 | 3.6 |
| 3.8 | Create 3 pre-built templates | Template library | 4 | 3.6 |
| **Week 3 Total** | | | **46** | |

### Phase 4: Observability & Deployment (Week 4)
**Goal:** Complete dashboard and one-click deployment

| Step | Task | Deliverable | Est. Hours | Dependencies |
|------|------|-------------|------------|--------------|
| 4.1 | Implement decision chain logger | Decision tree storage | 6 | 2.3 |
| 4.2 | Build cost tracking with token breakdown | Per-model cost metrics | 6 | 4.1 |
| 4.3 | Create failure analyzer with categorization | Root cause classifier | 6 | 4.2 |
| 4.4 | Build React dashboard components | Live metrics display | 8 | 4.3 |
| 4.5 | Implement PDF/CSV report generation | Export functionality | 6 | 4.4 |
| 4.6 | Create AWS deployment automation | Terraform/CloudFormation scripts | 8 | 1.1 |
| 4.7 | Implement health checks and self-healing | Health endpoint + restart logic | 6 | 4.6 |
| 4.8 | Build rollback engine with version management | <60s rollback working | 6 | 4.7 |
| 4.9 | End-to-end testing and documentation | All tests passing | 8 | All |
| **Week 4 Total** | | | **60** | |

### Total Build Time
- **Estimated Hours:** 182 hours (~4.5 weeks at 40 hrs/week)
- **Buffer:** 10% = 18 hours
- **Total:** ~200 hours (5 weeks with 1 week buffer)

---

## Integration Points

### External Systems to Support (MVP)
1. **Salesforce REST API** - CRM data read/write
2. **SAP ERP OData API** - Enterprise resource data
3. **PostgreSQL** - Database integration
4. **Slack** - Notifications and human-in-the-loop
5. **Custom REST APIs** - Generic OpenAPI support

### API Specifications
- **REST:** OpenAPI 3.0+ support
- **GraphQL:** Introspection-based schema discovery
- **Database:** PostgreSQL, MySQL, MongoDB (future)
- **Authentication:** OAuth 2.0, API Key, Basic Auth, SAML 2.0

---

## Security & Compliance

### Required for MVP
- Encryption at rest: AES-256
- Encryption in transit: TLS 1.3
- RBAC: Admin, Editor, Viewer roles
- Audit logging: All configuration changes

### Future (Post-MVP)
- SOC 2 Type II certification
- HIPAA compliance (healthcare vertical)
- GDPR data handling (EU customers)

---

## Deployment Architecture

### AWS (Primary)
```
┌─────────────────────────────────────────────────────────────┐
│                        VPC                                  │
│  ┌───────────────────────────────────────────────────────┐  │
│  │                   Public Subnet                        │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │  │
│  │  │ ALB         │  │ NAT Gateway │  │ Bastion     │   │  │
│  │  │ (SSL)       │  │             │  │ (SSH)       │   │  │
│  │  └──────┬──────┘  └─────────────┘  └─────────────┘   │  │
│  └─────────┼────────────────────────────────────────────┘  │
│            │                                                │
│  ┌─────────┼────────────────────────────────────────────┐  │
│  │         │         Private Subnet                      │  │
│  │  ┌──────┴──────┐  ┌─────────────┐  ┌─────────────┐   │  │
│  │  │ ECS/EKS     │  │ RDS         │  │ ElastiCache │   │  │
│  │  │ (App)       │  │ (Postgres)  │  │ (Redis)     │   │  │
│  │  │ Auto-scale  │  │ Multi-AZ    │  │ Session     │   │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘   │  │
│  └────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Resource Estimates (Starter Tier)
- **Compute:** 2 vCPU, 4GB RAM (2x t3.medium)
- **Database:** db.t3.small (2 vCPU, 2GB RAM)
- **Cache:** cache.t3.micro (0.5GB)
- **Storage:** 20GB EBS + 50GB RDS
- **Estimated Cost:** $200-300/month

---

## Success Metrics

### Technical KPIs
| Metric | Target | Measurement |
|--------|--------|-------------|
| Adapter generation time | <5 min | Time from scan to code output |
| Guardrails latency | <100ms | Overhead per agent call |
| Dashboard load time | <2s | Full decision chain render |
| Deployment time | <10 min | Click to live endpoint |
| Rollback time | <60s | Decision to previous version |
| Uptime | 99.9% | Production environment |

### Business KPIs
| Metric | Target | Timeline |
|--------|--------|----------|
| Beta customers | 2 | Week 4 |
| Paying customers | 5 | Month 3 |
| MRR | $40K | Month 6 |
| Churn rate | <5%/month | Ongoing |
| NPS score | >50 | Month 6 |

---

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Temporal.io complexity | Medium | High | Start with simple workflows, expand gradually |
| Multi-cloud deployment complexity | Medium | High | Focus AWS first, GCP/Azure in v1.1 |
| Hallucination detection accuracy | High | Medium | Start with rule-based, add ML in v1.1 |
| Sales cycle length | Medium | High | Leverage Mazin's CMO network for warm intros |
| SOC 2 timeline | Medium | High | Start audit process in parallel with build |

---

## Next Steps for CODER

1. **Start at Step 1.1:** Set up project structure and Docker environment
2. **Read:** SPEC.md for full context on target personas and revenue model
3. **Key Decision:** AWS as primary cloud provider (GCP/Azure in v1.1)
4. **Checkpoint:** End of Week 1 — demonstrate working Salesforce integration

---

**Blueprint Created:** 2026-04-02  
**Author:** ARCH (Neo)  
**Reviewers:** CODER, TESTER  
**Status:** READY FOR IMPLEMENTATION
