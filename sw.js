const CACHE='sf49-v21m-app-cosmos5';
const CORE=['./','./index.html','./cosmos-engine.js','./manifest.webmanifest','./portfolio-v17.csv','./portfolio-v21m-exact.csv','./portfolio-v21m-historical-sixer.csv','./candidates/portfolio-v21m-topk-20270316-seed-16-field018.csv','./candidates/portfolio-v21m-topk-20270319-seed-19-field013.csv','./candidates/portfolio-v21m-deep-seed20270326-candidate001.csv','./historical-draws-1955-2026.csv','./historical-draws-wednesday-legacy-1986-2000.csv','./historical-draws-6aus49-complete-1955-2026.csv','./historical-draws-metadata.json','./historical-prizes.csv','./icon.svg'];
self.addEventListener('install',event=>{
 event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(CORE)));
 self.skipWaiting();
});
self.addEventListener('activate',event=>{
 event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('sf49-')&&k!==CACHE).map(k=>caches.delete(k)))));
 self.clients.claim();
});
self.addEventListener('fetch',event=>{
 const req=event.request;
 if(req.method!=='GET')return;
 const url=new URL(req.url);
 if(url.origin!==location.origin)return;
 const refreshFirst=req.mode==='navigate'||url.pathname.endsWith('/index.html')||/\.(csv|json|webmanifest|svg|js)$/.test(url.pathname);
 if(refreshFirst){
  event.respondWith(fetch(req).then(res=>{
   if(res.ok){const copy=res.clone();caches.open(CACHE).then(cache=>cache.put(req,copy));}
   return res;
  }).catch(()=>caches.match(req).then(cached=>cached||caches.match('./index.html'))));
  return;
 }
 event.respondWith(caches.match(req).then(cached=>cached||fetch(req).then(res=>{
  if(res.ok){const copy=res.clone();caches.open(CACHE).then(cache=>cache.put(req,copy));}
  return res;
 }).catch(()=>caches.match('./index.html'))));
});