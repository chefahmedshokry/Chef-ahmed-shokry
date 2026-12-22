// POST /api/linkedin/complete : owner only. Checks the owner role and MFA again, then exchanges the code.
import {
  SCOPE, STATE_COOKIE, TOKEN_URL, db, decrypt, describe, encrypt, getConfig, hashState, json, linkedInPost,
  readCookie, requireOwner, stateCookie,
} from "../_linkedin.mjs";

const done = (body, status = 200) => json(body, status, { "Set-Cookie": stateCookie("", 0) });

export async function POST(request) {
  try {
    const config = getConfig();
    if (config.missing.length) return json({ error: "not_configured" }, 503);
    if (request.headers.get("origin") !== config.origin) return json({ error: "wrong_origin" }, 403);
    const { userId, error } = await requireOwner(request);
    if (error) return error;

    const state = readCookie(request, STATE_COOKIE);
    if (!state) return json({ error: "expired_request" }, 400);
    const stateHash = hashState(state);
    // Must be the same owner who started, in the same browser. Deleting the row makes it single use.
    const rows = await db(config,
      `linkedin_oauth_states?state_hash=eq.${stateHash}&user_id=eq.${encodeURIComponent(userId)}` +
      `&code_enc=not.is.null&expires_at=gt.${new Date().toISOString()}`,
      { method: "DELETE", prefer: "return=representation" });
    if (rows?.length !== 1) return done({ error: "expired_request" }, 400);

    const response = await linkedInPost(TOKEN_URL, {
      grant_type: "authorization_code", code: decrypt(rows[0].code_enc, config.tokenKey, stateHash),
      client_id: config.clientId, client_secret: config.clientSecret, redirect_uri: config.redirectUri,
    });
    const token = await response.json().catch(() => ({}));
    if (!response.ok || !token.access_token || !Number.isFinite(token.expires_in)) {
      console.error("LinkedIn token exchange failed:", response.status, String(token.error || "").slice(0, 60));
      return done({ result: "failed" });
    }
    const scope = token.scope || SCOPE;
    if (!scope.split(/[\s,]+/).includes(SCOPE)) return done({ result: "missing_scope" });

    const now = Date.now();
    const later = (seconds) => new Date(now + seconds * 1000).toISOString();
    await db(config, "linkedin_tokens?on_conflict=user_id", {
      method: "POST",
      prefer: "resolution=merge-duplicates",
      body: {
        user_id: userId,
        access_token_enc: encrypt(token.access_token, config.tokenKey, userId),
        refresh_token_enc: token.refresh_token ? encrypt(token.refresh_token, config.tokenKey, userId) : null,
        scope,
        expires_at: later(token.expires_in),
        refresh_expires_at: token.refresh_token_expires_in ? later(token.refresh_token_expires_in) : null,
        updated_at: new Date(now).toISOString(),
      },
    });
    return done({ result: "connected" });
  } catch (error) {
    console.error("LinkedIn connection failed:", describe(error));
    return done({ error: "server_error" }, 500);
  }
}
