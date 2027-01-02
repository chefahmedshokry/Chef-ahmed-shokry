// Refuses any target that is not the local stack or the one named staging project.
//   node tools/haccp_guard.mjs db  <postgres-url>
//   node tools/haccp_guard.mjs api <https-url>
// A remote target needs HACCP_STAGING_REF; production and the older test project are refused anywhere in the value.
export const FORBIDDEN = ['urizurpevvnlegkwvkzq', 'wichktbqcwagdolsppgn'];
const LOCAL = ['127.0.0.1', 'localhost'];

export function check(kind, value, env = process.env) {
  const text = decodeURIComponent(String(value || '')).toLowerCase();
  if (!text) throw new Error('no target given');
  if (FORBIDDEN.some(ref => text.includes(ref))) throw new Error('forbidden project');
  const url = new URL(value);
  const local = LOCAL.includes(url.hostname);
  const ref = env.HACCP_STAGING_REF || '';
  if (!local && (!/^[a-z]{20}$/.test(ref) || FORBIDDEN.includes(ref))) throw new Error('HACCP_STAGING_REF is missing or forbidden');
  if (kind === 'api') {
    if (url.username || url.search || url.hash || url.pathname !== '/') throw new Error('unexpected parts in the API URL');
    if (local ? url.protocol !== 'http:' : url.href !== `https://${ref}.supabase.co/`) throw new Error('API URL is not the staging project');
  } else if (kind === 'db') {
    // libpq reads host and other settings from the query string, so only sslmode may appear there
    if ([...url.searchParams.keys()].some(k => k !== 'sslmode') || url.hash) throw new Error('unexpected parameters in the database URL');
    if (!/^postgres(ql)?:$/.test(url.protocol)) throw new Error('not a postgres URL');
    if (!local) {
      const pooler = /^aws-[a-z0-9-]+\.pooler\.supabase\.com$/.test(url.hostname) && url.username === `postgres.${ref}`;
      const direct = url.hostname === `db.${ref}.supabase.co` && url.username === 'postgres';
      if (!pooler && !direct) throw new Error('database URL is not the staging project');
    }
  } else throw new Error('kind must be db or api');
  return local ? 'local' : 'staging';
}

if (process.argv[1] && import.meta.url.endsWith('/' + process.argv[1].split('/').pop())) {
  try { console.log(check(process.argv[2], process.argv[3])); }
  catch (error) { console.error('GUARD: ' + (error.code === 'ERR_INVALID_URL' ? 'not a valid URL' : error.message)); process.exit(1); }
}
