import sys,re,collections;sys.path.insert(0,'/home/claude/data')
from fbload import *;from qlib import Builder;from fixnew import fix
D=load2();B=Builder('v4_fb55');FB=[("CIA World Factbook (public domain), via factbook/factbook.json",'https://github.com/factbook/factbook.json')]
SOV=set(json.load(open('/tmp/g2/countries.json')) and [x['name']['common'] for x in json.load(open('/tmp/g2/countries.json')) if x.get('unMember')])
SOV|={'DR Congo','Republic of the Congo','Ivory Coast',"Côte d'Ivoire",'Czechia','Turkey','Myanmar','South Korea','North Korea','The Gambia','The Bahamas','Cape Verde','Vatican City','Micronesia','Taiwan','Kosovo'}
def pct(t):
    if not t:return None
    m=re.search(r'(\d+(?:\.\d+)?)%',t);return float(m.group(1)) if m else None
def RATE(q,cat,f,note,inv=False,sov=True,lo=0):
    it={}
    for n,d in D.items():
        if sov and n not in SOV:continue
        v=f(d)
        if v is None:continue
        if inv:v=round(100-v,2)
        if v>=lo:it[n]=v
    B.Q.append(dict(q=q,cat=cat,pool='country',items=it,total=100.0,asOf='2020s',note=note,src=FB,deck='World',structure='poll',w=1));return it
def PART(q,cat,f,note,n=14,asOf='2020s',pool='country'):
    s={k:f(d) for k,d in D.items() if k in SOV}
    s={k:v for k,v in s.items() if v}
    tot=sum(s.values());top=dict(sorted(s.items(),key=lambda x:-x[1])[:n])
    B.add(q,cat,pool,top,asOf,note,FB,total=tot)
P='People and Society'
RATE("Arable land’s share of a country’s land",'Places & flags',lambda d:pct(first(d,'Geography','Land use','agricultural land: arable land')),"Land that’s ploughed for crops. Bangladesh is about 60% arable; Egypt under 3%.")
def cap(d):
    t=first(d,P,'Major urban areas - population');pop=num(first(d,P,'Population'))
    if not t or not pop:return None
    m=re.search(r'(\d[\d.,]*)\s*(million|thousand)?\s+([^,(]+?)\s*\(capital\)',t)
    if not m:return None
    v=float(m.group(1).replace(',',''))*({'million':1e6,'thousand':1e3}.get(m.group(2),1))
    return round(v/pop*100,2) if v<pop else None
RATE("The capital city’s share of a country’s population",'Places & flags',cap,"People in the capital’s whole urban area, as a share of the country’s population. Paris is about 17% of France; Delhi under 3% of India.")
PART("A country’s share of the world’s coastline",'Places & flags',lambda d:num(first(d,'Geography','Coastline')),"Coastline lengths from the CIA World Factbook. Canada’s islands give it by far the longest.")
PART("A country’s share of the land borders of the 14 most-bordered countries",'Places & flags',lambda d:num(first(d,'Geography','Land boundaries','total')),"Total land border length, among the 14 countries with the longest.",asOf='2024')
B.Q[-1]['total']=sum(B.Q[-1]['items'].values())
for c in ['Germany','France','China','Russia','Brazil','Austria','Turkey','DR Congo','Hungary','Tanzania']:
    t=first(D[c],'Geography','Land boundaries','border countries')
    if not t:continue
    it={}
    for part in t.split(';'):
        m=re.match(r'\s*(.+?)\s+([\d,.]+)\s*km',part)
        if m:it[re.sub(r'\s*\(.*?\)','',m.group(1)).strip()]=float(m.group(2).replace(',',''))
    lab=c if c not in('DR Congo',) else 'the DR Congo'
    B.add(f"A neighbour’s share of {lab}’s land border",'Places & flags','country',it,'2024',f"Length of {lab}’s land border shared with each neighbour.",FB,minn=6)
MON=['January','February','March','April','May','June','July','August','September','October','November','December']
mc=collections.Counter()
for n,d in D.items():
    if n not in SOV:continue
    t=first(d,'Government','National holiday') or ''
    m=re.search(r'\b(\d{1,2})\s+('+'|'.join(MON)+r')\b',t) or re.search(r'\b('+'|'.join(MON)+r')\b',t)
    if m:mc[[x for x in m.groups() if x in MON][0]]+=1
B.add("A month’s share of the world’s national days",'History & people','month',dict(mc),'2024',"Each country’s main national day (independence days, founding days and the like), by month.",FB,minn=7)
def rel(pat):
    def f(d):
        t=html.unescape(first(d,P,'Religions') or '')
        m=re.search(pat+r'[^%;,]*?(\d+(?:\.\d+)?)%',t,re.I);return float(m.group(1)) if m else None
    return f
RATE("Muslims’ share of a country’s population",'History & people',rel(r'\b(?:Muslim|Islam)'),"Latest census or survey figure in the CIA World Factbook.")
RATE("Roman Catholics’ share of a country’s population",'History & people',rel(r'\bRoman Catholic'),"Latest census or survey figure in the CIA World Factbook.")
RATE("Non-religious people’s share of a country’s population",'History & people',rel(r'\b(?:none|no religion|unaffiliated|non-religious|atheist)'),"People saying they have no religion, in the latest census or survey in the CIA World Factbook.")
RATE("Buddhists’ share of a country’s population",'History & people',rel(r'\bBuddhis'),"Latest census or survey figure in the CIA World Factbook.")
RATE("Hindus’ share of a country’s population",'History & people',rel(r'\bHindu'),"Latest census or survey figure in the CIA World Factbook.")
RATE("Obese adults’ share of a country’s adults",'Science & nature',lambda d:pct(first(d,P,'Obesity - adult prevalence rate')),"Adults with a BMI of 30 or more (WHO estimates, mostly 2016).")
RATE("Smokers’ share of a country’s adults",'Home & habits',lambda d:pct(first(d,P,'Tobacco use','total')),"Adults who use tobacco (WHO estimates).")
RATE("Health spending’s share of a country’s economy",'Money & work',lambda d:pct(first(d,P,'Health expenditure','Health expenditure (as % of GDP)')),"Total health spending as a share of GDP.")
RATE("Education spending’s share of a country’s economy",'Money & work',lambda d:pct(first(d,P,'Education expenditure')),"Public education spending as a share of GDP.")
RATE("Military spending’s share of a country’s economy",'Money & work',lambda d:pct(first(d,'Military and Security','Military expenditures')),"Defence spending as a share of GDP, latest year.")
RATE("People without electricity’s share of a country’s population",'Science & nature',lambda d:pct(first(d,'Energy','Electricity access','total electrification')),"Share of people with no electricity at home.",inv=True)
RATE("Recycling’s share of a country’s rubbish",'Science & nature',lambda d:pct(first(d,'Environment','Waste and recycling','percent of municipal solid waste recycled')),"Share of household and municipal waste that’s recycled.")
PART("A country’s share of the world’s household rubbish",'Science & nature',lambda d:num(first(d,'Environment','Waste and recycling','municipal solid waste generated annually')),"Municipal solid waste generated each year, tonnes.")
PART("A country’s share of the world’s fresh water",'Science & nature',lambda d:num(first(d,'Environment','Total renewable water resources')),"Total renewable fresh water resources each year.")
PART("A country’s share of the world’s railway track",'Travel & transport',lambda d:num(first(d,'Transportation','Railways','total')),"Total railway track length.")
PART("A country’s share of the world’s merchant ships",'Travel & transport',lambda d:num(first(d,'Transportation','Merchant marine','total')),"Ships registered under each country’s flag. Panama and Liberia rent out their flags to shipowners from everywhere.")
PART("A country’s share of the world’s landlines",'Tech & brands',lambda d:num(first(d,'Communications','Telephones - fixed lines','total subscriptions')),"Fixed telephone lines in use.")
PART("A country’s share of the world’s workers",'Money & work',lambda d:num(first(d,'Economy','Labor force')),"Each country’s labour force: everyone working or looking for work.")
cities={}
for n,d in D.items():
    t=first(d,P,'Major urban areas - population') or ''
    for m in re.finditer(r'(\d[\d.,]*)\s*(million|thousand)?\s+([A-Z][^,(]+?)(?:\s*\(capital\))?(?=,|\s*\(\d{4}\)|$)',t):
        v=float(m.group(1).replace(',',''))*({'million':1e6,'thousand':1e3}.get(m.group(2),1));nmc=m.group(3).strip().title()
        if v>5e6:cities[nmc]=v
top=dict(sorted(cities.items(),key=lambda x:-x[1])[:20])
B.add("A city’s share of the people in the world’s 20 biggest cities",'Places & flags','city',top,'2023',"Whole urban areas, as listed in the CIA World Factbook. Tokyo, Delhi and Shanghai lead.",FB,total=sum(top.values()))
for q in B.Q:
    it=q['items'];print(len(it),q['q'][:70],sorted(it.items(),key=lambda x:abs(x[1]/q['total']*100-10))[:3] if it else '')
json.dump(B.Q,open('/tmp/b55.json','w'),ensure_ascii=False)
