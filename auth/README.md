# Owner authentication and dashboard

## Authentication
- `login.html`: email/password sign-in.
- `setup-mfa.html`: TOTP enrolment and verification.
- `verify-mfa.html`: challenge/verify for an enrolled TOTP factor.
- `shared.js`: Supabase client and owner/AAL2 guard.
- `config.js`: public project URL and publishable key only.

## Dashboard foundation
- `owner.html`: protected owner access page.
- `dashboard.html`: owner-only overview, live read-only counts for the existing `knowledge_articles` and `knowledge_categories` tables, and links to public workspaces.
- `dashboard.css`: responsive green-and-gold administration UI.

The first dashboard increment is intentionally read-only. It does not write to the database, alter grants or RLS, publish site content, or expose HACCP operations. The live HACCP migrations are not assumed to be installed. Content editing, draft/version workflow, audit views, settings and staff-role management require separate schema and policy verification before implementation.

## Security
- Every dashboard load calls `requireOwnerAal2`: authenticated user, current AAL2 session and existing `public.admin_roles.role='owner'` row are required.
- The dashboard uses only the public Supabase publishable key.
- No service-role key, secret key, database password or TOTP secret belongs in the repository.
- Database read access remains governed by the existing RLS policies. The browser UI is not an authorization boundary.

## Verified authentication scope
The owner previously completed live email/password sign-in, TOTP enrolment, sign-out/sign-in, MFA challenge and AAL2 owner-role verification. This does not imply that future dashboard modules or HACCP migrations have been tested against the live project.
