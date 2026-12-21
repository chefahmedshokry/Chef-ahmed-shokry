// node --test tests/linkedin.test.mjs   (no network: Supabase and LinkedIn are faked)
import { test, beforeEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY, encrypt, decrypt } from "../api/_linkedin.mjs";
import { POST as start } from "../api/linkedin/start.mjs";
import { GET as callback } from "../api/linkedin/callback.mjs";
import { GET as status, DELETE as disconnect } from "../api/linkedin/status.mjs";

const ORIGIN = "https://site.example";
const USER = "11111111-1111-1111-1111-111111111111";
Object.assign(process.env, {
  LINKEDIN_CLIENT_ID: "client-id",
  LINKEDIN_CLIENT_SECRET: "CLIENT-SECRET",
  LINKEDIN_REDIRECT_URI: `${ORIGIN}/api/linkedin/callback`,
  SUPABASE_SERVICE_ROLE_KEY: "sb_secret_SERVER",
  LINKEDIN_TOKEN_ENCRYPTION_KEY: "test-only-secret-that-is-long-enough-000",
});

const jwt = (aal) => ["h", Buffer.from(JSON.stringify({ sub: USER, aal })).toString("base64url"), "s"].join(".");
let states, tokens, exchanges, role, linkedInDown;
beforeEach(() => { states = new Map(); tokens = new Map(); exchanges = []; role = "owner"; linkedInDown = false; console.error = () => {}; });

globalThis.fetch = async (input, init = {}) => {
  const url = new URL(input), method = init.method || "GET";
  const reply = (body) => new Response(JSON.stringify(body), { status: 200 });
  if (url.hostname === "www.linkedin.com") {
    if (linkedInDown) throw new TypeError("network down");
    if (url.pathname.endsWith("introspectToken")) return reply({ active: true });
    exchanges.push(Object.fromEntries(init.body));
    return reply({ access_token: "ACCESS-TOKEN", expires_in: 5184000, scope: "w_member_social" });
  }
  if (url.pathname === "/auth/v1/user") return reply({ id: USER });
  if (url.pathname.endsWith("/admin_roles")) return reply([{ role }]);
  assert.equal(init.headers.apikey, "sb_secret_SERVER");
  const q = url.searchParams, body = init.body && JSON.parse(init.body);
  if (url.pathname.endsWith("/linkedin_oauth_states")) {
    if (method === "POST") { states.set(body.state_hash, body); return new Response(null, { status: 201 }); }
    const hash = q.get("state_hash")?.slice(3);
    if (!hash) return new Response(null, { status: 204 });
    const row = states.get(hash);
    if (!row || row.expires_at <= q.get("expires_at").slice(3)) return reply([]);
    states.delete(hash);
    return reply([row]);
  }
  if (method === "POST") { tokens.set(body.user_id, body); return new Response(null, { status: 201 }); }
  if (method === "DELETE") { tokens.delete(q.get("user_id").slice(3)); return new Response(null, { status: 204 }); }
  return reply([...tokens.values()]);
};

const request = (path, { method = "GET", aal = "aal2", headers = {} } = {}) =>
  new Request(ORIGIN + path, { method, headers: { origin: ORIGIN, authorization: `Bearer ${jwt(aal)}`, ...headers } });
async function begin() {
  const res = await start(request("/api/linkedin/start", { method: "POST" }));
  const url = new URL((await res.json()).url);
  return { res, url, state: url.searchParams.get("state"), cookie: res.headers.get("set-cookie").split(";")[0] };
}
const back = (query, cookie) => callback(new Request(`${ORIGIN}/api/linkedin/callback?${query}`, { headers: cookie ? { cookie } : {} }));

test("public Supabase values match auth/config.js", () => {
  const source = readFileSync(new URL("../auth/config.js", import.meta.url), "utf8");
  assert.ok(source.includes(SUPABASE_URL) && source.includes(SUPABASE_PUBLISHABLE_KEY));
});

test("start asks only for w_member_social and sets a protected cookie", async () => {
  const { res, url, state } = await begin();
  assert.equal(url.searchParams.get("scope"), "w_member_social");
  assert.equal(url.searchParams.get("redirect_uri"), process.env.LINKEDIN_REDIRECT_URI);
  assert.match(res.headers.get("set-cookie"), /HttpOnly; Secure; SameSite=Lax/);
  assert.ok(!url.toString().includes("CLIENT-SECRET") && !states.has(state), "only the state hash is stored");
});

test("start refuses non-owners, sessions without MFA, and other origins", async () => {
  const call = (options) => start(request("/api/linkedin/start", { method: "POST", ...options }));
  assert.equal((await call({ aal: "aal1" })).status, 403);
  assert.equal((await call({ headers: { authorization: "" } })).status, 401);
  assert.equal((await call({ headers: { origin: "https://evil.example" } })).status, 403);
  role = "editor";
  assert.equal((await call()).status, 403);
  assert.equal(states.size, 0);
});

test("callback stores the token encrypted and the state works once", async () => {
  const { state, cookie } = await begin();
  const res = await back(`code=abc&state=${state}`, cookie);
  assert.equal(res.headers.get("location"), "/auth/linkedin.html?result=connected");
  assert.equal(exchanges[0].client_secret, "CLIENT-SECRET");
  assert.ok(!JSON.stringify(tokens.get(USER)).includes("ACCESS-TOKEN"));
  assert.equal(decrypt(tokens.get(USER).access_token_enc, createHash("sha256").update(process.env.LINKEDIN_TOKEN_ENCRYPTION_KEY).digest(), USER), "ACCESS-TOKEN");
  assert.equal((await back(`code=abc&state=${state}`, cookie)).status, 401);
  assert.equal(exchanges.length, 1);
});

test("callback rejects forged, missing and expired state", async () => {
  const { state, cookie } = await begin();
  assert.equal((await back("code=abc&state=forged", cookie)).status, 401);
  assert.equal((await back(`code=abc&state=${state}`)).status, 401);
  assert.equal((await back("code=abc", cookie)).status, 401);
  for (const row of states.values()) row.expires_at = new Date(0).toISOString();
  assert.equal((await back(`code=abc&state=${state}`, cookie)).status, 401);
  assert.equal(exchanges.length, 0);
});

test("cancelling consent never echoes LinkedIn's text", async () => {
  const { state, cookie } = await begin();
  const res = await back(`error=user_cancelled_authorize&error_description=<script>&state=${state}`, cookie);
  assert.equal(res.headers.get("location"), "/auth/linkedin.html?result=cancelled");
});

test("status and disconnect never return secrets", async () => {
  const { state, cookie } = await begin();
  await back(`code=abc&state=${state}`, cookie);
  const text = await (await status(request("/api/linkedin/status"))).text();
  assert.equal(JSON.parse(text).active, true);
  assert.ok(!/ACCESS-TOKEN|CLIENT-SECRET|sb_secret|access_token/.test(text));
  await disconnect(request("/api/linkedin/status", { method: "DELETE" }));
  assert.equal(tokens.size, 0);
});

test("status still answers when LinkedIn is unreachable or the token cannot be decrypted", async () => {
  const { state, cookie } = await begin();
  await back(`code=abc&state=${state}`, cookie);
  const read = async () => (await status(request("/api/linkedin/status"))).json();
  linkedInDown = true;
  assert.equal((await read()).active, null);
  linkedInDown = false;
  tokens.get(USER).access_token_enc = encrypt("x", Buffer.alloc(32, 9), USER);
  assert.equal((await read()).active, false);
});

test("status and disconnect refuse sessions without MFA", async () => {
  assert.equal((await status(request("/api/linkedin/status", { aal: "aal1" }))).status, 403);
  assert.equal((await disconnect(request("/api/linkedin/status", { method: "DELETE", aal: "aal1" }))).status, 403);
});

test("a ciphertext cannot be moved to another user", () => {
  const key = Buffer.alloc(32, 1);
  assert.throws(() => decrypt(encrypt("x", key, "a"), key, "b"));
});

test("an unset redirect URL fails closed", async () => {
  const saved = process.env.LINKEDIN_REDIRECT_URI;
  delete process.env.LINKEDIN_REDIRECT_URI;
  assert.equal((await start(request("/api/linkedin/start", { method: "POST" }))).status, 503);
  process.env.LINKEDIN_REDIRECT_URI = saved;
});
