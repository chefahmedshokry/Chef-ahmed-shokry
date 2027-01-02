import { SUPABASE_URL, SUPABASE_ANON_KEY } from "./config.js";

// The Supabase library is served from this site (supabase-js 2.120.0, browser build, unmodified).
// It is loaded here so that every page importing this module gets it without its own script tag.
await new Promise((resolve, reject) => {
  const script = document.createElement("script");
  script.src = new URL("./vendor/supabase-2.120.0.js", import.meta.url).href;
  script.onload = resolve;
  script.onerror = () => reject(new Error("The sign-in library could not be loaded."));
  document.head.append(script);
});
const { createClient } = globalThis.supabase;

// Preview copies use the live database, so they may read and sign in but not change anything.
// This guards against accidental changes from the pages. It is not a server-side permission.
const host = location.hostname;
// A preview built for a separate staging project may write; one that points at production stays read-only.
const isPreview = /\.(vercel|netlify)\.app$/.test(host) && host !== "chef-ahmed-shokry.vercel.app"
  && SUPABASE_URL.includes("urizurpevvnlegkwvkzq");
const PREVIEW_POSTS = /^\/auth\/v1\/(token|logout|factors\/[^/]+\/(challenge|verify))$/;

function previewFetch(input, init) {
  const request = new Request(input, init);
  const reading = ["GET", "HEAD", "OPTIONS"].includes(request.method);
  if (reading || (request.method === "POST" && PREVIEW_POSTS.test(new URL(request.url).pathname))) return fetch(request);
  const message = "Preview is read-only: nothing was changed. · المعاينة للقراءة فقط: لم يتغير شيء.";
  return Promise.resolve(new Response(JSON.stringify({ message, msg: message }), { status: 403, headers: { "Content-Type": "application/json" } }));
}

export function getClient() {
  if (!SUPABASE_URL || !SUPABASE_ANON_KEY || SUPABASE_ANON_KEY.includes("PASTE_YOUR_")) {
    throw new Error("Supabase public key is not configured. Add the publishable/anon key in auth/config.js. Never use a service_role or secret key.");
  }
  return createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
    auth: {
      persistSession: true,
      autoRefreshToken: true,
      detectSessionInUrl: true,
      flowType: "pkce"
    },
    global: isPreview ? { fetch: previewFetch } : {}
  });
}

export function showMessage(el, message, isError=false) {
  el.textContent = message;
  el.classList.remove("hidden","error");
  if (isError) el.classList.add("error");
}

export async function requireOwnerAal2(client) {
  // Resolve the persisted browser session before making an authenticated
  // request. This avoids racing the initial auth-storage restoration on
  // browsers that initialize the page more slowly.
  const { data: sessionData, error: sessionError } = await client.auth.getSession();
  if (sessionError) throw sessionError;
  if (!sessionData?.session) {
    throw new Error("No saved sign-in session was found in this browser. Sign in again in this same browser.");
  }

  const { data: userData, error: userError } = await client.auth.getUser();
  if (userError || !userData?.user) {
    throw new Error("Your saved sign-in session could not be verified. Sign in again in this same browser.");
  }

  const { data: assurance, error: aalError } = await client.auth.mfa.getAuthenticatorAssuranceLevel();
  if (aalError) throw aalError;
  if (assurance.currentLevel !== "aal2") {
    location.replace("./verify-mfa.html");
    throw new Error("Additional verification required.");
  }

  const user = userData.user;
  const { data: roleData, error: roleError } = await client
    .from("admin_roles")
    .select("role")
    .eq("user_id", user.id)
    .maybeSingle();
  if (roleError) throw roleError;
  if (roleData?.role !== "owner") throw new Error("This account is not authorised as the site owner.");
  return user;
}
