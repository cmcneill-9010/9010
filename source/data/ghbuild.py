import re
a=open('/home/claude/art4/index.html').read();old=open('/home/claude/9010/index.html').read()
vp='viewport-fit=cover">'
i=old.index(vp)+len(vp);j=old.index('<title>')
extra=old[i:j].strip()
extra=re.sub(r'<link rel="preload"[^>]*>','',extra)
k=a.index('<link rel="preload"');k=a.index('>',k)+1
s=a[:k]+extra+a[k:]
s=s.replace('<!doctype html>','<!doctype html>\n<!-- 90/10 © 2026 C. McNeill. All rights reserved. Not to be copied, modified or redistributed without permission. -->',1)
sw='<script>if("serviceWorker" in navigator&&location.protocol==="https:"&&!window.claude)window.addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>'
s=s.replace('</body>',sw+'</body>',1)
assert s.count('<title>')==1 and s.count('config.js')==2
open('/home/claude/9010/index.html','w').write(s);print('gh ok',len(s))
