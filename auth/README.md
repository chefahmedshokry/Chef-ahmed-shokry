# Owner authentication and MFA

This is the first isolated owner-authentication increment. It does not alter the public library, Career Center, existing Supabase tables, RLS policies, or HACCP migrations.

## Files
- `login.html`: email/password sign-in.
- `setup-mfa.html`: TOTP enrolment, QR display, challenge and verification.
- `verify-mfa.html`: challenge/verify for an enrolled TOTP factor.
- `owner.html`: protected owner access entry point.
- `shared.js`: Supabase client and owner/AAL2 guard.
- `config.js`: public project URL and publishable key only.

## Configuration and security
- The Supabase project URL and public publishable key are configured in `config.js`.
- Never place a `service_role`, secret key, database password, or TOTP secret in the repository.
- Serve over HTTPS. ES modules do not work reliably from `file://`.
- The deployed origin must be allowed in Supabase Auth URL settings if required by the project's Auth configuration.
- Public sign-up is disabled. Only the pre-existing owner account with `public.admin_roles.role='owner'` may enrol the owner authenticator.
- Keep the existing `admin_roles` self-read RLS policy intact.

## Verified scope
The owner completed live tests against the configured Supabase project:
- Email/password sign-in.
- TOTP authenticator enrolment and verification.
- Sign-out and subsequent sign-in.
- AAL2 challenge and verification.
- Owner role confirmation on the protected owner page.

## Scope and limitations
This is a protected authentication entry point, not the finished content-management dashboard. It does not yet implement content editing, HACCP management, invitations, password reset, account recovery, owner-profile activation, or staff role management. Do not treat the successful authentication test as verification of those future modules or of the live HACCP schema.
