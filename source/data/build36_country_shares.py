import json,csv
from qlib import Builder
cm=json.load(open('/tmp/d2/countries.json'))
NAME={x['cca2']:x['name']['common'] for x in cm}; C3={x['cca3']:x['cca2'] for x in cm}; REG={x['cca2']:x.get('region') for x in cm}
UN={x['cca2'] for x in cm if x.get('unMember') or x['cca2'] in ('PS','VA','XK','TW')}
LOOK={}
for x in cm:
    for n in [x['name']['common'],x['name']['official']]+x.get('altSpellings',[]):LOOK[n.lower()]=x['cca2']
LOOK.update({'democratic republic of congo':'CD','congo':'CG','cote d\'ivoire':'CI','czechia':'CZ','micronesia (country)':'FM','timor':'TL','cape verde':'CV','eswatini':'SZ','turkey':'TR','united states':'US','united kingdom':'GB','russia':'RU','south korea':'KR','north korea':'KP','laos':'LA','vietnam':'VN','syria':'SY','iran':'IR','bolivia':'BO','venezuela':'VE','tanzania':'TZ','moldova':'MD','brunei':'BN','palestine':'PS','kosovo':'XK','macao':'MO','hong kong':'HK'})
AN={'World':'a country’s','Europe':'a European country’s','Africa':'an African country’s','Asia':'an Asian country’s','Americas':'an American country’s'}
def qtext(thing,reg,what): 
    if reg=='Americas':return f"{thing}’s share of a country’s {what} in the Americas"
    return f"{thing}’s share of {AN[reg]} {what}"
ZERO={};B=Builder('v4_country_shares_2026-12-21')
# electricity
e=[r for r in csv.DictReader(open('/tmp/energy/owid-energy-data.csv')) if r['iso_code'] in C3 and C3[r['iso_code']] in UN]
latest={}
for r in e:
    if r['coal_share_elec']!='' and r['gas_share_elec']!='':
        k=C3[r['iso_code']]
        if int(r['year'])<=2024 and (k not in latest or int(r['year'])>int(latest[k]['year'])):latest[k]=r
latest={k:v for k,v in latest.items() if int(v['year'])>=2022}
yrs=sorted({v['year'] for v in latest.values()})
ESRC=[("Our World in Data energy dataset (Ember and Energy Institute)","https://github.com/owid/energy-data")]
for src,label in [('wind','Wind'),('solar','Solar'),('nuclear','Nuclear'),('hydro','Hydro'),('coal','Coal'),('gas','Gas'),('oil','Oil')]:
    for reg in ['World','Europe','Africa','Asia','Americas']:
        codes=[k for k in latest if reg=='World' or REG[k]==reg]
        vals={NAME[k]:float(latest[k][src+'_share_elec'] or 0) for k in codes}
        it={n:round(v,1) for n,v in vals.items() if v>=0.5}
        if len(it)<6 or len(codes)<15:continue
        q=qtext(label,reg,'electricity')
        if B.add(q,"Science & nature","country",it,f"{yrs[0]}–{yrs[-1]}",f"Share of electricity generated, latest year available ({yrs[-1]} for most). Countries with none score 0%.",ESRC,total=100,deck="World",structure="poll",minn=6):
            ZERO[q]=[NAME[k] for k in codes if vals[NAME[k]]<0.5]
# forest
f=[r for r in csv.DictReader(open('/tmp/owidds/datasets/Forest land, deforestation and change (FAO, 2020)/Forest land, deforestation and change (FAO, 2020).csv')) if r['Year']=='2020' and r['Forest cover']!='']
FC={}
for r in f:
    k=LOOK.get(r['Entity'].lower())
    if k in UN:FC[k]=float(r['Forest cover'])
print('forest',len(FC),'elec',len(latest),yrs)
FSRC=[("UN FAO Forest Resources Assessment 2020, via Our World in Data","https://github.com/owid/owid-datasets")]
for reg in ['World','Europe','Africa','Asia','Americas']:
    codes=[k for k in FC if reg=='World' or REG[k]==reg]
    it={NAME[k]:round(FC[k],1) for k in codes if FC[k]>=0.5}
    q=qtext('Forest',reg,'land')
    if B.add(q,"Science & nature","country",it,"2020","Share of land area covered by forest. Countries with almost none score 0%.",FSRC,total=100,deck="World",structure="poll",minn=6):
        ZERO[q]=[NAME[k] for k in codes if FC[k]<0.5]
print(B.commit({},'2026-12-21l'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in ZERO:
        q.update(sub='Geography',diff='easy',style='A',sample='n/a (records or official statistics)',broad=True)
        for i in q['items']:i['p']=round(i['v'],1)
        q['items']+=[{'n':n,'v':0,'p':0} for n in ZERO[q['q']]]
        q.pop('q_orig',None)
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
for q in b['questions']:
    if q['q'] in ZERO:print(q['q'],len(q['items']),sum(1 for i in q['items'] if 7<=i['p']<=13),[(i['n'],i['p']) for i in q['items'] if 8<=i['p']<=12][:4])
