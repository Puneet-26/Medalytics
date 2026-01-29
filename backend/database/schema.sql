-- SQL Schema for HealthGuardAI User Authentication
-- Compatible with PostgreSQL (Supabase / Neon / Render)

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    
    -- Optional fields for health profile
    age INTEGER,
    gender VARCHAR(20)
);

-- Index for faster login lookups
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
