-- HACCP platform: core schema (Supabase / PostgreSQL 15+)
-- Design: docs/supabase-architecture.md. Nothing here creates credentials or secrets.
-- Every table has row level security ENABLED in 20261218000002_security.sql.

create type public.app_role as enum ('employee', 'supervisor', 'food_safety_manager', 'admin');
create type public.record_status as enum ('submitted', 'approved', 'rejected', 'voided');
create type public.review_decision as enum ('approved', 'rejected');
create type public.action_status as enum ('open', 'in_progress', 'verified', 'closed');

-- ---------------------------------------------------------------- hierarchy
create table public.properties (
  id uuid primary key default gen_random_uuid(),
  name text not null check (length(name) between 1 and 160),
  country_code text not null check (country_code ~ '^[A-Z]{2}$'),
  timezone text not null default 'Africa/Cairo',
  retention_years integer not null default 5 check (retention_years between 2 and 30),
  active boolean not null default true,
  created_at timestamptz not null default now()
);

create table public.outlets (
  id uuid primary key default gen_random_uuid(),
  property_id uuid not null references public.properties(id),
  name text not null check (length(name) between 1 and 160),
  active boolean not null default true,
  created_at timestamptz not null default now(),
  unique (property_id, name)
);

-- ---------------------------------------------------------------- people
-- One profile per auth user. Created inactive by a trigger; an administrator activates it.
create table public.profiles (
  id uuid primary key references auth.users(id) on delete restrict,
  full_name text not null default '' check (length(full_name) <= 160),
  preferred_lang text not null default 'en' check (preferred_lang in ('en', 'ar')),
  active boolean not null default false,
  created_at timestamptz not null default now()
);

-- Roles are scoped to a property (outlet_id null = whole property).
create table public.memberships (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles(id),
  property_id uuid not null references public.properties(id),
  outlet_id uuid references public.outlets(id),
  role public.app_role not null,
  active boolean not null default true,
  granted_by uuid references public.profiles(id),
  created_at timestamptz not null default now(),
  unique nulls not distinct (user_id, property_id, outlet_id, role)
);
create index memberships_user_idx on public.memberships (user_id) where active;

-- The owner is global and exists only because a row was inserted here by the project owner
-- in the Supabase SQL editor (see supabase/README.md). No client policy can insert into it.
create table public.owners (
  user_id uuid primary key references auth.users(id) on delete restrict,
  created_at timestamptz not null default now()
);

-- ---------------------------------------------------------------- record types
create table public.record_types (
  code text primary key check (code ~ '^[a-z0-9_]+$'),
  label_en text not null,
  label_ar text not null,
  active boolean not null default true
);

-- ---------------------------------------------------------------- records
create sequence public.record_no_seq;

create table public.haccp_records (
  id uuid primary key default gen_random_uuid(),
  record_no text not null unique,
  property_id uuid not null references public.properties(id),
  outlet_id uuid not null references public.outlets(id),
  record_type text not null references public.record_types(code),
  record_date date not null check (record_date <= current_date + 1),
  data jsonb not null,
  is_deviation boolean not null default false,
  status public.record_status not null default 'submitted',
  current_version integer not null default 1,
  amends_id uuid references public.haccp_records(id),
  created_by uuid not null references public.profiles(id),
  created_at timestamptz not null default now(),
  voided_reason text,
  check (jsonb_typeof(data) = 'object'),
  check (pg_column_size(data) < 20000),
  check (status <> 'voided' or length(coalesce(voided_reason, '')) >= 5)
);
create index haccp_records_prop_date_idx on public.haccp_records (property_id, record_date desc);
create index haccp_records_status_idx on public.haccp_records (property_id, status);

-- Every version of every record, hash chained, append only (enforced in 03).
create table public.haccp_record_versions (
  id bigint generated always as identity primary key,
  record_id uuid not null references public.haccp_records(id),
  version integer not null,
  data jsonb not null,
  changed_by uuid not null references public.profiles(id),
  changed_at timestamptz not null default now(),
  reason text not null default 'initial entry',
  prev_hash text not null,
  hash text not null,
  unique (record_id, version)
);

create table public.record_reviews (
  id bigint generated always as identity primary key,
  record_id uuid not null references public.haccp_records(id),
  version integer not null,
  decision public.review_decision not null,
  reviewer uuid not null references public.profiles(id),
  comment text not null default '' check (length(comment) <= 1000),
  reviewed_at timestamptz not null default now(),
  check (decision <> 'rejected' or length(comment) >= 5)
);

-- ---------------------------------------------------------------- corrective actions
create table public.corrective_actions (
  id uuid primary key default gen_random_uuid(),
  record_id uuid not null references public.haccp_records(id),
  property_id uuid not null references public.properties(id),
  description text not null check (length(description) between 5 and 1000),
  root_cause text not null default '' check (length(root_cause) <= 1000),
  owner_user uuid not null references public.profiles(id),
  due_at timestamptz not null,
  status public.action_status not null default 'open',
  effectiveness_check text not null default '' check (length(effectiveness_check) <= 1000),
  verified_by uuid references public.profiles(id),
  closed_by uuid references public.profiles(id),
  closed_at timestamptz,
  created_by uuid not null references public.profiles(id),
  created_at timestamptz not null default now(),
  check (status <> 'closed' or (length(effectiveness_check) >= 5 and closed_by is not null and closed_at is not null and verified_by is not null))
);
create index corrective_actions_prop_idx on public.corrective_actions (property_id, status, due_at);

-- ---------------------------------------------------------------- owner administration
create table public.site_settings (
  key text primary key check (key ~ '^[a-z0-9_.]+$'),
  value jsonb not null,
  updated_by uuid references public.profiles(id),
  updated_at timestamptz not null default now()
);

-- Draft edits of site lessons. Publishing to the static site stays a reviewed GitHub change.
create table public.content_drafts (
  id uuid primary key default gen_random_uuid(),
  section_slug text not null check (section_slug ~ '^[a-z0-9-]+$'),
  lesson_key text not null check (length(lesson_key) between 1 and 120),
  lang text not null check (lang in ('en', 'ar')),
  title text not null default '',
  body text not null default '' check (length(body) <= 200000),
  status text not null default 'draft' check (status in ('draft', 'ready_for_review', 'published_in_repo')),
  edited_by uuid references public.profiles(id),
  updated_at timestamptz not null default now(),
  unique (section_slug, lesson_key, lang)
);

-- ---------------------------------------------------------------- audit trail
create table public.audit_log (
  id bigint generated always as identity primary key,
  at timestamptz not null default now(),
  actor uuid,
  actor_role text,
  action text not null,
  table_name text not null,
  row_id text,
  property_id uuid,
  old_data jsonb,
  new_data jsonb,
  prev_hash text not null,
  hash text not null
);
create index audit_log_prop_idx on public.audit_log (property_id, at desc);
