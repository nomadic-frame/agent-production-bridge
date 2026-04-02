-- Initial database schema for Agent Production Bridge

-- Adapters
CREATE TABLE IF NOT EXISTS adapters (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL, -- rest, graphql, database
    source_url TEXT,
    generated_code TEXT,
    language VARCHAR(20), -- python, nodejs
    auth_type VARCHAR(50), -- oauth, api_key, basic, saml
    auth_config JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Workflows
CREATE TABLE IF NOT EXISTS workflows (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    definition JSONB NOT NULL, -- Workflow JSON definition
    status VARCHAR(50) DEFAULT 'draft', -- draft, active, paused, archived
    created_by VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Workflow Executions
CREATE TABLE IF NOT EXISTS workflow_executions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workflow_id UUID REFERENCES workflows(id),
    status VARCHAR(50), -- running, completed, failed
    started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    input JSONB,
    output JSONB,
    error_message TEXT
);

-- Guardrails Events
CREATE TABLE IF NOT EXISTS guardrails_events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_type VARCHAR(50) NOT NULL, -- hallucination, loop, quality
    agent_id VARCHAR(255),
    workflow_execution_id UUID REFERENCES workflow_executions(id),
    input_hash VARCHAR(64),
    output_sample TEXT,
    confidence_score FLOAT,
    decision VARCHAR(50), -- blocked, warned, allowed
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Deployments
CREATE TABLE IF NOT EXISTS deployments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workflow_id UUID REFERENCES workflows(id),
    provider VARCHAR(50) NOT NULL, -- aws, gcp, azure
    endpoint_url TEXT,
    status VARCHAR(50), -- deploying, active, failed, rolled_back
    version INTEGER DEFAULT 1,
    config JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Observability Events
CREATE TABLE IF NOT EXISTS observability_events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_type VARCHAR(50) NOT NULL,
    workflow_execution_id UUID REFERENCES workflow_executions(id),
    agent_id VARCHAR(255),
    input TEXT,
    output TEXT,
    duration_ms INTEGER,
    cost FLOAT,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_adapters_type ON adapters(type);
CREATE INDEX idx_workflows_status ON workflows(status);
CREATE INDEX idx_executions_workflow ON workflow_executions(workflow_id);
CREATE INDEX idx_guardrails_agent ON guardrails_events(agent_id);
CREATE INDEX idx_guardrails_timestamp ON guardrails_events(timestamp);
CREATE INDEX idx_observability_timestamp ON observability_events(timestamp);
