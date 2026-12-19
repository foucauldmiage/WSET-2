import json,re
from PIL import Image,ImageDraw,ImageFont
s=open('app.html').read()
s=s.replace('.big{text-align:left}','.big{text-align:left}\n.next .big{text-align:center}')
s=s.replace('${w.a?`❌ ${esc(w.a.chosen)}<br>`:"⏳ Pas répondu<br>"}✅ <b>${esc(q[3][0])}</b>','${w.a?`Ta réponse : ${esc(w.a.chosen)}<br>`:"Pas répondu<br>"}Bonne réponse : <b>${esc(q[3][0])}</b>')
s=s.replace('<div class="tip">💡 ${esc(q[5])}</div>','<div class="tip"><b>Astuce :</b> ${esc(q[5])}</div>')
data=''.join(open(f).read() for f in ['q1.js','q2.js','q3.js','q4.js','q5.js'])+"\nconst Q=[...Q1,...Q2,...Q3,...Q4,...Q5];\n"
s=s.replace('/*DATA*/',data)
# fichier unique (artifact + téléchargement)
open('wset2-qcm.html','w').write(s)
# version PWA
head='<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<link rel="icon" href="icon-192.png">\n<meta name="apple-mobile-web-app-title" content="WSET 2">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
p=s.replace('<title>',head+'<title>',1)
p=p.replace('home();\n</script>','home();\ntry{if("serviceWorker" in navigator&&location.protocol==="https:")navigator.serviceWorker.register("sw.js")}catch(e){}\n</script>')
open('pwa/index.html','w').write(p)
json.dump({"name":"Révisions WSET 2","short_name":"WSET 2","start_url":"./","scope":"./","display":"standalone","background_color":"#faf6f2","theme_color":"#5b1a2e","lang":"fr","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open('pwa/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
import hashlib
v=hashlib.md5(p.encode()).hexdigest()[:8]
open('pwa/sw.js','w').write(f'''const C="wset2-{v}";
const F=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","apple-touch-icon.png"];
self.addEventListener("install",e=>{{e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))}});
self.addEventListener("activate",e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener("fetch",e=>{{if(e.request.method!=="GET")return;e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request).catch(()=>caches.match("index.html"))))}});
''')
f='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
for n,sz in [('icon-512.png',512),('icon-192.png',192),('apple-touch-icon.png',180)]:
    im=Image.new('RGB',(sz,sz),'#5b1a2e');d=ImageDraw.Draw(im)
    ft=ImageFont.truetype(f,int(sz*.42));t="W2"
    b=d.textbbox((0,0),t,font=ft);d.text(((sz-b[2]-b[0])/2,(sz-b[3]-b[1])/2-sz*.04),t,font=ft,fill='#f4c9d4')
    ft2=ImageFont.truetype(f,int(sz*.09));t2="WSET";b2=d.textbbox((0,0),t2,font=ft2)
    d.text(((sz-b2[2]-b2[0])/2,sz*.72),t2,font=ft2,fill='#ffffff')
    im.save('pwa/'+n)
print("ok",v)
