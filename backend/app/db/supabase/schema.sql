-- Q SYNC Supabase PostgreSQL Schema
-- Complete database design for emergency response platform

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- ============================================================
-- USERS & AUTHENTICATION
-- ============================================================

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    role VARCHAR(50) NOT NULL CHECK (role IN ('admin', 'dispatcher', 'responder', 'hospital_staff', 'iot_device')),
    is_active BOOLEAN DEFAULT true,
    last_login TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);

-- ============================================================
-- INCIDENTS
-- ============================================================

CREATE TABLE IF NOT EXISTS incidents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    emergency_type VARCHAR(50) NOT NULL,
    status VARCHAR(50) DEFAULT 'reported',
    severity_score FLOAT CHECK (severity_score BETWEEN 0 AND 1),
    panic_score FLOAT CHECK (panic_score BETWEEN 0 AND 1),
    ai_confidence_score FLOAT CHECK (ai_confidence_score BETWEEN 0 AND 1),
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    location_address VARCHAR(500),
    voice_transcript TEXT,
    audio_file_url VARCHAR(500),
    caller_name VARCHAR(255),
    caller_phone VARCHAR(20),
    created_by UUID REFERENCES users(id),
    assigned_responder_id UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_incidents_status ON incidents(status);
CREATE INDEX IF NOT EXISTS idx_incidents_created_at ON incidents(created_at);

-- ============================================================
-- RESPONDERS & ASSIGNMENTS
-- ============================================================

CREATE TABLE IF NOT EXISTS responders (
    id UUID PRIMARY KEY REFERENCES users(id),
    emergency_service VARCHAR(50) NOT NULL,
    status VARCHAR(50) DEFAULT 'available',
    is_available BOOLEAN DEFAULT true,
    latitude FLOAT,
    longitude FLOAT,
    current_incident_id UUID REFERENCES incidents(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS incident_assignments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id UUID NOT NULL REFERENCES incidents(id),
    responder_id UUID NOT NULL REFERENCES users(id),
    assigned_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    arrived_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE
);

-- ============================================================
-- VOICE & AUDIO REPORTS
-- ============================================================

CREATE TABLE IF NOT EXISTS voice_reports (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id UUID REFERENCES incidents(id),
    audio_file_url VARCHAR(500),
    transcript TEXT,
    transcript_confidence FLOAT,
    language VARCHAR(10) DEFAULT 'en',
    emergency_type_detected VARCHAR(50),
    severity_score FLOAT,
    panic_level INTEGER,
    keywords_detected TEXT[],
    summary TEXT,
    processing_time_ms FLOAT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- ESP32 IOT DEVICES
-- ============================================================

CREATE TABLE IF NOT EXISTS devices (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    device_id VARCHAR(100) UNIQUE NOT NULL,
    device_name VARCHAR(255),
    device_type VARCHAR(50),
    firmware_version VARCHAR(50),
    owner_id UUID REFERENCES users(id),
    latitude FLOAT,
    longitude FLOAT,
    is_active BOOLEAN DEFAULT true,
    battery_level FLOAT,
    last_heartbeat TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- OPTIMIZATION RESULTS
-- ============================================================

CREATE TABLE IF NOT EXISTS optimization_results (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id UUID REFERENCES incidents(id),
    optimization_type VARCHAR(50),
    result_data JSONB,
    optimization_score FLOAT,
    quantum_score FLOAT,
    improvement_percentage FLOAT,
    execution_time_ms FLOAT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- ANALYTICS & METRICS
-- ============================================================

CREATE TABLE IF NOT EXISTS analytics (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    metric_name VARCHAR(100) NOT NULL,
    metric_value FLOAT NOT NULL,
    incident_id UUID REFERENCES incidents(id),
    dimensions JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- NOTIFICATIONS
-- ============================================================

CREATE TABLE IF NOT EXISTS notifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id),
    notification_type VARCHAR(50) NOT NULL,
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT false,
    incident_id UUID REFERENCES incidents(id),
    data JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    read_at TIMESTAMP WITH TIME ZONE
);

-- ============================================================
-- SECURE LOGGING & AUDIT TRAILS
-- ============================================================

CREATE TABLE IF NOT EXISTS secure_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    action VARCHAR(100) NOT NULL,
    user_id UUID REFERENCES users(id),
    incident_id UUID REFERENCES incidents(id),
    description TEXT NOT NULL,
    ip_address INET,
    status VARCHAR(50),
    error_message TEXT,
    metadata JSONB,
    signature VARCHAR(1000),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_secure_logs_user ON secure_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_secure_logs_created_at ON secure_logs(created_at);
