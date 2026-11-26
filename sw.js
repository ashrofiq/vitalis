/* Service worker Vitalis (PWA). Menyimpan cangkang aplikasi agar terbuka cepat dan bisa offline.
   Nama cache memuat nomor versi dan sidik berkas, diisi otomatis oleh tools/build.py,
   sehingga berkas ini berubah bila aplikasi berubah dan pembaruan terdeteksi. */
const CACHE='vitalis-pwa-1.0.0-e4a880e9';
const SHELL=['./','index.html','manifest.webmanifest','icons/icon.svg','icons/icon-192.png','icons/icon-512.png','icons/icon-maskable-512.png'];
self.addEventListener('install',e=>{
  e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL)));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('message',e=>{
  if(e.data==='skip')self.skipWaiting();
});
self.addEventListener('fetch',e=>{
  const r=e.request;
  if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.origin!==location.origin)return;
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>{
    const net=fetch(r).then(res=>{
      if(res&&res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp));}
      return res;
    }).catch(()=>hit);
    return hit||net;
  }));
});
