// GET /api/linkedin/callback : LinkedIn redirects here. It validates the state and holds the code, encrypted.
// No token is requested here: LinkedIn's redirect cannot prove who is signed in. complete.mjs does that.
import {
  STATE_COOKIE, db, describe, encrypt, getConfig, hashState, readCookie, sameString, stateCookie,
} from "../_linkedin.mjs";

// Only fixed result codes reach the page. Nothing supplied by the request is echoed back.
function finish(result, { keepCookie = false } = {}) {
  const headers = {
    Location: `/auth/linkedin.html?result=${result}`,
    "Cache-Control": "no-store",
    "Referrer-Policy": "no-referrer",
  };
  if (!keepCookie) headers["Set-Cookie"] = stateCookie("", 0);
  return new Response(null, { status: 303, headers });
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
    // CSRF check 2: it must be an unexpired state this server issued, not already used.
    const stateHash = hashState(state);
    const pending = `linkedin_oauth_states?state_hash=eq.${stateHash}&code_enc=is.null&expires_at=gt.${new Date().toISOString()}`;
    const code = params.get("code");

    if (params.get("error") || !code || code.length > 2048) {
      const rows = await db(config, pending, { method: "DELETE", prefer: "return=representation" });
      if (rows?.length !== 1) return rejected();
      return finish(params.get("error") ? "cancelled" : "failed");
    }
    const rows = await db(config, pending, {
      method: "PATCH", prefer: "return=representation", body: { code_enc: encrypt(code, config.tokenKey, stateHash) },
    });
    if (rows?.length !== 1) return rejected();
    return finish("verify", { keepCookie: true });
  } catch (error) {
    console.error("LinkedIn callback failed:", describe(error));
    return finish("failed");
  }
}
