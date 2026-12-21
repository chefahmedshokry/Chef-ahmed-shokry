// GET /api/linkedin/callback : LinkedIn redirects here. Validates state, then exchanges the code server side.
import {
  SCOPE, STATE_COOKIE, TOKEN_URL, db, encrypt, getConfig, hashState, linkedInPost, readCookie, sameString, stateCookie,
} from "../_lib/linkedin.mjs";

// Only fixed result codes reach the page. Nothing supplied by the request is echoed back.
function finish(result) {
  return new Response(null, {
    status: 303,
    headers: {
      Location: `/auth/linkedin.html?result=${result}`,
      "Set-Cookie": stateCookie("", 0),
      "Cache-Control": "no-store",
      "Referrer-Policy": "no-referrer",
    },
  });
}

const rejected = () => new Response("Invalid or expired sign-in request. Start again from the owner dashboard.", {
  status: 401, headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" },
});

export async function GET(request) {
  try {
    const config = getConfig();
    if (config.missing.length) return finish("not_configured");
    const params = new URL(request.url).searchParams;
    const state = params.get("state");

    // CSRF check 1: the state must match the cookie of the browser that started the flow.
    if (!sameString(state, readCookie(request, STATE_COOKIE))) return rejected();
    // CSRF check 2: it must be an unexpired state this server issued. Deleting it makes it single use.
    const rows = await db(config,
      `linkedin_oauth_states?state_hash=eq.${hashState(state)}&expires_at=gt.${new Date().toISOString()}`,
      { method: "DELETE", prefer: "return=representation" });
    if (rows?.length !== 1) return rejected();
    const userId = rows[0].user_id;

    if (params.get("error")) return finish("cancelled");
    const code = params.get("code");
    if (!code) return finish("failed");

    const response = await linkedInPost(TOKEN_URL, {
      grant_type: "authorization_code", code,
      client_id: config.clientId, client_secret: config.clientSecret, redirect_uri: config.redirectUri,
    });
    const token = await response.json().catch(() => ({}));
    if (!response.ok || !token.access_token || !Number.isFinite(token.expires_in)) {
      console.error("LinkedIn token exchange failed:", response.status, String(token.error || "").slice(0, 60));
      return finish("failed");
    }
    const scope = token.scope || SCOPE;
    if (!scope.split(/[\s,]+/).includes(SCOPE)) return finish("missing_scope");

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
    return finish("connected");
  } catch (error) {
    console.error("LinkedIn callback failed:", error.message);
    return finish("failed");
  }
}
