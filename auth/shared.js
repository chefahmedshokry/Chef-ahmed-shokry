import { createClient } from "https://esm.sh/@supabase/supabase-js@2";
import { SUPABASE_URL, SUPABASE_ANON_KEY } from "./config.js";

export function getClient() {
  if (!SUPABASE_URL || !SUPABASE_ANON_KEY || SUPABASE_ANON_KEY.includes("PASTE_YOUR_")) {
    throw new Error("Supabase public key is not configured. Add the publishable/anon key in auth/config.js. Never use a service_role or secret key.");
  }
  return createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });
}
export function showMessage(el, message, isError=false) {
  el.textContent = message;
  el.classList.remove("hidden","error");
  if (isError) el.classList.add("error");
}
export async function requireOwnerAal2(client) {
  const { data:{user}, error:userError } = await client.auth.getUser();
  if (userError || !user) throw new Error("Please sign in first.");
  const { data:assurance, error:aalError } = await client.auth.mfa.getAuthenticatorAssuranceLevel();
  if (aalError) throw aalError;
  if (assurance.currentLevel !== "aal2") {
    location.replace("./verify-mfa.html");
    throw new Error("Additional verification required.");
  }
  const { data:roleData, error:roleError } = await client.from("admin_roles").select("role").eq("user_id",user.id).maybeSingle();
  if (roleError) throw roleError;
  if (roleData?.role !== "owner") throw new Error("This account is not authorised as the site owner.");
  return user;
}
