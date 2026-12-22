// GET: connection status, checked live with LinkedIn. DELETE: remove the stored tokens. Owner only.
// Tokens are never included in a response.
import { INTROSPECT_URL, db, describe, decrypt, getConfig, json, linkedInPost, requireOwner } from "../_linkedin.mjs";

async function guard(request) {
  const config = getConfig();
  if (config.missing.length) return { response: json({ error: "not_configured" }, 503) };
  const { userId, error } = await requireOwner(request);
  return error ? { response: error } : { config, userId };
}

export async function GET(request) {
  try {
    const { config, userId, response } = await guard(request);
    if (response) return response;
    const [row] = await db(config,
      `linkedin_tokens?select=access_token_enc,scope,expires_at&user_id=eq.${encodeURIComponent(userId)}`);
    if (!row) return json({ connected: false });

    let accessToken;
    try {
      accessToken = decrypt(row.access_token_enc, config.tokenKey, userId);
    } catch {
      // The encryption key changed or the row was altered: the token is unusable, so reconnect.
      console.error("LinkedIn status: stored token could not be decrypted");
      return json({ connected: true, active: false, scope: row.scope, expiresAt: row.expires_at });
    }
    let result = null;
    try {
      const check = await linkedInPost(INTROSPECT_URL, {
        client_id: config.clientId, client_secret: config.clientSecret, token: accessToken,
      });
      if (check.ok) result = await check.json();
    } catch (error) {
      console.error("LinkedIn status check unavailable:", error.name);
    }
    return json({
      connected: true,
      // true or false as LinkedIn reports it; null when LinkedIn could not be asked.
      active: result ? result.active === true : null,
      scope: row.scope,
      expiresAt: row.expires_at,
    });
  } catch (error) {
    console.error("LinkedIn status failed:", describe(error));
    return json({ error: "server_error" }, 500);
  }
}

export async function DELETE(request) {
  try {
    const { config, userId, response } = await guard(request);
    if (response) return response;
    await db(config, `linkedin_tokens?user_id=eq.${encodeURIComponent(userId)}`, { method: "DELETE" });
    return json({ connected: false });
  } catch (error) {
    console.error("LinkedIn disconnect failed:", describe(error));
    return json({ error: "server_error" }, 500);
  }
}
