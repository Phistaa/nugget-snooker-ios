/* Home-screen web app: keep everything cached so it opens with no internet. */
const CACHE='nugget-snooker-6a6e4f7ab6';
const FILES=["./", "index.html", "fonts.css", "manifest.webmanifest", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "fonts/BarlowCondensed-500-latin-ext.woff2", "fonts/BarlowCondensed-500-latin.woff2", "fonts/BarlowCondensed-600-latin-ext.woff2", "fonts/BarlowCondensed-600-latin.woff2", "fonts/BarlowCondensed-700-latin-ext.woff2", "fonts/BarlowCondensed-700-latin.woff2", "fonts/Inter-400-latin-ext.woff2", "fonts/Inter-400-latin.woff2", "fonts/Inter-500-latin-ext.woff2", "fonts/Inter-500-latin.woff2", "fonts/Inter-600-latin-ext.woff2", "fonts/Inter-600-latin.woff2"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  // Network first for the page itself (so updates arrive), cache first for the rest.
  if(e.request.mode==='navigate'){
    e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(CACHE).then(c=>c.put('index.html',cp));return r;}).catch(()=>caches.match('index.html')));
    return;
  }
  e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));
});
