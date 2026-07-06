-- database/init.sql

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255),
    role VARCHAR(50) DEFAULT 'user',
    is_admin BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS events (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    event_type VARCHAR(255) NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    source_ip VARCHAR(45),
    location VARCHAR(255),
    device_name VARCHAR(255),
    resource_accessed VARCHAR(255),
    success BOOLEAN,
    session_id UUID,
    additional_data JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS detection_rules (
    id SERIAL PRIMARY KEY,
    rule_name VARCHAR(255) UNIQUE NOT NULL,
    rule_type VARCHAR(100) NOT NULL,
    description TEXT,
    threshold INTEGER,
    time_window_seconds INTEGER,
    severity VARCHAR(50) NOT NULL,
    enabled BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS alerts (
    id UUID PRIMARY KEY,
    rule_id INTEGER REFERENCES detection_rules(id),
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    triggering_event_id INTEGER REFERENCES events(id),
    alert_type VARCHAR(255) NOT NULL,
    severity VARCHAR(50) NOT NULL,
    title VARCHAR(500),
    description TEXT,
    status VARCHAR(50) DEFAULT 'Detected',
    detection_timestamp TIMESTAMP NOT NULL,
    detection_time_ms FLOAT,
    response_time_ms FLOAT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS investigations (
    id UUID PRIMARY KEY,
    alert_id UUID UNIQUE REFERENCES alerts(id) ON DELETE CASCADE,
    investigator VARCHAR(255),
    status VARCHAR(50) DEFAULT 'In Progress',
    timeline JSONB,
    correlated_events INTEGER[],
    findings TEXT,
    risk_score FLOAT,
    severity_updated VARCHAR(50),
    conclusion TEXT,
    started_at TIMESTAMP NOT NULL,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS responses (
    id UUID PRIMARY KEY,
    alert_id UUID REFERENCES alerts(id) ON DELETE CASCADE,
    investigation_id UUID REFERENCES investigations(id),
    action_type VARCHAR(100) NOT NULL,
    action_description TEXT,
    action_status VARCHAR(50) DEFAULT 'Pending',
    executed_by VARCHAR(255),
    result JSONB,
    executed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS audit_log (
    id SERIAL PRIMARY KEY,
    event_type VARCHAR(255) NOT NULL,
    alert_id UUID REFERENCES alerts(id),
    action_taken VARCHAR(500),
    actor VARCHAR(255) DEFAULT 'system',
    status VARCHAR(50),
    details JSONB,
    timestamp TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_events_user_id ON events(user_id);
CREATE INDEX IF NOT EXISTS idx_events_timestamp ON events(timestamp);
CREATE INDEX IF NOT EXISTS idx_events_event_type ON events(event_type);
CREATE INDEX IF NOT EXISTS idx_alerts_user_id ON alerts(user_id);
CREATE INDEX IF NOT EXISTS idx_alerts_severity ON alerts(severity);
CREATE INDEX IF NOT EXISTS idx_alerts_status ON alerts(status);
CREATE INDEX IF NOT EXISTS idx_alerts_created_at ON alerts(created_at);
CREATE INDEX IF NOT EXISTS idx_audit_log_timestamp ON audit_log(timestamp);
CREATE INDEX IF NOT EXISTS idx_audit_log_alert_id ON audit_log(alert_id);
