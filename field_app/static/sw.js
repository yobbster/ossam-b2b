const CACHE='ossam-shell-v2';const ASSETS=['/','/static/field.css','/static/field.js','/static/manifest.json','/static/ossam-icon.svg'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE&&(k.startsWith('fieldwise-shell-')||k.startsWith('ossam-shell-'))).map(k=>caches.delete(k)))));self.clients.claim()});
// Never cache API responses, credentials or private HTML. The public shell contains no personal data.
self.addEventListener('fetch',e=>{const url=new URL(e.request.url);if(e.request.method!=='GET'||url.origin!==self.location.origin||!ASSETS.includes(url.pathname))return;e.respondWith(fetch(e.request).catch(()=>caches.match(url.pathname)))});
