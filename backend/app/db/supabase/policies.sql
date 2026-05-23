-- Supabase RLS Policies for Q SYNC
-- Row Level Security policies for data access control

-- Enable RLS on all tables
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE incidents ENABLE ROW LEVEL SECURITY;
ALTER TABLE responders ENABLE ROW LEVEL SECURITY;
ALTER TABLE voice_reports ENABLE ROW LEVEL SECURITY;
ALTER TABLE devices ENABLE ROW LEVEL SECURITY;
ALTER TABLE notifications ENABLE ROW LEVEL SECURITY;
ALTER TABLE secure_logs ENABLE ROW LEVEL SECURITY;

-- ============================================================
-- USERS POLICIES
-- ============================================================

-- Users can view their own profile
CREATE POLICY "Users can view own profile" ON users
    FOR SELECT USING (auth.uid() = id);

-- Users can update their own profile
CREATE POLICY "Users can update own profile" ON users
    FOR UPDATE USING (auth.uid() = id);

-- ============================================================
-- INCIDENTS POLICIES
-- ============================================================

-- Anyone can create incidents
CREATE POLICY "Anyone can create incidents" ON incidents
    FOR INSERT WITH CHECK (auth.role() = 'authenticated');

-- Users can view incidents they created
CREATE POLICY "Users can view own incidents" ON incidents
    FOR SELECT USING (created_by = auth.uid());

-- ============================================================
-- RESPONDERS POLICIES
-- ============================================================

-- Responders can view their own status
CREATE POLICY "Responders view own status" ON responders
    FOR SELECT USING (id = auth.uid());

-- Responders can update their own status
CREATE POLICY "Responders update own status" ON responders
    FOR UPDATE USING (id = auth.uid());

-- ============================================================
-- VOICE REPORTS POLICIES
-- ============================================================

-- Users can view voice reports for their incidents
CREATE POLICY "View voice reports" ON voice_reports
    FOR SELECT USING (
        EXISTS (
            SELECT 1 FROM incidents 
            WHERE incidents.id = voice_reports.incident_id 
            AND incidents.created_by = auth.uid()
        )
    );

-- ============================================================
-- NOTIFICATIONS POLICIES
-- ============================================================

-- Users can view their own notifications
CREATE POLICY "Users view own notifications" ON notifications
    FOR SELECT USING (user_id = auth.uid());

-- Users can update their own notifications
CREATE POLICY "Users update own notifications" ON notifications
    FOR UPDATE USING (user_id = auth.uid());

-- System can insert notifications
CREATE POLICY "System insert notifications" ON notifications
    FOR INSERT WITH CHECK (true);

-- ============================================================
-- SECURE LOGS POLICIES
-- ============================================================

-- System can insert secure logs
CREATE POLICY "System insert secure logs" ON secure_logs
    FOR INSERT WITH CHECK (true);
