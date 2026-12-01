const CACHE='fieldwise-shell-v1';const ASSETS=['/','/static/field.css','/static/field.js','/static/manifest.json'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE).map(k=>caches.delete(k)))));self.clients.claim()});
// Never cache API responses, credentials or private HTML. The public shell contains no personal data.
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!ASSETS.includes(new URL(e.request.url).pathname))return;e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))});
