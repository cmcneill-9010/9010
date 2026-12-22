import json,glob,re
def num(t):
    if t is None:return None
    m=re.search(r'(-?[\d,]*\.?\d+)\s*(million|billion|trillion)?',t)
    if not m:return None
    v=float(m.group(1).replace(',',''));mul={'million':1e6,'billion':1e9,'trillion':1e12}.get(m.group(2),1);return v*mul
def g(d,*path):
    for p in path:
        if not isinstance(d,dict) or p not in d:return None
        d=d[p]
    return d.get('text') if isinstance(d,dict) else d
def load():
    out={}
    for f in glob.glob('/tmp/g3/fb/*/*.json'):
        if '/oceans/' in f or '/world/' in f or '/antarctica/' in f:continue
        d=json.load(open(f))
        n=g(d,'Government','Country name','conventional short form')
        if not n or n.lower().startswith('none'):n=g(d,'Government','Country name','conventional long form')
        if not n:continue
        n=re.sub(r'\s*\(.*?\)','',n).strip()
        out[n]=d
    return out
REN={'Burma':'Myanmar','Turkey (Turkiye)':'Turkey','Turkiye':'Turkey','Czechia':'Czechia','Korea, South':'South Korea','Korea, North':'North Korea','Holy See':'Vatican City','Cabo Verde':'Cape Verde',"Cote d'Ivoire":'Ivory Coast','Congo, Democratic Republic of the':'DR Congo','Congo, Republic of the':'Republic of the Congo','Gambia, The':'The Gambia','Bahamas, The':'The Bahamas','Micronesia, Federated States of':'Micronesia'}
import html
def first(d,*path):
    x=d
    for p in path:
        if not isinstance(x,dict) or p not in x:return None
        x=x[p]
    def walk(v):
        if isinstance(v,dict):
            if 'text' in v:return v['text']
            for k in v:
                r=walk(v[k])
                if r:return r
        return None
    return walk(x)
def load2():
    D=load();out={}
    REN.update({'DRC':'DR Congo','Congo':'Republic of the Congo','Turkey (Turkiye)':'Turkey'})
    for n,d in D.items():
        n=html.unescape(n);n=REN.get(n,n);out[n]=d
    return out
