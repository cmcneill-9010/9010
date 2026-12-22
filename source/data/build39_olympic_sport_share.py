import json,re,collections
import pandas as pd
from qlib import Builder
cm=json.load(open('/tmp/d2/countries.json'));NAME={x['cca2']:x['name']['common'] for x in cm}
IOC={x['cioc']:x['cca2'] for x in cm if x.get('cioc')}
ol=pd.read_csv('/tmp/oly.csv');ol=ol[ol.medal.notna()&(ol.season=='Summer')]
m=ol.drop_duplicates(['games','event','medal','noc'])
m=m[m.noc.isin(IOC)];m['c']=m.noc.map(IOC)
tot=m.groupby('c').size();ok=tot[tot>=10].index
t=m[m.c.isin(ok)].groupby(['c','sport']).size().unstack(fill_value=0)
share=t.div(t.sum(axis=1),axis=0)*100
SRC=[("Olympic results 1896–2016 (Sports Reference/Olympedia) via TidyTuesday","https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-07-27")]
B=Builder('v4_olympic_sport_share_2026-12-21');Z={}
LAB={'Equestrianism':'Equestrian','Canoeing':'Canoeing','Art Competitions':None}
for sp in share.columns:
    lab=LAB.get(sp,sp)
    if not lab:continue
    v=share[sp];near=((v>=7)&(v<=13)).sum();have=(v>=0.5).sum()
    if have<15 or near<3:continue
    it={NAME[c]:round(x,1) for c,x in v.items() if x>=0.5}
    q=f"{lab}’s share of a country’s Olympic medals"
    if B.add(q,"Sport","country",it,"1896–2016",f"Share of a country’s Summer Olympic medals won in {lab.lower()}, 1896–2016. Team events count once. Only countries with 10+ medals count; those with no {lab.lower()} medals score 0%.",SRC,total=100,deck="World",structure="poll",minn=6):
        Z[q]=[NAME[c] for c,x in v.items() if x<0.5]
print(len(ok),len(B.Q),[d['q'] for d in B.Q])
b=json.load(open('/home/claude/art3/bank.json'))
drop=[q for q in b['questions'] if re.match(r'A country’s share of all Olympic gold medals in ',q['q']) or (re.match(r'A sport’s share of .+ (Summer|Winter) Olympic gold medals$',q['q']) and 'all Summer' not in q['q'])]
b['questions']=[q for q in b['questions'] if q not in drop]
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'reason':'Too specific: replaced by "[sport]’s share of a country’s Olympic medals"','questions':drop},open('/home/claude/art3/data/v4_olympic_specific_cut_2026-12-21.json','w'),ensure_ascii=False,indent=0)
print('dropped',len(drop))
print(B.commit({},'2026-12-21o'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in Z:
        q.update(sub='Olympics',diff='easy',style='A',sample='n/a (records or official statistics)',broad=True);q.pop('q_orig',None)
        for i in q['items']:i['p']=round(i['v'],1)
        q['items']+=[{'n':n,'v':0,'p':0} for n in Z[q['q']]]
        print(q['q'],len(q['items']),[(i['n'],i['p']) for i in q['items'] if 9<=i['p']<=11][:4])
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
