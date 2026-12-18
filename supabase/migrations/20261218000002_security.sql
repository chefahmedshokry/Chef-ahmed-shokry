-- Helper functions and Row Level Security.
-- Principle: the browser is never trusted. Access is decided here, in the database.

-- ---------------------------------------------------------------- helpers
create or replace function public.aal2() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((auth.jwt() ->> 'aal') = 'aal2', false)
$$;

-- Owner = the existing site admin_roles identity AND a session that completed MFA (aal2).
-- SECURITY DEFINER is intentional: the helper checks the canonical role registry while
-- callers remain constrained by the function's boolean result and the AAL2 claim.
create or replace function public.is_owner() returns boolean
language sql stable security definer set search_path = '' as $$
  select public.aal2() and exists (
    select 1 from public.admin_roles ar
    where ar.user_id = auth.uid() and lower(ar.role) = 'owner'
  )
$$;

-- Active member of the property with one of the roles. Food Safety Manager and Administrator
-- additionally require an MFA session (aal2).
create or replace function public.has_role(p_property uuid, p_roles public.app_role[]) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1
    from public.memberships m
    join public.profiles p on p.id = m.user_id
    where m.user_id = auth.uid() and m.property_id = p_property
      and m.outlet_id is null
      and m.active and p.active and m.role = any (p_roles)
      and (m.role in ('employee', 'supervisor') or public.aal2())
  )
$$;

-- Like has_role, but an outlet-scoped membership only counts for its own outlet.
create or replace function public.has_role_for_outlet(p_property uuid, p_outlet uuid, p_roles public.app_role[]) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1
    from public.memberships m
    join public.profiles p on p.id = m.user_id
    where m.user_id = auth.uid() and m.property_id = p_property
      and (m.outlet_id is null or m.outlet_id = p_outlet)
      and m.active and p.active and m.role = any (p_roles)
      and (m.role in ('employee', 'supervisor') or public.aal2())
  )
$$;

create or replace function public.is_member(p_property uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select public.is_owner() or exists (
    select 1 from public.memberships m join public.profiles p on p.id = m.user_id
    where m.user_id = auth.uid() and m.property_id = p_property and m.active and p.active
  )
$$;

create or replace function public.shares_property(p_user uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from public.memberships a join public.memberships b on a.property_id = b.property_id
    where a.user_id = auth.uid() and a.active and b.user_id = p_user and b.active
  )
$$;

-- ---------------------------------------------------------------- privileges
-- Restrict only HACCP objects. Do not revoke privileges from unrelated public tables,
-- including the existing knowledge library and admin_roles.
revoke all on table public.properties, public.outlets, public.profiles, public.memberships,
  public.record_types, public.haccp_records, public.haccp_record_versions,
  public.record_reviews, public.corrective_actions, public.site_settings, public.content_drafts,
  public.audit_log from anon, authenticated;
revoke all on sequence public.record_no_seq from anon, authenticated;
revoke execute on function public.aal2(), public.is_owner(),
  public.has_role(uuid, public.app_role[]), public.has_role_for_outlet(uuid, uuid, public.app_role[]),
  public.is_member(uuid), public.shares_property(uuid) from public, anon;

grant usage on schema public to authenticated;
grant select on public.properties, public.outlets, public.profiles, public.memberships,
  public.record_types, public.haccp_records, public.haccp_record_versions, public.record_reviews,
  public.corrective_actions, public.audit_log, public.site_settings, public.content_drafts to authenticated;
grant insert on public.haccp_records, public.corrective_actions to authenticated;
grant insert, update on public.properties, public.outlets, public.memberships, public.record_types,
  public.site_settings, public.content_drafts to authenticated;
grant update on public.profiles to authenticated;
grant delete on public.content_drafts to authenticated;
grant execute on function public.aal2(), public.is_owner(), public.has_role(uuid, public.app_role[]),
  public.has_role_for_outlet(uuid, uuid, public.app_role[]), public.is_member(uuid), public.shares_property(uuid) to authenticated;

-- ---------------------------------------------------------------- enable RLS everywhere
alter table public.properties enable row level security;
alter table public.outlets enable row level security;
alter table public.profiles enable row level security;
alter table public.memberships enable row level security;
alter table public.record_types enable row level security;
alter table public.haccp_records enable row level security;
alter table public.haccp_record_versions enable row level security;
alter table public.record_reviews enable row level security;
alter table public.corrective_actions enable row level security;
alter table public.site_settings enable row level security;
alter table public.content_drafts enable row level security;
alter table public.audit_log enable row level security;

-- ---------------------------------------------------------------- policies
-- properties / outlets
create policy properties_read on public.properties for select to authenticated using (public.is_member(id));
create policy properties_write on public.properties for insert to authenticated with check (public.is_owner());
create policy properties_update on public.properties for update to authenticated using (public.is_owner()) with check (public.is_owner());

create policy outlets_read on public.outlets for select to authenticated
  using (public.is_owner() or public.has_role_for_outlet(property_id, id,
    array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]));
create policy outlets_insert on public.outlets for insert to authenticated
  with check (public.is_owner() or public.has_role(property_id, array['admin']::public.app_role[]));
create policy outlets_update on public.outlets for update to authenticated
  using (public.is_owner() or public.has_role(property_id, array['admin']::public.app_role[]))
  with check (public.is_owner() or public.has_role(property_id, array['admin']::public.app_role[]));

-- profiles: self, colleagues in a shared property, owner. Self-service edit; activation is guarded by a trigger (03).
create policy profiles_read on public.profiles for select to authenticated
  using (id = auth.uid() or public.shares_property(id) or public.is_owner());
create policy profiles_update on public.profiles for update to authenticated
  using (id = auth.uid() or public.is_owner()
         or exists (select 1 from public.memberships m where m.user_id = profiles.id and public.has_role(m.property_id, array['admin']::public.app_role[])))
  with check (id = auth.uid() or public.is_owner()
         or exists (select 1 from public.memberships m where m.user_id = profiles.id and public.has_role(m.property_id, array['admin']::public.app_role[])));

-- memberships: a user sees their own; admins/FSM see their property; only owner/admin change them, never their own.
create policy memberships_read on public.memberships for select to authenticated
  using (user_id = auth.uid() or public.is_owner()
         or public.has_role(property_id, array['admin', 'food_safety_manager']::public.app_role[]));
create policy memberships_insert on public.memberships for insert to authenticated
  with check (public.is_owner() or (public.has_role(property_id, array['admin']::public.app_role[]) and user_id <> auth.uid()));
create policy memberships_update on public.memberships for update to authenticated
  using (public.is_owner() or (public.has_role(property_id, array['admin']::public.app_role[]) and user_id <> auth.uid()))
  with check (public.is_owner() or (public.has_role(property_id, array['admin']::public.app_role[]) and user_id <> auth.uid()));

-- Owner identity remains in admin_roles; its existing self-read RLS policy is preserved.

-- record types: readable by every signed-in user; changed by the owner
create policy record_types_read on public.record_types for select to authenticated using (true);
create policy record_types_insert on public.record_types for insert to authenticated with check (public.is_owner());
create policy record_types_update on public.record_types for update to authenticated using (public.is_owner()) with check (public.is_owner());

-- records: employees see their own; supervisors, FSM and admins see the property; owner sees all.
create policy records_read on public.haccp_records for select to authenticated
  using (created_by = auth.uid()
         or public.has_role_for_outlet(property_id, outlet_id, array['supervisor', 'food_safety_manager', 'admin']::public.app_role[])
         or public.is_owner());
create policy records_insert on public.haccp_records for insert to authenticated
  with check (created_by = auth.uid() and status = 'submitted'
              and public.has_role_for_outlet(property_id, outlet_id,
                    array['employee', 'supervisor', 'food_safety_manager', 'admin']::public.app_role[]));
-- No UPDATE and no DELETE policy exists for records: changes go through audited functions (04).

create policy versions_read on public.haccp_record_versions for select to authenticated
  using (exists (select 1 from public.haccp_records r where r.id = record_id));
create policy reviews_read on public.record_reviews for select to authenticated
  using (exists (select 1 from public.haccp_records r where r.id = record_id));

-- corrective actions: insert by supervisor/FSM; changes only through advance_corrective_action (04)
create policy ca_read on public.corrective_actions for select to authenticated
  using (owner_user = auth.uid() or created_by = auth.uid() or public.is_owner()
         or exists (select 1 from public.haccp_records r where r.id = corrective_actions.record_id
           and public.has_role_for_outlet(r.property_id, r.outlet_id, array['supervisor', 'food_safety_manager', 'admin']::public.app_role[])));
create policy ca_insert on public.corrective_actions for insert to authenticated
  with check (created_by = auth.uid() and status = 'open'
              and exists (select 1 from public.haccp_records r where r.id = corrective_actions.record_id
                and r.property_id = corrective_actions.property_id
                and public.has_role_for_outlet(r.property_id, r.outlet_id, array['supervisor', 'food_safety_manager']::public.app_role[])));

-- owner administration
create policy settings_all_read on public.site_settings for select to authenticated using (public.is_owner());
create policy settings_insert on public.site_settings for insert to authenticated with check (public.is_owner());
create policy settings_update on public.site_settings for update to authenticated using (public.is_owner()) with check (public.is_owner());
create policy drafts_read on public.content_drafts for select to authenticated using (public.is_owner());
create policy drafts_insert on public.content_drafts for insert to authenticated with check (public.is_owner());
create policy drafts_update on public.content_drafts for update to authenticated using (public.is_owner()) with check (public.is_owner());
create policy drafts_delete on public.content_drafts for delete to authenticated using (public.is_owner());

-- audit log: owner, and FSM/admin of the property; nobody can write through the API
create policy audit_read on public.audit_log for select to authenticated
  using (public.is_owner()
         or (property_id is not null and public.has_role(property_id, array['food_safety_manager', 'admin']::public.app_role[])));
