-- Add role column with default
ALTER TABLE users
ADD COLUMN role VARCHAR(20) NOT NULL DEFAULT 'PATIENT';

-- Restrict allowed roles
ALTER TABLE users
ADD CONSTRAINT users_role_check
CHECK (role IN ('ADMIN', 'DOCTOR', 'STAFF', 'PATIENT'));
