import json,glob,re
from qlib import Builder
exec(open('build37_factbook.py').read().split("D={}")[0])  # helpers: NAME,REG,UN,LOOK,num,T
def pct(t):
    if not t or '%' not in t:return None
    m=re.search(r'(-?[\d.]+)%',t.replace(',',''));return float(m.group(1)) if m else None
def latest(g):
    if not isinstance(g,dict):return None
    if 'text' in g:return g['text']
    ks=sorted([k for k in g if re.search(r'\d{4}$',k)],reverse=True)
    return (g[ks[0]] or {}).get('text') if ks else None
D={}
for f in glob.glob('/tmp/fb/*/*.json'):
    d=json.load(open(f));sn=T(d.get('Government'),'Country name','conventional short form') or ''
    if sn.lower()=='none':sn=T(d.get('Government'),'Country name','conventional long form') or ''
    k=LOOK.get(sn.lower())
    if not k or k not in UN:continue
    e=d.get('Economy',{});r={}
    sec=e.get('GDP - composition, by sector of origin',{});eu=e.get('GDP - composition, by end use',{})
    for key,src in [('agri',T(sec,'agriculture')),('ind',T(sec,'industry')),('house',T(eu,'household consumption')),('gov',T(eu,'government consumption')),('inv',T(eu,'investment in fixed capital')),('exp',T(eu,'exports of goods and services')),('imp',T(eu,'imports of goods and services'))]:
        v=pct(src)
        if v is not None:r[key]=abs(v)
    he=e.get('Average household expenditures',{});v=pct(T(he,'on food'))
    if v is not None:r['food']=v
    v=pct(T(he,'on alcohol and tobacco'))
    if v is not None:r['booze']=v
    v=pct(T(e,'Taxes and other revenues'))
    if v is not None:r['tax']=v
    v=pct(latest(e.get('Unemployment rate')))
    if v is not None:r['unemp']=v
    v=pct(T(e,'Youth unemployment rate (ages 15-24)','total'))
    if v is not None:r['youth']=v
    v=pct(latest(e.get('Remittances')))
    if v is not None:r['remit']=v
    v=pct(T(e,'Population below poverty line'))
    if v is not None:r['pov']=v
    D[k]=r
print(len(D))
SRC=[("CIA World Factbook (public domain), via factbook/factbook.json","https://github.com/factbook/factbook.json")]
AN={'World':'a country’s','Europe':'a European country’s','Africa':'an African country’s','Asia':'an Asian country’s','Americas':'an American country’s'}
def qt(thing,reg,what):
    return f"{thing} share of a country’s {what} in the Americas" if reg=='Americas' else f"{thing} share of {AN[reg]} {what}"
SPEC=[('agri','Farming’s','economy',"Agriculture’s share of GDP, latest estimate."),
('ind','Industry’s','economy',"Industry’s share of GDP (manufacturing, mining, construction and utilities), latest estimate."),
('house','Household spending’s','economy',"Household consumption as a share of GDP, latest estimate."),
('gov','Government spending’s','economy',"Government consumption as a share of GDP, latest estimate."),
('inv','Investment’s','economy',"Investment in fixed capital as a share of GDP, latest estimate."),
('exp','Exports’','economy',"Exports of goods and services as a share of GDP, latest estimate."),
('imp','Imports’','economy',"Imports of goods and services as a share of GDP, latest estimate."),
('food','Food’s','household budget',"Food’s share of household spending, latest estimate."),
('booze','Booze and tobacco’s','household budget',"Alcohol and tobacco’s share of household spending, latest estimate."),
('tax','Tax’s','economy',"Central government tax and other revenue as a share of GDP, latest estimate."),
('unemp','Jobseekers’','workforce',"Unemployment rate: share of the labour force looking for work, latest estimate."),
('youth','Jobless young people’s','young workforce',"Youth unemployment (ages 15–24), latest estimate."),
('remit','Money sent home’s','economy',"Remittances from people working abroad as a share of GDP, latest estimate."),
('pov','Poverty’s','population',"Share of people below the national poverty line, latest estimate (lines differ by country)."),]
B=Builder('v4_factbook_economy_2026-12-21');ZERO={}
for key,lab,what,note in SPEC:
    for reg in ['World','Europe','Africa','Asia','Americas']:
        codes=[k for k in D if key in D[k] and (reg=='World' or REG[k]==reg)]
        if len(codes)<15:continue
        vals={NAME[k]:D[k][key] for k in codes};near=sum(1 for v in vals.values() if 7<=v<=13)
        if near<2:continue
        it={n:round(v,1) for n,v in vals.items() if v>=0.5}
        q=qt(lab,reg,what)
        if B.add(q,"Money & work","country",it,"2019–2025",note+" Countries with almost none score 0%.",SRC,total=100,deck="World",structure="poll",minn=6):
            ZERO[q]=[n for n,v in vals.items() if v<0.5]
print(len(B.Q));print(B.commit({},'2026-12-21p'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in ZERO:
        q.update(sub='Economy',diff='easy',style='A',sample='n/a (records or official statistics)',broad=True);q.pop('q_orig',None)
        for i in q['items']:i['p']=round(i['v'],1)
        q['items']+=[{'n':n,'v':0,'p':0} for n in ZERO[q['q']]]
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
for q in B.Q:print(' ',q['q'],len(q['items']))
