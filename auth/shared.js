import { createClient } from "https://esm.sh/@supabase/supabase-js@2.117.3";
import { SUPABASE_URL, SUPABASE_ANON_KEY, PRODUCTION_ORIGIN } from "./config.js";
import { describeGuardFailure } from "./session-guard.js";

export { GUARD, OwnerGuardError, requireOwnerAal2, requireSession, describeGuardFailure, describeQueryError, loadTable, collectDiagnostics } from "./session-guard.js";
export { PRODUCTION_ORIGIN };

let clientInstance = null;

// One client per page. Creating several clients on the same storage key produces duplicate
// auth listeners / refresh timers that can race each other.
// The storage key is intentionally left at the library default so existing owner sessions stay valid.
export function getClient() {
  if (clientInstance) return clientInstance;
  if (!SUPABASE_URL || !SUPABASE_ANON_KEY || SUPABASE_ANON_KEY.includes("PASTE_YOUR_")) {
    throw new Error("Supabase public key is not configured. Add the publishable/anon key in auth/config.js. Never use a service_role or secret key.");
  }
  clientInstance = createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
    auth: {
      persistSession: true,
      autoRefreshToken: true,
      detectSessionInUrl: true,
      flowType: "pkce"
    }
  });
  return clientInstance;
}

export function showMessage(el, message, isError=false) {
  el.textContent = message;
  el.classList.remove("hidden","error");
  if (isError) el.classList.add("error");
}

// Renders a guard failure (text + optional "Sign in" link) into `el` using DOM text nodes only.
export function renderGuardFailure(el, error) {
  const info = describeGuardFailure(error, { origin: location.origin, productionOrigin: PRODUCTION_ORIGIN });
  // Separate language/direction per part so screen readers pick the right voice and Arabic is laid out right-to-left.
  const en = document.createElement("span"); en.lang = "en"; en.dir = "ltr"; en.textContent = info.en;
  const ar = document.createElement("span"); ar.lang = "ar"; ar.dir = "rtl"; ar.className = "bi-ar"; ar.textContent = info.ar;
  el.replaceChildren(en, document.createTextNode(" "), ar);
  if (info.action) {
    const link = document.createElement("a");
    link.href = info.action.href;
    link.textContent = " " + info.action.label;
    el.append(link);
  }
  return info;
}

// Shows any error in a status box: guard failures get the classified bilingual text (and sign-in link),
// everything else keeps its own message. Always visible and styled as an error.
export function showFailure(el, error) {
  if (error && error.name === "OwnerGuardError") renderGuardFailure(el, error);
  else el.textContent = String(error?.message || error || "Unexpected error");
  el.classList.remove("hidden");
  el.classList.add("error");
}

// Local scope ends ONLY this browser's session. The library default ("global") revokes every session of
// the owner, so signing out on a preview origin would silently kill the production session as well.
export async function signOutOwner(client) {
  try { await client.auth.signOut({ scope: "local" }); } finally { location.assign("./login.html"); }
}
