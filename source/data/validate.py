import json,re,collections,glob
p='/home/claude/art3/bank.json'; b=json.load(open(p)); qs=b['questions']
new=set()
for f in ['v3_bulk_2026a','v3_bulk_2026b','v3_flags_2026','v3_ftv_nature_lit']:
    try: new|={d['q'] for d in json.load(open(f'/home/claude/art3/data/{f}.json'))}
    except Exception as e: print('skip',f,e)
YR=re.compile(r'\b(1[0-9]\d\d|20[01]\d|202[0-3])\b|first listed|top eight|World Cup$|F1 season|Top 10 chart|weeks at No\. 1|Jan–Jun|Jul–Dec')
for q in qs:
    if q['q'] in new:
        q['broad']= not YR.search(q['q']) and q['cat'] not in ('Flags',)
        if q['cat']=='Flags' and 'the world’s flags' in q['q']: q['broad']=True
REQ={'cat':str,'q':str,'pool':str,'structure':str,'items':list,'src':list,'id':str,'deck':str,'asOf':str,'method':str,'note':str,'broad':bool,'total':(int,float)}
errs=collections.Counter(); ids=collections.Counter(q['id'] for q in qs); qq=collections.Counter(q['q'] for q in qs)
for q in qs:
    for k,t in REQ.items():
        if not isinstance(q.get(k),t): errs[f'bad {k}']+=1
    if len(q['items'])<7: errs['<7 items']+=1
    if any(not isinstance(i.get('n'),str) or not i['n'].strip() or not isinstance(i.get('p'),(int,float)) or i['p']<0 for i in q['items']): errs['bad item']+=1
    if len({i['n'].lower() for i in q['items']})<len(q['items']): errs['dup item names']+=1
    s=sum(i['p'] for i in q['items'])
    if q['structure']=='partition' and s>100.6: errs['partition>100']+=1; print('  >100',round(s,1),q['q'][:80])
    if q['structure'] not in ('partition','poll'): errs['structure']+=1
    if not q['src'] or not all(str(x.get('url','')).startswith('https://') for x in q['src']): errs['src url']+=1
    if ids[q['id']]>1: errs['dup id']+=1
    if qq[q['q']]>1: errs['dup q']+=1
    if any(len(i['n'])>60 for i in q['items']): errs['long name']+=1
    if 'nan' in [i['n'].lower() for i in q['items']]: errs['nan name']+=1
print('errors',dict(errs)); print('total',len(qs),'broad share',round(sum(q['broad'] for q in qs)/len(qs),2))
print(sorted(collections.Counter(q['cat'] for q in qs).items(),key=lambda x:x[1]))
json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
