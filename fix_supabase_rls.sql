-- Fix RLS for Hospital App
-- Run these commands in Supabase SQL Editor

-- 1. Disable RLS for users table (temporary solution)
ALTER TABLE users DISABLE ROW LEVEL SECURITY;

-- 2. Disable RLS for other tables too
ALTER TABLE doctors DISABLE ROW LEVEL SECURITY;
ALTER TABLE patients DISABLE ROW LEVEL SECURITY;
ALTER TABLE appointments DISABLE ROW LEVEL SECURITY;
ALTER TABLE slots DISABLE ROW LEVEL SECURITY;
ALTER TABLE audit_log DISABLE ROW LEVEL SECURITY;

-- Alternative: Create proper RLS policies (recommended for production)
-- Uncomment and run these instead of the DISABLE commands above

-- -- Allow anyone to insert users (for setup)
-- CREATE POLICY "Allow user registration" ON users
-- FOR INSERT WITH CHECK (true);

-- -- Allow authenticated users to read users
-- CREATE POLICY "Users can read own data" ON users
-- FOR SELECT USING (auth.uid() = id);

-- -- Allow admin role full access
-- CREATE POLICY "Admins have full access" ON users
-- FOR ALL USING (
--   EXISTS (
--     SELECT 1 FROM users
--     WHERE id = auth.uid() AND role = 'admin'
--   )
-- );