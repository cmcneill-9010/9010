import json,hashlib
from qlib import Builder
F=json.load(open('/home/claude/art3/data/v3_flag_colours.json'))
cm=json.load(open('/tmp/d2/countries.json')); NAME={x['cca2']:x['name']['common'] for x in cm}
REG={}
for x in cm:
    if x['cca2'] in F and x.get('region'): REG.setdefault(x['region'],[]).append(x['cca2'])
SRC=[("Flag artwork: hampusborgos/country-flags (public domain), colours measured pixel by pixel","https://github.com/hampusborgos/country-flags")]
B=Builder('v4_flag_share_2026-12-21')
AN={'Europe':'a European','Africa':'an African','Asia':'an Asian','Americas':'an American','Oceania':'an Oceanian'}
NOTE="How much of the flag’s area is {c}. Flags with no {c} score 0%."
ZERO={}
for c in ['Red','White','Blue','Green','Yellow','Black','Orange']:
    for reg,codes in [('World',list(F))]+[(r,REG[r]) for r in ['Europe','Africa','Asia','Americas','Oceania']]:
        if reg=='Oceania' and c in('Orange',):continue
        it={NAME[k]:round(F[k].get(c,0),1) for k in codes if F[k].get(c,0)>=1}
        if len(it)<6:continue
        q=f"{c}’s share of a country’s flag" if reg=='World' else f"{c}’s share of {AN[reg]} country’s flag"
        if reg=='Americas':q=f"{c}’s share of a flag in the Americas"
        if B.add(q,"Places & flags","country",it,"2026",NOTE.format(c=c.lower()),SRC,total=100,deck="World",structure="poll",minn=6):
            ZERO[q]=[NAME[k] for k in codes if F[k].get(c,0)<1]
print(len(B.Q));print(B.commit({},'2026-12-21k'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in ZERO:
        q.update(sub='Flags',diff='easy',style='A',sample='n/a (records or official statistics)',broad=True,cat='Places & flags')
        for i in q['items']:i['p']=round(i['v'],1)
        q['items']+=[{'n':n,'v':0,'p':0} for n in ZERO[q['q']]]
        q.pop('q_orig',None);q.pop('pq',None)
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
for q in b['questions']:
    if q['q'] in list(ZERO)[:3]+["Green’s share of a European country’s flag"]:print(q['q'],len(q['items']),[(i['n'],i['p']) for i in q['items'][:4]],sum(1 for i in q['items'] if 5<=i['p']<=15))
print(list(ZERO))
