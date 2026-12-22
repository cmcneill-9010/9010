import json,re
p='/home/claude/art3/bank.json'; b=json.load(open(p))
FIX={'Union of Soviet Socialist Republics':'Soviet Union','The Netherlands':'Netherlands','Iran (Islamic Rep. of)':'Iran','Russian Federation':'Russia','Syrian Arab Rep.':'Syria','Venezuela (Bolivarian Republic of)':'Venezuela','Dem. Rep. of the Congo':'DR Congo','United Rep. of Tanzania':'Tanzania','United States of America':'United States','United Kingdom of Great Britain and Northern Ireland':'United Kingdom','Türkiye':'Türkiye','Turkey':'Türkiye','Rep. of Korea':'South Korea','Republic of Korea':'South Korea','Korea, South':'South Korea','Viet Nam':'Vietnam','Bolivia (Plurinational State of)':'Bolivia','Czech Republic':'Czechia','Federal Republic of Germany':'West Germany','Lao People\'s Dem. Rep.':'Laos','Central African Rep.':'Central African Republic','Iran, Islamic Rep.':'Iran','Egypt, Arab Rep.':'Egypt','Hong Kong SAR, China':'Hong Kong','Sudan (Rep. of)':'Sudan','Unknown ':'Unknown','China, Hong Kong SAR':'Hong Kong','Serbia and Kosovo: S/RES/1244 (1999)':'Serbia and Kosovo','USA':'United States'}
n=0
for q in b['questions']:
    for it in q['items']:
        m=FIX.get(it['n'])
        if m and m!=it['n']: it['n']=m; n+=1
    # merge duplicate names after renaming
    seen={}
    for it in q['items']:
        if it['n'] in seen: seen[it['n']]['v']+=it['v']; seen[it['n']]['p']=round(seen[it['n']]['p']+it['p'],2)
        else: seen[it['n']]=it
    q['items']=sorted(seen.values(),key=lambda x:-x['p'])
    for it in q['items']: it['n']=re.sub(r"'([TSDM]|Ll|Re|Ve)\b",lambda m:"'"+m.group(1).lower(),it['n']).strip()
    q['items']=[i for i in q['items'] if i['n']]
    m={}
    for it in q['items']:
        k=it['n'].lower()
        if k in m: m[k]['v']+=it['v']; m[k]['p']=round(m[k]['p']+it['p'],2)
        else: m[k]=it
    q['items']=sorted(m.values(),key=lambda x:-x['p'])
    s=sum(i['p'] for i in q['items'])
    if q.get('structure')=='partition' and s>100.6:
        tv=sum(i['v'] for i in q['items'])
        for i in q['items']: i['p']=round(i['v']/tv*100,2)
        q['total']=round(tv,4)
json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':')); print('renamed',n)
