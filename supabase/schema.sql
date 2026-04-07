-- Patient sessions for AI Hospital Receptionist (run in Supabase SQL editor)

CREATE TABLE IF NOT EXISTS patient_sessions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id TEXT UNIQUE NOT NULL,
  patient_name TEXT,
  patient_age INTEGER,
  patient_query TEXT,
  ward TEXT,
  is_complete BOOLEAN DEFAULT FALSE,
  messages JSONB DEFAULT '[]'::jsonb,
  current_step TEXT DEFAULT 'collect_name',
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_patient_sessions_session_id ON patient_sessions(session_id);

-- Auto-update updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS update_patient_sessions_updated_at ON patient_sessions;

CREATE TRIGGER update_patient_sessions_updated_at
  BEFORE UPDATE ON patient_sessions
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();
