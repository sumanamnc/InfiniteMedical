-- Add role column with default value
ALTER TABLE users
ADD COLUMN role VARCHAR(20) NOT NULL DEFAULT 'PATIENT';

-- Restrict role values
ALTER TABLE users
ADD CONSTRAINT users_role_check
CHECK (role IN ('ADMIN', 'DOCTOR', 'STAFF', 'PATIENT'));
