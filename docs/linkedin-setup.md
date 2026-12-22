# LinkedIn connection (Share on LinkedIn, `w_member_social`)

**Production Redirect URL:** `https://chefahmedshokry.com/api/linkedin/callback`

## How it works
- `auth/linkedin.html`: owner-only page (owner role and AAL2).
- `api/linkedin/start.mjs`: creates a single-use, 10-minute state; returns the consent URL.
- `api/linkedin/callback.mjs`: checks the state against a cookie and the database, then holds the code encrypted.
- `api/linkedin/complete.mjs`: checks the owner and AAL2 again, then exchanges the code.
- `api/linkedin/status.mjs`: live status and disconnect. Tokens never leave the server.
- Tables `linkedin_oauth_states` and `linkedin_tokens`: server only; tokens are AES-256-GCM encrypted.

## Setup
1. Vercel → Settings → Domains: confirm `chefahmedshokry.com` serves the site itself. If it redirects to `www.chefahmedshokry.com`, use the `www` address in the Redirect URL, in `LINKEDIN_REDIRECT_URI` and in the tests below.
2. LinkedIn Developer Portal → your app → Products: add **Share on LinkedIn**. Auth tab: add the Redirect URL above.
3. Supabase → SQL Editor: run only `supabase/migrations/20261221000001_linkedin_oauth.sql`. Do not use `supabase db push`, which would also apply the unapproved HACCP migrations.
4. Vercel → Settings → Environment Variables (Production only, marked Sensitive):

| Name | Value |
|---|---|
| `LINKEDIN_CLIENT_ID` | LinkedIn app, Auth tab |
| `LINKEDIN_CLIENT_SECRET` | LinkedIn app, Auth tab |
| `LINKEDIN_REDIRECT_URI` | the Redirect URL above |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase → Project Settings → API Keys → secret key |
| `LINKEDIN_TOKEN_ENCRYPTION_KEY` | a new random password of at least 32 characters |

Never put these values in the repository or in chat.

5. Merge the pull request, or redeploy if already merged, so the variables take effect.

## Test
1. Open `https://chefahmedshokry.com/api/linkedin/callback?state=test`. Expected: "Invalid or expired sign-in request". A redirect with `result=not_configured` means a variable is missing (see Vercel logs).
2. Sign in at `/auth/login.html`, complete MFA, open `/auth/linkedin.html`. Expected: "Not connected."
3. Press **Connect LinkedIn**, then cancel on LinkedIn. Expected: "authorisation was cancelled".
4. Connect again and allow. Expected: "Connected. LinkedIn confirms the token is active until …".
5. Supabase → Table Editor → `linkedin_tokens`: one row whose token starts with `v1.` (encrypted).
6. Press **Disconnect**: the row is removed. Connect again to keep it.

## Limits
- Access tokens last 60 days; reconnect when expired.
- This connects the account. It does not publish posts. Publishing also needs the member's ID, which means adding **Sign In with LinkedIn using OpenID Connect** (`openid profile`) and reconnecting.
- Disconnect deletes the stored tokens. To withdraw consent too, remove the app in LinkedIn's settings (Data privacy → permitted services).
