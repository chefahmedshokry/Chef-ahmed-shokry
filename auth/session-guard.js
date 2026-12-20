// Owner session guard, query helper and safe diagnostics.
// This module has NO imports so that it can be unit-tested in Node and reused by every auth page.
// It never reads, returns or logs access tokens, refresh tokens, e-mail addresses or user ids.

export const GUARD = Object.freeze({
  NO_SESSION: "NO_SESSION",
  SESSION_REJECTED: "SESSION_REJECTED",
  AUTH_UNREACHABLE: "AUTH_UNREACHABLE",
  MFA_REQUIRED: "MFA_REQUIRED",
  NOT_OWNER: "NOT_OWNER",
  ROLE_CHECK_FAILED: "ROLE_CHECK_FAILED",
  AUTH_ERROR: "AUTH_ERROR"
});

export class OwnerGuardError extends Error {
  constructor(code, message, details = {}) {
    super(message);
    this.name = "OwnerGuardError";
    this.code = code;
    this.details = details;
  }
}

// Auth error codes that mean "the server no longer accepts this session".
const REJECTED_CODES = new Set([
  "session_not_found", "session_expired", "refresh_token_not_found",
  "refresh_token_already_used", "bad_jwt", "invalid_jwt", "user_not_found"
]);
const NETWORK_TEXT = /failed to fetch|networkerror|network request failed|load failed|fetch failed/i;

// Maps a supabase-js auth error to a guard code. A network failure must never be reported as
// "your session is gone": the session may be perfectly valid.
export function classifyAuthError(error) {
  const name = String(error?.name || "");
  const status = Number(error?.status) || 0;
  const code = String(error?.code || "");
  const text = String(error?.message || "");
  if (name === "AuthRefreshDiscardedError" || name === "AuthSessionMissingError") return GUARD.NO_SESSION;
  if (name === "AuthRetryableFetchError" || error instanceof TypeError || NETWORK_TEXT.test(text)) return GUARD.AUTH_UNREACHABLE;
  if (REJECTED_CODES.has(code) || status === 401 || status === 403) return GUARD.SESSION_REJECTED;
  if (status >= 500) return GUARD.AUTH_UNREACHABLE;
  return GUARD.AUTH_ERROR;
}

function authFailure(error, step) {
  const code = classifyAuthError(error);
  return new OwnerGuardError(code, String(error?.message || "Authentication error"), {
    step, status: Number(error?.status) || null, authCode: error?.code ? String(error.code) : null, name: error?.name ? String(error.name) : null
  });
}

function defaultMfaRedirect() {
  if (typeof location !== "undefined") location.replace("./verify-mfa.html");
}

// Resolves the persisted browser session, then verifies AAL2 and the owner role.
// Returns the supabase user (API-compatible with the previous version) or throws OwnerGuardError with a `code`.
export async function requireOwnerAal2(client, { onMfaRequired = defaultMfaRedirect } = {}) {
  const user = await requireSession(client);

  let aalResult;
  try { aalResult = await client.auth.mfa.getAuthenticatorAssuranceLevel(); } catch (error) { throw authFailure(error, "getAuthenticatorAssuranceLevel"); }
  if (aalResult?.error) throw authFailure(aalResult.error, "getAuthenticatorAssuranceLevel");
  if (aalResult?.data?.currentLevel !== "aal2") {
    onMfaRequired();
    throw new OwnerGuardError(GUARD.MFA_REQUIRED, "Additional verification required.", {
      step: "aal", currentLevel: aalResult?.data?.currentLevel ?? null, nextLevel: aalResult?.data?.nextLevel ?? null
    });
  }

  let roleResult;
  try {
    roleResult = await client.from("admin_roles").select("role").eq("user_id", user.id).maybeSingle();
  } catch (error) {
    throw new OwnerGuardError(GUARD.ROLE_CHECK_FAILED, String(error?.message || "Owner role check failed"), { step: "admin_roles", ...describeQueryError(error) });
  }
  if (roleResult?.error) {
    throw new OwnerGuardError(GUARD.ROLE_CHECK_FAILED, String(roleResult.error.message || "Owner role check failed"), { step: "admin_roles", ...describeQueryError(roleResult.error) });
  }
  if (roleResult?.data?.role !== "owner") {
    throw new OwnerGuardError(GUARD.NOT_OWNER, "This account is not authorised as the site owner.", { step: "admin_roles" });
  }
  return user;
}

// Human-readable text for a guard failure, as separate English and Arabic parts so that the page can
// render each with its own lang/dir attributes. `text` is the joined "English · Arabic" form.
export function describeGuardFailure(error, { origin = "this address", productionOrigin = null } = {}) {
  const code = error?.code && Object.values(GUARD).includes(error.code) ? error.code : GUARD.AUTH_ERROR;
  const signIn = { href: "./login.html", label: "Sign in · تسجيل الدخول" };
  const differs = Boolean(productionOrigin) && origin !== productionOrigin;
  const hintEn = differs ? ` This page is running on ${origin}, not on ${productionOrigin}.` : "";
  const hintAr = differs ? ` هذه الصفحة تعمل على ${origin} وليس ${productionOrigin}.` : "";
  const make = (retryable, action, en, ar) => ({ code, retryable, action, en, ar, text: `${en} · ${ar}` });
  const detail = String(error?.message || "unknown error").slice(0, 200);
  switch (code) {
    case GUARD.NO_SESSION:
      return make(false, signIn,
        `No saved sign-in session was found for ${origin}. Browsers keep sign-in separately for every web address (preview links and other domains have none), or the session was ended elsewhere.${hintEn}`,
        `لم يتم العثور على جلسة دخول محفوظة لهذا العنوان. يحفظ المتصفح الجلسة لكل عنوان موقع على حدة، أو أنها انتهت في مكان آخر.${hintAr}`);
    case GUARD.SESSION_REJECTED:
      return make(false, signIn,
        `The authentication service rejected the saved session (expired, revoked, or ended by Sign out in another browser).${hintEn}`,
        `رفضت خدمة المصادقة الجلسة المحفوظة (منتهية أو ملغاة أو أُنهيت بتسجيل الخروج من متصفح آخر).${hintAr}`);
    case GUARD.AUTH_UNREACHABLE:
      return make(true, null,
        "Could not reach the authentication service. Your session was NOT rejected; check the connection and retry.",
        "تعذر الوصول إلى خدمة المصادقة. لم يتم رفض جلستك؛ تحقق من الاتصال ثم أعد المحاولة.");
    case GUARD.MFA_REQUIRED:
      return make(false, null, "Additional verification (AAL2) is required. Redirecting to verification…", "مطلوب تحقق إضافي. جارٍ التحويل…");
    case GUARD.NOT_OWNER:
      return make(false, null, "This account is not authorised as the site owner.", "هذا الحساب غير مخول كمالك للموقع.");
    case GUARD.ROLE_CHECK_FAILED:
      return make(true, null, `The owner-role check failed${error?.details?.code ? ` [${error.details.code}]` : ""}: ${detail}.`, "فشل التحقق من دور المالك.");
    default:
      return make(true, null, `Owner verification failed: ${detail}`, "فشل التحقق من المالك.");
  }
}

// Resolves the persisted browser session and verifies it with the auth server (no role or AAL check).
// Shared by the owner guard and the MFA pages so that every page classifies failures identically.
// Returns the supabase user or throws OwnerGuardError (NO_SESSION / SESSION_REJECTED / AUTH_UNREACHABLE / AUTH_ERROR).
export async function requireSession(client) {
  // Wait for storage restoration explicitly (documented, idempotent). Any problem is surfaced by getSession() below.
  if (typeof client.auth.initialize === "function") await client.auth.initialize();

  let sessionResult;
  try { sessionResult = await client.auth.getSession(); } catch (error) { throw authFailure(error, "getSession"); }
  if (sessionResult?.error) throw authFailure(sessionResult.error, "getSession");
  if (!sessionResult?.data?.session) {
    throw new OwnerGuardError(GUARD.NO_SESSION, "No saved sign-in session was found in this browser.", { step: "getSession" });
  }

  let userResult;
  try { userResult = await client.auth.getUser(); } catch (error) { throw authFailure(error, "getUser"); }
  if (userResult?.error) throw authFailure(userResult.error, "getUser");
  if (!userResult?.data?.user) {
    throw new OwnerGuardError(GUARD.SESSION_REJECTED, "The saved sign-in session could not be verified.", { step: "getUser" });
  }
  return userResult.data.user;
}

// Normalises a PostgREST / fetch error into { code, message, hint } so it can be shown, never hidden.
export function describeQueryError(error) {
  const code = String(error?.code || (error instanceof TypeError ? "NETWORK" : "ERROR"));
  const message = String(error?.message || error || "Unknown error").slice(0, 300);
  let hint = "";
  if (code === "42501") hint = "Permission denied by a row-level-security policy or missing grant. Check the session is AAL2 owner and the policies/grants on this table.";
  else if (code === "PGRST301" || code === "PGRST303" || /jwt/i.test(message)) hint = "The access token was rejected or has expired. Reload; if it persists the session needs to be renewed.";
  else if (code === "42703") hint = "A selected column does not exist in the live table (schema drift between code and database).";
  else if (code === "42P01" || code === "PGRST205" || code === "PGRST200") hint = "The table or relationship was not found in the live schema.";
  else if (code === "NETWORK" || NETWORK_TEXT.test(message)) hint = "The database API could not be reached. Check the connection (or a content-security/CORS block).";
  return { code, message, hint };
}

// Runs one SELECT and returns { ok:true, rows } or { ok:false, error }. A failed query can never be
// mistaken for an empty table because the caller must branch on `ok`.
export async function loadTable(client, { table, columns, order = [], limit = 0 }) {
  try {
    let query = client.from(table).select(columns);
    for (const o of order) query = query.order(o.column, { ascending: o.ascending !== false });
    if (limit) query = query.limit(limit);
    const { data, error } = await query;
    if (error) return { ok: false, table, error: describeQueryError(error) };
    if (!Array.isArray(data)) {
      return { ok: false, table, error: { code: "BAD_RESPONSE", message: "The database returned an unexpected response instead of a list of rows.", hint: "" } };
    }
    return { ok: true, table, rows: data, truncated: Boolean(limit) && data.length >= limit };
  } catch (error) {
    return { ok: false, table, error: describeQueryError(error) };
  }
}

// Safe, secret-free snapshot for the on-page diagnostics panel.
export async function collectDiagnostics(client, { window: win = globalThis, productionOrigin = null } = {}) {
  const d = { checkedAt: new Date().toISOString(), origin: win.location?.origin ?? "unknown", productionOrigin };
  d.onProductionOrigin = productionOrigin ? d.origin === productionOrigin : null;
  try {
    win.localStorage.setItem("__auth_probe__", "1");
    win.localStorage.removeItem("__auth_probe__");
    d.localStorage = "available";
  } catch { d.localStorage = "unavailable (sessions will not persist between pages)"; }
  try {
    // Key NAMES only; values (tokens) are never read.
    d.storedSessionKeys = Object.keys(win.localStorage).filter(k => /^sb-.+-auth-token$/.test(k));
  } catch { d.storedSessionKeys = "unreadable"; }
  try {
    const { data, error } = await client.auth.getSession();
    d.session = error ? `error (${classifyAuthError(error)})` : data?.session ? "present" : "absent";
    if (data?.session?.expires_at) d.sessionExpiresInMinutes = Math.round((data.session.expires_at * 1000 - Date.now()) / 60000);
  } catch { d.session = "error"; }
  try {
    const { data } = await client.auth.mfa.getAuthenticatorAssuranceLevel();
    d.assurance = { current: data?.currentLevel ?? null, next: data?.nextLevel ?? null };
  } catch { d.assurance = null; }
  return d;
}
