import json,pandas as pd
from qlib import Builder
cm=json.load(open('/tmp/d2/countries.json'));NAME={x['cca2']:x['name']['common'] for x in cm};REG={x['cca2']:x.get('region') for x in cm};C3={x['cca3']:x['cca2'] for x in cm}
UN={x['cca2'] for x in cm if x.get('unMember') or x['cca2'] in ('PS','VA','XK','TW')}
fr=pd.concat([pd.read_csv('/tmp/tt/2026-04-21_'+f).rename(columns={c:'what' for c in ['expenditure_type','financing_scheme','spending_purpose']}) for f in ['health_spending.csv','financing_schemes.csv','spending_purpose.csv']])
fr=fr[fr.indicator_code.str.endswith('_che')&(fr.year>=2019)&fr.iso3_code.isin(C3)]
fr=fr.sort_values('year').groupby(['iso3_code','indicator_code']).last().reset_index()
SRC=[("WHO Global Health Expenditure Database, via TidyTuesday (2026-04-21)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2026/2026-04-21")]
AN={'World':'a country’s','Europe':'a European country’s','Africa':'an African country’s','Asia':'an Asian country’s','Americas':'an American country’s'}
def qt(thing,reg): return f"{thing} share of a country’s health spending in the Americas" if reg=='Americas' else f"{thing} share of {AN[reg]} health spending"
SPEC=[('hf3_che','Out-of-pocket payments’',"Money patients pay themselves at the point of care."),('hf2_che','Private insurance’s',"Voluntary schemes such as private health insurance."),('ext_che','Foreign aid’s',"Health spending paid for from abroad, such as aid and donors."),('hc3_che','Long-term care’s',"Long-term care, such as care homes and home care."),('hc6_che','Prevention’s',"Preventive care: vaccines, screening and public health."),('hc5_che','Medicines and kit’s',"Medical goods bought outside hospitals, such as pharmacy medicines."),('hc7_che','Admin’s',"Running the health system: governance and administration.")]
B=Builder('v4_health_spending_2026-12-21');ZERO={}
for code,lab,note in SPEC:
    d=fr[fr.indicator_code==code];vals0={C3[r.iso3_code]:float(r.value) for r in d.itertuples() if C3[r.iso3_code] in UN}
    for reg in ['World','Europe','Africa','Asia','Americas']:
        ks=[k for k in vals0 if reg=='World' or REG[k]==reg]
        if len(ks)<15:continue
        vals={NAME[k]:vals0[k] for k in ks}
        if sum(1 for v in vals.values() if 7<=v<=13)<2:continue
        it={n:round(v,1) for n,v in vals.items() if v>=0.5};q=qt(lab,reg)
        if B.add(q,"Money & work","country",it,"2019–2023",note+" Share of current health spending, latest year available. Countries with almost none score 0%.",SRC,total=100,deck="World",structure="poll",minn=6):ZERO[q]=[n for n,v in vals.items() if v<0.5]
print(len(B.Q));print(B.commit({},'2026-12-21q'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in ZERO:
        q.update(sub='Economy',diff='medium',style='A',sample='n/a (records or official statistics)',broad=True);q.pop('q_orig',None)
        for i in q['items']:i['p']=round(i['v'],1)
        q['items']+=[{'n':n,'v':0,'p':0} for n in ZERO[q['q']]]
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
for q in B.Q:print(' ',q['q'],len(q['items']))
