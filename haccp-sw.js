// Lets the two HACCP record pages open without a connection. It touches only these files and never API requests.
const CACHE = 'haccp-central-v4';
const SHELL = ['haccp-central.html', 'haccp-central.js', 'auth/shared.js', 'auth/config.js', 'auth/vendor/supabase-2.120.0.js',
  'haccp-records.html', 'haccp-offline.js', 'assets/css/library.css', 'assets/favicon.svg']
  .map(path => new URL(path, self.location.href).href);
self.addEventListener('install', event => { event.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', event => { event.waitUntil(caches.keys()
  .then(keys => Promise.all(keys.filter(k => k.startsWith('haccp-central-') && k !== CACHE).map(k => caches.delete(k))))
  .then(() => clients.claim())); });
self.addEventListener('fetch', event => {
  const url = event.request.url.split('?')[0];
  if (event.request.method !== 'GET' || !SHELL.includes(url)) return;
  // network first, so a new deployment is picked up; the cache is only the offline fallback
  event.respondWith(fetch(event.request).then(response => {
    if (response.ok) { const copy = response.clone(); caches.open(CACHE).then(c => c.put(url, copy)); }
    return response;
  }).catch(() => caches.open(CACHE).then(c => c.match(url))));
});
