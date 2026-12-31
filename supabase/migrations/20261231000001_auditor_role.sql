-- A new enum value must be committed before anything uses it, so it has its own file.
alter type public.app_role add value if not exists 'auditor';
