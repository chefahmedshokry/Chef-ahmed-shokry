// POST /api/linkedin/start : owner only. Creates a single-use state and returns the LinkedIn consent URL.
import {
  AUTHORIZE_URL, SCOPE, STATE_TTL_SECONDS, db, describe, getConfig, hashState, json, randomState, requireOwner, stateCookie,
} from "../_linkedin.mjs";

export async function POST(request) {
  try {
    const config = getConfig();
    if (config.missing.length) return json({ error: "not_configured" }, 503);
    // The state cookie only returns to the host that set it, so start on the redirect URL's host.
    if (request.headers.get("origin") !== config.origin) return json({ error: "wrong_origin" }, 403);
    const { userId, error } = await requireOwner(request);
    if (error) return error;

    const state = randomState();
    await db(config, `linkedin_oauth_states?expires_at=lt.${new Date().toISOString()}`, { method: "DELETE" });
    await db(config, "linkedin_oauth_states", {
      method: "POST",
      body: {
        state_hash: hashState(state),
        user_id: userId,
        expires_at: new Date(Date.now() + STATE_TTL_SECONDS * 1000).toISOString(),
      },
    });
    const url = new URL(AUTHORIZE_URL);
    url.search = new URLSearchParams({
      response_type: "code", client_id: config.clientId, redirect_uri: config.redirectUri, state, scope: SCOPE,
    });
    return json({ url: url.toString() }, 200, { "Set-Cookie": stateCookie(state, STATE_TTL_SECONDS) });
  } catch (error) {
    console.error("LinkedIn start failed:", describe(error));
    return json({ error: "server_error" }, 500);
  }
}
