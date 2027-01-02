const V="9010-vg178";const FILES=["./","index.html","bank.bin","bank.x","d.x","config.js","manifest.webmanifest","icons/icon-192-v5b.png","icons/icon-512-v5b.png","icons/apple-touch-icon-v5b.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const put=(req,r)=>{if(r&&r.ok){const c=r.clone();caches.open(V).then(x=>x.put(req,c))}return r};
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET")return;const u=new URL(q.url);if(u.origin!==location.origin)return;
 // The question bank and icons: answer from cache straight away, refresh in the background.
 if(/\/(bank\.(bin|x)|icons\/)/.test(u.pathname)){e.respondWith(caches.open(V).then(c=>c.match(q,{ignoreSearch:true}).then(m=>{const net=fetch(q,{cache:"no-cache"}).then(r=>put(q,r)).catch(()=>m);return m||net})));return}
 // Everything else: network first so updates land, cache when offline.
 e.respondWith(fetch(q,{cache:"no-cache"}).then(r=>put(q,r)).catch(()=>caches.match(q).then(m=>m||caches.match("index.html"))))});
