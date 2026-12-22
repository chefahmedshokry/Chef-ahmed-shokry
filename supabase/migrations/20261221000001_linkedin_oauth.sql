-- LinkedIn OAuth storage. Independent of the HACCP migrations: it can be run on its own.
-- Only the server (service_role, used by the Vercel functions) may touch these tables.
-- Row Level Security is on with no policies, and browser roles have no privileges.
begin;

create table if not exists public.linkedin_oauth_states (
  state_hash text primary key,
  user_id uuid not null references auth.users (id) on delete cascade,
  expires_at timestamptz not null,
  -- LinkedIn authorization code, encrypted, held only until MFA is checked again.
  code_enc text
);

create table if not exists public.linkedin_tokens (
  user_id uuid primary key references auth.users (id) on delete cascade,
  access_token_enc text not null,
  refresh_token_enc text,
  scope text not null,
  expires_at timestamptz not null,
  refresh_expires_at timestamptz,
  updated_at timestamptz not null default now()
);

alter table public.linkedin_oauth_states enable row level security;
alter table public.linkedin_tokens enable row level security;

revoke all on table public.linkedin_oauth_states, public.linkedin_tokens from public, anon, authenticated;
grant select, insert, update, delete on table public.linkedin_oauth_states, public.linkedin_tokens to service_role;

commit;
