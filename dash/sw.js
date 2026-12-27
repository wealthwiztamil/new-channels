// newest copy first; without internet, or when GitHub has a bad hour, the last one that was seen
self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open('v1').then(x=>x.put(e.request,c)))}if(r.status>=500)return caches.match(e.request).then(m=>m||r);return r}).catch(()=>caches.match(e.request)))});
