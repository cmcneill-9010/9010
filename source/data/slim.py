import json,sys
src,*outs=sys.argv[1:]
d=json.load(open(src))
def num(x):
    if isinstance(x,float):
        if x.is_integer() and abs(x)<1e15: return int(x)
        return float(f"{x:.6g}") if abs(x)>=1 else x
    return x
for q in d['questions']:
    for k in ('q_orig','sample','conf'): q.pop(k,None)
    if 'total' in q: q['total']=num(q['total'])
    for it in q.get('items',[]):
        if 'v' in it: it['v']=num(it['v'])
s=json.dumps(d,separators=(',',':'),ensure_ascii=False)
for o in outs: open(o,'w').write(s)
print(len(s.encode()))
