-- Onboarding of accounts that existed before HACCP was installed, and an owner-only account list.
begin;

-- The trigger on auth.users only covers new accounts. Existing ones get an INACTIVE profile; nothing is activated here.
insert into public.profiles (id, full_name, active)
select u.id, left(coalesce(u.raw_user_meta_data ->> 'full_name', ''), 160), false
from auth.users u
where not exists (select 1 from public.profiles p where p.id = u.id)
on conflict (id) do nothing;

-- auth.users is not exposed by the API; without the e-mail the owner cannot tell accounts apart.
create or replace function public.owner_accounts()
returns table (id uuid, email text, full_name text, active boolean)
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_owner() then raise exception 'only the owner with MFA may list accounts' using errcode = '42501'; end if;
  return query select p.id, u.email::text, p.full_name, p.active
    from public.profiles p join auth.users u on u.id = p.id order by p.active, u.email;
end $$;
revoke all on function public.owner_accounts() from public, anon, authenticated, service_role;
grant execute on function public.owner_accounts() to authenticated;
commit;
