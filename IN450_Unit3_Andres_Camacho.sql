-- IN450 Unit 3 - Role-Based Access Control
-- Andres Camacho
-- October 31, 2025

-- Drop roles if they exist (for testing/rerunning)
DROP ROLE IF EXISTS in450a;
DROP ROLE IF EXISTS in450b;
DROP ROLE IF EXISTS in450c;

-- Create three roles with login capability and passwords
CREATE ROLE in450a WITH LOGIN PASSWORD 'password_a';
CREATE ROLE in450b WITH LOGIN PASSWORD 'password_b';
CREATE ROLE in450c WITH LOGIN PASSWORD 'password_c';

-- Grant permissions to in450a (can view ALL three tables)
GRANT SELECT ON TABLE in450a TO in450a;
GRANT SELECT ON TABLE in450b TO in450a;
GRANT SELECT ON TABLE in450c TO in450a;

-- Grant permissions to in450b (can view ONLY in450b table)
GRANT SELECT ON TABLE in450b TO in450b;

-- Grant permissions to in450c (can view ONLY in450c table)
GRANT SELECT ON TABLE in450c TO in450c;

-- Verify role creation
SELECT rolname, rolcanlogin FROM pg_roles 
WHERE rolname IN ('in450a', 'in450b', 'in450c');