-- Add guardrails specific indexes and tables

CREATE TABLE IF NOT EXISTS quality_baselines (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    agent_id VARCHAR(255) NOT NULL UNIQUE,
    baseline_metrics JSONB NOT NULL,
    sample_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS alert_rules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    condition_type VARCHAR(50) NOT NULL, -- budget_threshold, error_rate, latency
    threshold_value FLOAT NOT NULL,
    action VARCHAR(50) NOT NULL, -- webhook, email, slack
    action_config JSONB,
    enabled BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_quality_baselines_agent ON quality_baselines(agent_id);
CREATE INDEX idx_alert_rules_enabled ON alert_rules(enabled);
