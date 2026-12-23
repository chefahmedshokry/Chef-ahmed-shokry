// Server-only helpers for the LinkedIn connection. The leading underscore stops Vercel making this file an endpoint.
// Secrets are read from environment variables and are never logged or returned to the browser.
import { createCipheriv, createDecipheriv, createHash, randomBytes, timingSafeEqual } from "node:crypto";

// Public values, the same as auth/config.js (tests/linkedin.test.mjs checks they match).
export const SUPABASE_URL = "https://urizurpevvnlegkwvkzq.supabase.co";
export const SUPABASE_PUBLISHABLE_KEY = "sb_publishable_73rzYsrf4NcI2cum4ETzWg_XsQGMbq-";

export const SCOPE = "w_member_social";
export const AUTHORIZE_URL = "https://www.linkedin.com/oauth/v2/authorization";
export const TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken";
export const INTROSPECT_URL = "https://www.linkedin.com/oauth/v2/introspectToken";
export const STATE_COOKIE = "__Host-li_oauth_state";
export const STATE_TTL_SECONDS = 600;
const CALLBACK_PATH = "/api/linkedin/callback";

export function getConfig(env = process.env) {
  const config = {
    clientId: env.LINKEDIN_CLIENT_ID,
    clientSecret: env.LINKEDIN_CLIENT_SECRET,
    redirectUri: env.LINKEDIN_REDIRECT_URI,
    serviceKey: env.SUPABASE_SERVICE_ROLE_KEY,
    // Any long random secret; SHA-256 turns it into the 32-byte AES key.
    tokenKey: createHash("sha256").update(env.LINKEDIN_TOKEN_ENCRYPTION_KEY || "").digest(),
  };
  const missing = [];
  if (!config.clientId) missing.push("LINKEDIN_CLIENT_ID");
  if (!config.clientSecret) missing.push("LINKEDIN_CLIENT_SECRET");
  if (!config.serviceKey) missing.push("SUPABASE_SERVICE_ROLE_KEY");
  if ((env.LINKEDIN_TOKEN_ENCRYPTION_KEY || "").length < 32) missing.push("LINKEDIN_TOKEN_ENCRYPTION_KEY");
  // No default on purpose: the redirect URL must be set explicitly.
  let url = null;
  try { url = new URL(config.redirectUri); } catch { /* reported below */ }
  if (!url || url.protocol !== "https:" || url.pathname !== CALLBACK_PATH || url.search || url.hash) {
    missing.push("LINKEDIN_REDIRECT_URI");
  }
  if (missing.length) {
    console.error("LinkedIn integration: missing or invalid settings: " + missing.join(", "));
    return { missing };
  }
  return { ...config, origin: url.origin, missing };
}

const timeout = () => AbortSignal.timeout(8000);

export function json(body, status = 200, headers = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", ...headers },
  });
}

export const randomState = () => randomBytes(32).toString("base64url");
export const hashState = (state) => createHash("sha256").update(state).digest("hex");

export function sameString(a, b) {
  const x = Buffer.from(String(a ?? "")), y = Buffer.from(String(b ?? ""));
  return x.length > 0 && x.length === y.length && timingSafeEqual(x, y);
}

export function readCookie(request, name) {
  for (const part of (request.headers.get("cookie") || "").split(";")) {
    const i = part.indexOf("=");
    if (i > 0 && part.slice(0, i).trim() === name) return part.slice(i + 1).trim();
  }
  return null;
}

export const stateCookie = (value, maxAge) =>
  `${STATE_COOKIE}=${value}; Path=/; Max-Age=${maxAge}; HttpOnly; Secure; SameSite=Lax`;

// AES-256-GCM. The owner's user id is bound in, so a ciphertext copied to another row will not decrypt.
export function encrypt(plain, key, userId) {
  const iv = randomBytes(12);
  const cipher = createCipheriv("aes-256-gcm", key, iv);
  cipher.setAAD(Buffer.from(userId));
  const data = Buffer.concat([cipher.update(plain, "utf8"), cipher.final()]);
  return ["v1", iv, cipher.getAuthTag(), data].map((p) => (typeof p === "string" ? p : p.toString("base64url"))).join(".");
}

export function decrypt(packed, key, userId) {
  const [version, iv, tag, data] = String(packed).split(".");
  if (version !== "v1") throw new Error("unknown token format");
  const decipher = createDecipheriv("aes-256-gcm", key, Buffer.from(iv, "base64url"), { authTagLength: 16 });
  decipher.setAAD(Buffer.from(userId));
  decipher.setAuthTag(Buffer.from(tag, "base64url"));
  return Buffer.concat([decipher.update(Buffer.from(data, "base64url")), decipher.final()]).toString("utf8");
}

// Returns { userId } only for a signed-in owner whose session passed MFA (AAL2).
export async function requireOwner(request) {
  const token = /^Bearer ([\w-]+\.[\w-]+\.[\w-]+)$/.exec(request.headers.get("authorization") || "")?.[1];
  if (!token) return { error: json({ error: "not_signed_in" }, 401) };
  const headers = { apikey: SUPABASE_PUBLISHABLE_KEY, Authorization: `Bearer ${token}` };

  // Supabase Auth verifies the token. Only after that are its claims read.
  const userResponse = await fetch(`${SUPABASE_URL}/auth/v1/user`, { headers, signal: timeout() });
  if (!userResponse.ok) return { error: json({ error: "not_signed_in" }, 401) };
  const user = await userResponse.json();
  const claims = JSON.parse(Buffer.from(token.split(".")[1], "base64url").toString("utf8"));
  if (!user.id || claims.sub !== user.id || claims.aal !== "aal2") return { error: json({ error: "mfa_required" }, 403) };

  const roleResponse = await fetch(
    `${SUPABASE_URL}/rest/v1/admin_roles?select=role&user_id=eq.${encodeURIComponent(user.id)}`, { headers, signal: timeout() });
  const roles = roleResponse.ok ? await roleResponse.json() : [];
  if (!roles.some((r) => r.role === "owner")) return { error: json({ error: "not_owner" }, 403) };
  return { userId: user.id };
}

// Database access with the server key. These tables are closed to browser roles.
export async function db(config, path, { method = "GET", body, prefer } = {}) {
  const headers = { apikey: config.serviceKey };
  // Legacy service_role keys are JWTs and also go in Authorization; sb_secret_ keys do not.
  if (config.serviceKey.startsWith("eyJ")) headers.Authorization = `Bearer ${config.serviceKey}`;
  if (body) headers["Content-Type"] = "application/json";
  if (prefer) headers.Prefer = prefer;
  const response = await fetch(`${SUPABASE_URL}/rest/v1/${path}`, { method, headers, body: body && JSON.stringify(body), signal: timeout() });
  if (!response.ok) throw new Error(`database ${method} ${path.split("?")[0]} failed with ${response.status}`);
  const text = await response.text();
  return text ? JSON.parse(text) : null;
}

// JSON parse errors can quote the data being parsed, so only their name is logged.
export const describe = (error) => (error instanceof SyntaxError ? error.name : error.message);

export function linkedInPost(url, fields) {
  return fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams(fields),
    signal: timeout(),
  });
}
