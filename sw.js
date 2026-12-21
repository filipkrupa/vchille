// Buď v chille – offline: stránka a jazyky z cache, správy najprv zo siete
const C='bvch-v5';
const CORE=['./','index.html','i18n/sk.json','i18n/cs.json','i18n/es.json','i18n/uk.json','i18n/ru.json','i18n/en.json','i18n/de.json','i18n/pl.json','i18n/hu.json','i18n/rom.json','i18n/hi.json','i18n/sr.json','i18n/fr.json','i18n/ka.json','i18n/rue.json','feed.json','manifest.webmanifest','icon-180.png','icon-512.png','fonts/AtkinsonHyperlegibleNext-Regular.woff2','fonts/AtkinsonHyperlegibleNext-Bold.woff2','fonts/AtkinsonHyperlegibleNext-ExtraBold.woff2','fonts/GolosText-cyr-400.woff2','fonts/GolosText-cyr-700.woff2','fonts/GolosText-cyr-800.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  if(u.origin!==location.origin){if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith(caches.open(C).then(c=>c.match(r).then(m=>m||fetch(r).then(res=>{c.put(r,res.clone());return res}))));return}
  if(/feed\.json$|index\.html$|\/$|\/i18n\//.test(u.pathname)){e.respondWith(fetch(r).then(res=>{caches.open(C).then(c=>c.put(r,res.clone()));return res}).catch(()=>caches.match(r,{ignoreSearch:true})));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{caches.open(C).then(c=>c.put(r,res.clone()));return res})))});
