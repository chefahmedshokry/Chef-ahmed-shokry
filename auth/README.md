# Owner authentication and MFA

This is a first, isolated authentication increment. It does not alter the public library, Career Center, existing Supabase tables, RLS policies, or HACCP migrations.

## Files
- `login.html`: email/password sign-in.
- `setup-mfa.html`: TOTP enrolment, QR display, challenge and verification.
- `verify-mfa.html`: challenge/verify for an already-enrolled TOTP factor.
- `owner.html`: protected owner landing page.
- `shared.js`: Supabase client and server-authoritative owner/AAL2 guard.
- `config.js`: public project URL and publishable/anon key only.

## Required configuration
1. Set `SUPABASE_ANON_KEY` in `config.js` to the project's public publishable/anon key.
2. Never place a `service_role`, secret key, database password, or TOTP secret in the repository.
3. Serve over HTTPS (Vercel does this for the deployed site). ES modules do not work reliably from `file://`; use a local web server for local testing.
4. In Supabase Auth URL configuration, add the deployed origin to the allowed redirect URLs if required by the project's Auth settings.

The known project URL is already configured. The public key has deliberately been left as a placeholder until it is copied from Project Settings → API. It is safe to share the publishable/anon key, but do not share any secret key.

## Owner prerequisites
- The user must already exist in Supabase Auth (public sign-up remains disabled).
- The user must have the existing `public.admin_roles` row with `role='owner'`.
- The `admin_roles` self-read RLS policy must remain intact.
- Enrolment must be completed by the owner while signed in; project-level TOTP enablement alone is not enrolment.
- After verification, the app checks `currentLevel === 'aal2'` and reads the owner's role from `admin_roles`.

## Scope and limitations
This is not the HACCP dashboard and does not connect HACCP data. It does not implement invitations, password reset, account recovery, owner-profile activation, or staff role management. The dashboard intentionally contains no data-management actions yet. Do not merge/deploy until the public key is configured and browser tests pass against the actual Supabase project.
