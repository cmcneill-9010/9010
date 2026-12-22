import json, hashlib, copy
BANK='/home/claude/art3/bank.json'
def ttu(w): return f"https://github.com/rfordatascience/tidytuesday/tree/main/data/{w[:4]}/{w}"
class Builder:
    def __init__(s,name): s.name=name; s.Q=[]
    def add(s,q,cat,pool,items,asOf,note,src,total=None,deck="Object",structure="partition",minn=7,w=1):
        items={str(k):float(v) for k,v in items.items() if v and float(v)>0}
        if len(items)<minn: return False
        tot=float(total) if total else sum(items.values())
        s.Q.append(dict(q=q,cat=cat,pool=pool,items=items,total=tot,asOf=asOf,note=note,src=src,deck=deck,structure=structure,w=w)); return True
    def commit(s,aliases=None,version=None):
        json.dump(s.Q,open(f'/home/claude/art3/data/{s.name}.json','w'),ensure_ascii=False,indent=0)
        b=json.load(open(BANK)); qs=b['questions']; idx={q['q']:i for i,q in enumerate(qs)}; proto={k:v for k,v in qs[0].items() if k!='items'}
        n=0
        for d in s.Q:
            tot=d['total']; items=sorted([{"n":k,"v":round(v,4),"p":round(v/tot*100,2)} for k,v in d['items'].items()],key=lambda x:-x['p'])
            q=copy.deepcopy(proto); q.update({"q":d['q'],"theme":d['q'],"cat":d['cat'],"pool":d['pool'],"structure":d['structure'],"unit":"","total":round(tot,4),"asOf":d['asOf'],"method":"dataset","conf":"high","note":d['note'],
              "src":[{"name":a,"url":u} for a,u in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"deck":d['deck'],"w":d['w'],"broad":True,"items":items})
            if d['q'] in idx: qs[idx[d['q']]]=q
            else: idx[d['q']]=len(qs); qs.append(q); n+=1
        for k,v in (aliases or {}).items():
            cur=b['aliases'].get(k,[]); b['aliases'][k]=cur+[a for a in v if a not in cur and a!=k]
        if version: b['version']=version
        json.dump(b,open(BANK,'w'),ensure_ascii=False,separators=(',',':'))
        return n,len(qs)
