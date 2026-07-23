-- TelemetryGuard Supabase Schema Definition
-- Run this script in the Supabase SQL Editor to set up tables

-- 1. Telemetry Events Stream Table
CREATE TABLE IF NOT EXISTS telemetry_events (
    event_id TEXT PRIMARY KEY,
    event_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    timestamp TIMESTAMPTZ DEFAULT NOW(),
    device_id TEXT,
    ip_address TEXT,
    geo_location JSONB,
    session_id TEXT,
    payload JSONB DEFAULT '{}'::jsonb
);

-- 2. Composite Threat Alerts Table
CREATE TABLE IF NOT EXISTS composite_alerts (
    alert_id TEXT PRIMARY KEY,
    entity_id TEXT NOT NULL,
    timestamp TIMESTAMPTZ DEFAULT NOW(),
    composite_score NUMERIC(5, 2) NOT NULL,
    correlation_bonus NUMERIC(5, 2) DEFAULT 0.0,
    risk_tier TEXT NOT NULL,
    recommended_action TEXT NOT NULL,
    detectors_fired JSONB DEFAULT '[]'::jsonb,
    ai_explanation TEXT,
    status TEXT DEFAULT 'open'
);

-- 3. Per-Entity Baseline Profiles (Feature Store)
CREATE TABLE IF NOT EXISTS entity_baselines (
    entity_id TEXT PRIMARY KEY,
    entity_type TEXT NOT NULL, -- user, account, analyst, api_key
    profile_data JSONB DEFAULT '{}'::jsonb,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Enable Supabase Realtime on Composite Alerts for live SOC dashboard streaming
ALTER PUBLICATION supabase_realtime ADD TABLE composite_alerts;
