import json,glob,re
from qlib import Builder
cm=json.load(open('/tmp/d2/countries.json'))
NAME={x['cca2']:x['name']['common'] for x in cm}; REG={x['cca2']:x.get('region') for x in cm}
UN={x['cca2'] for x in cm if x.get('unMember') or x['cca2'] in ('PS','VA','XK','TW')}
LOOK={}
for x in cm:
    for n in [x['name']['common'],x['name']['official']]+x.get('altSpellings',[]):LOOK[n.lower()]=x['cca2']
LOOK.update({'burma':'MM','turkey (turkiye)':'TR','turkiye':'TR','czechia':'CZ','korea, south':'KR','korea, north':'KP','congo, democratic republic of the':'CD','congo, republic of the':'CG',"cote d'ivoire":'CI','gambia, the':'GM','bahamas, the':'BS','micronesia, federated states of':'FM','timor-leste':'TL','cabo verde':'CV','eswatini':'SZ','holy see (vatican city)':'VA','west bank':None,'gaza strip':None})
def num(t):
    m=re.search(r'([\d,]*\.?\d+)\s*(million)?',t or '');
    if not m:return None
    v=float(m.group(1).replace(',',''));return v*1e6 if m.group(2) else v
def T(g,*ks):
    for k in ks:
        g=(g or {}).get(k)
    return (g or {}).get('text') if isinstance(g,dict) else None
D={}
for f in glob.glob('/tmp/fb/*/*.json'):
    d=json.load(open(f));sn=T(d.get('Government'),'Country name','conventional short form') or ''
    if sn.lower()=='none':sn=T(d.get('Government'),'Country name','conventional long form') or ''
    k=LOOK.get(sn.lower())
    if not k or k not in UN:continue
    g=d.get('Geography',{});p=d.get('People and Society',{});r={}
    ar=g.get('Area',{});tot=num(T(ar,'total ') or T(ar,'total'));land=num(T(ar,'land'));wat=num(T(ar,'water'))
    if tot and wat is not None:r['water']=wat/tot*100
    coast=num(T(g,'Coastline'));lb=num(T(g,'Land boundaries','total'))
    if coast is not None and lb is not None and coast+lb>0:r['coast']=coast/(coast+lb)*100;r['landb']=100-r['coast']
    lu=g.get('Land use',{})
    for key,lab in [('agricultural land','farm'),('agricultural land: arable land','arable'),('agricultural land: permanent pasture','pasture'),('other','other')]:
        v=num(T(lu,key))
        if v is not None and '%' in (T(lu,key) or ''):r[lab]=v
    irr=num(T(g,'Irrigated land'))
    if irr is not None and land:r['irr']=irr/land*100
    u=T(p,'Urbanization','urban population')
    if u and '%' in u:r['urban']=num(u)
    a=T(p,'Age structure','65 years and over')
    if a:r['old']=num(a)
    a=T(p,'Age structure','0-14 years')
    if a:r['kids']=num(a)
    al=p.get('Alcohol consumption per capita',{});tt=num(T(al,'total'))
    if tt and tt>=1:
        for b in ['beer','wine','spirits']:
            v=num(T(al,b))
            if v is not None:r[b]=v/tt*100
    D[k]=r
print(len(D))
SRC=[("CIA World Factbook (public domain), via factbook/factbook.json","https://github.com/factbook/factbook.json")]
AN={'World':'a country’s','Europe':'a European country’s','Africa':'an African country’s','Asia':'an Asian country’s','Americas':'an American country’s'}
def qt(thing,reg,what):
    return f"{thing}’s share of a country’s {what} in the Americas" if reg=='Americas' else f"{thing}’s share of {AN[reg]} {what}"
SPEC=[('water','Water','area',"Share of total area that is inland water: lakes, rivers and reservoirs. Sea isn’t counted."),
('coast','Coastline','border',"Coastline as a share of everything around the country: coastline plus land borders. Landlocked countries score 0%, islands with no land border 100%."),
('landb','Land border','border',"Land borders as a share of everything around the country: coastline plus land borders. Islands score 0%, landlocked countries 100%."),
('farm','Farmland','land',"Share of land used for farming: crops plus grazing."),
('arable','Cropland','land',"Share of land that’s arable: fields for crops like wheat and potatoes."),
('pasture','Pasture','land',"Share of land that’s permanent grazing pasture."),
('other','Wild land','land',"Share of land that’s neither farmland nor forest: desert, ice, mountains, scrub and towns."),
('irr','Irrigated land','land',"Irrigated land as a share of total land area."),
('urban','City dwellers','population',"Share of people living in urban areas."),
('old','Over-65s','population',"Share of the population aged 65 and over."),
('kids','Under-15s','population',"Share of the population aged 14 and under."),
('beer','Beer','drinking',"Beer’s share of pure alcohol drunk per person, 2019 estimates."),
('wine','Wine','drinking',"Wine’s share of pure alcohol drunk per person, 2019 estimates."),
('spirits','Spirits','drinking',"Spirits’ share of pure alcohol drunk per person, 2019 estimates."),]
B=Builder('v4_factbook_shares_2026-12-21');ZERO={};KEEP=[]
for key,lab,what,note in SPEC:
    for reg in ['World','Europe','Africa','Asia','Americas']:
        codes=[k for k in D if key in D[k] and (reg=='World' or REG[k]==reg)]
        if len(codes)<15:continue
        vals={NAME[k]:D[k][key] for k in codes}
        near=sum(1 for v in vals.values() if 7<=v<=13)
        if reg!='World' and near<2:continue
        it={n:round(v,1) for n,v in vals.items() if v>=0.5}
        q=qt('Spirits' if key=='spirits' else lab,reg,what)
        if key=='spirits':q=q.replace('Spirits’s','Spirits’')
        if B.add(q,"Places & flags","country",it,"2019–2025",note+(" Countries with almost none score 0%." if key not in('coast','landb') else ""),SRC,total=100,deck="World",structure="poll",minn=6):
            ZERO[q]=[n for n,v in vals.items() if v<0.5]
print(len(B.Q));print(B.commit({},'2026-12-21m'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in ZERO:
        q.update(sub='Geography',diff='easy',style='A',sample='n/a (records or official statistics)',broad=True)
        for i in q['items']:i['p']=round(i['v'],1)
        q['items']+=[{'n':n,'v':0,'p':0} for n in ZERO[q['q']]];q.pop('q_orig',None)
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
for q in b['questions']:
    if q['q'] in ZERO and not any(r in q['q'] for r in ['European','African','Asian','Americas']):print(q['q'],len(q['items']),[(i['n'],i['p']) for i in q['items'] if 8.5<=i['p']<=11.5][:4])
print(sum(1 for q in ZERO))
