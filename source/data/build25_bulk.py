import pandas as pd, numpy as np, json, re
from qlib import Builder, ttu
import build22_bulk as b22, build23_bulk as b23
B=Builder('v3_bulk_2026c'); D='/tmp/d2/'; TT='/tmp/tt/'
# Books: more Goodreads authors
gb=b23.gb; used=set(b23.AU)
cand=gb.groupby('a1').agg(n=('t','nunique'),r=('ratings_count','sum')).query('n>=8').sort_values('r',ascending=False)
k=0
for a in cand.index:
    if a in used or k>=50: continue
    g=gb[gb.a1==a].sort_values('ratings_count',ascending=False).drop_duplicates('t').head(12)
    if B.add(f"A book’s share of the Goodreads ratings for {a}’s {len(g)} most-rated books","Books","book",dict(zip(g.t,g.ratings_count)),"2017","Goodreads ratings counts from the 10,000 most-rated books.",b23.GBS): k+=1
# Film: Oscars per ceremony & per decade nominations
os_=b23.os_; OSC=b23.OSC; os_['yr']=os_.Year.astype(str).str[-4:].str.extract(r'(\d{4})')[0].astype(float)
os_['cy']=os_.Ceremony.astype(int)+1928
nomf=os_[os_.Film.notna()]
for cy in range(2000,2026):
    g=nomf[nomf.cy==cy].Film.value_counts().head(10)
    B.add(f"A film’s share of the Oscar nominations of the ten most-nominated films at the {cy} ceremony","Film & TV","film",dict(g),str(cy),"Competitive categories.",OSC)
act=os_[os_.Class.eq('Acting')]
for dcd in range(1930,2030,10):
    g=act[(act.cy>=dcd)&(act.cy<dcd+10)].Name.value_counts().head(12)
    B.add(f"An actor’s share of the acting nominations of the {dcd}s’ most-nominated actors","Film & TV","actor",dict(g),f"{dcd}s","Lead and supporting, by ceremony year.",OSC)
mp=pd.read_csv(TT+'2018-10-23/movie_profit.csv'); mp['y']=pd.to_datetime(mp.release_date,format='%m/%d/%Y',errors='coerce').dt.year
for dcd in [1970,1980,1990,2000,2010]:
    g=mp[(mp.y>=dcd)&(mp.y<dcd+10)].sort_values('worldwide_gross').tail(10)
    B.add(f"A film’s share of the worldwide takings of the {dcd}s’ ten biggest films (in this dataset)","Film & TV","film",dict(zip(g.movie,g.worldwide_gross)),f"{dcd}s","Films with a known budget; not inflation-adjusted.",b22.MPS)
sl=pd.read_csv(TT+'2025-02-04/simpsons_script_lines.csv',low_memory=False)
B.add("A location’s share of the lines spoken in The Simpsons","Film & TV","location",dict(sl.raw_location_text.value_counts().head(14)),"Seasons 21–27","Lines spoken in the episodes in the dataset.",[("The Simpsons scripts via TidyTuesday",ttu('2025-02-04'))],total=len(sl))
# Sport: F1 aggregates, TdF stages, ultra, marathon by gender, constructors more years
R='/tmp/tt/2021-09-07/'; res=pd.read_csv(R+'results.csv'); dr=pd.read_csv(R+'drivers.csv'); co=pd.read_csv(R+'constructors.csv'); ra=pd.read_csv(R+'races.csv')
w=res[res.positionOrder==1].merge(dr,on='driverId').merge(co,on='constructorId',suffixes=('','_c')).merge(ra[['raceId','year']],on='raceId'); w=w[w.year<=2020]; w['nm']=w.forename+' '+w.surname
F1S=b22.F1S
B.add("A driver’s share of all F1 race wins by the 15 winningest drivers","Sport","F1 driver",dict(w.nm.value_counts().head(15)),"1950–2020","Grand prix wins.",F1S)
B.add("A team’s share of all F1 race wins","Sport","F1 team",dict(w.name.value_counts().head(14)),"1950–2020","Top 14 teams; the rest count in the total.",F1S,total=len(w))
B.add("A nationality’s share of all F1 race wins","Sport","nationality",dict(w.nationality.value_counts().head(14)),"1950–2020","By driver nationality.",F1S,total=len(w))
pole=res.merge(ra[['raceId','year']],on='raceId'); pole=pole[(pole.grid==1)&(pole.year<=2020)].merge(dr,on='driverId'); pole['nm']=pole.forename+' '+pole.surname
B.add("A driver’s share of the pole positions of the 15 drivers with the most poles","Sport","F1 driver",dict(pole.nm.value_counts().head(15)),"1950–2020","Starting first on the grid.",F1S)
for dcd in range(1950,2020,10):
    g=w[(w.year>=dcd)&(w.year<dcd+10)]
    B.add(f"A team’s share of F1 race wins in the {dcd}s","Sport","F1 team",dict(g.name.value_counts()),f"{dcd}s","Grand prix wins.",F1S)
cs=b22.xc
for y,g in cs.groupby('year'):
    if y%5==0 or y<1980 or y>2020: continue
    g=g.sort_values('points',ascending=False).head(10)
    B.add(f"A team’s share of the constructors’ points in the {y} F1 season","Sport","F1 team",dict(zip(g.name,g.points)),str(y),"Final constructors’ standings.",F1S)
st=pd.read_csv(TT+'2020-04-07/tdf_stages.csv'); st['y']=pd.to_datetime(st.Date).dt.year; TDS=[("Tour de France stages via TidyTuesday",ttu('2020-04-07'))]
B.add("A country’s share of all Tour de France stage wins","Sport","country",dict(st.Winner_Country.value_counts().head(14)),"1903–2017","By rider nationality (IOC codes).",TDS,total=len(st))
ur=pd.read_csv(TT+'2021-10-26/ultra_rankings.csv')
B.add("A country’s share of finishes in the world’s big ultra-trail races","Sport","country",dict(ur.nationality.value_counts().head(14)),"2012–2021","ITRA results; country codes.",[("ITRA via TidyTuesday",ttu('2021-10-26'))],total=len(ur))
lm=pd.read_csv(TT+'2023-04-25/winners.csv',encoding='latin-1')
for cat in lm.Category.unique():
    g=lm[lm.Category==cat]; B.add(f"A country’s share of London Marathon {cat.lower()} wins","Sport","country",dict(g.Nationality.value_counts()),"1981–2022","London Marathon winners.",[("London Marathon via TidyTuesday",ttu('2023-04-25'))])
# Money: GDP years 1985/2015
for gname,codes in b22.G.items():
    codes=codes.split()
    for y in [1985,1995,2015]:
        it=b22.series(b22.gdp,codes,y)
        if len(it)<0.9*len(codes): continue
        B.add(f"A country’s share of the GDP of {gname} in {y}","Money & business","country",it,str(y),"Current US dollars.",b22.WBG,deck="World")
for y in [1990,2010,2020]:
    g=b22.gdp[(b22.gdp.Year==y)&b22.gdp['Country Name'].isin(b22.REG)]
    B.add(f"A region’s share of the world’s GDP in {y}","Money & business","world region",{b22.REG[a]:v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank regions.",b22.WBG,deck="World")
# People
for gname,codes in b22.G.items():
    if gname not in b22.POLIT: continue
    for y in [1985,1995,2015]:
        it=b22.series(b22.pop,codes.split(),y)
        if len(it)>=0.9*len(codes.split()): B.add(f"A country’s share of the population of {gname} in {y}","People & society","country",it,str(y),"Today’s members, counted back in time.",b22.WB,deck="World")
for y in [1970,1990,2010]:
    g=b22.pop[(b22.pop.Year==y)&b22.pop['Country Name'].isin(b22.REG)]
    B.add(f"A region’s share of the world’s population in {y}","People & society","world region",{b22.REG[a]:v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank regions.",b22.WB,deck="World")
bi=pd.read_csv(D+'births.csv'); S538=lambda p:[("FiveThirtyEight data",f"https://github.com/fivethirtyeight/data/tree/master/{p}")]
DW={1:'Monday',2:'Tuesday',3:'Wednesday',4:'Thursday',5:'Friday',6:'Saturday',7:'Sunday'}
B.add("A day of the week’s share of all US births","People & society","day",{DW[k]:v for k,v in bi.groupby('day_of_week').births.sum().items()},"2000–2014","Social Security Administration data.",S538('births'))
MN=['January','February','March','April','May','June','July','August','September','October','November','December']
B.add("A month’s share of all US births","People & society","month",{MN[k-1]:v for k,v in bi.groupby('month').births.sum().items()},"2000–2014","SSA data.",S538('births'))
sn=pd.read_csv(D+'surnames.csv').head(15)
B.add("A surname’s share of the people with America’s 15 commonest surnames","People & society","surname",{n.title():c for n,c in zip(sn.name,sn['count'])},"2010 census","US Census Bureau.",S538('most-common-name'))
mj=pd.read_csv(D+'majors.csv')
B.add("A subject area’s share of recent US college graduates","People & society","subject area",dict(mj.groupby('Major_category').Total.sum().sort_values().tail(14)),"2010–2012","American Community Survey.",S538('college-majors'),total=mj.Total.sum())
pt=pd.read_csv(D+'pets.csv'); PS=[("Seattle pet licences via TidyTuesday",ttu('2019-03-26'))]
for sp_,lab in [('Dog','dogs'),('Cat','cats')]:
    g=pt[pt.species==sp_].animals_name.dropna().str.strip().str.title().value_counts().head(12)
    B.add(f"A name’s share of Seattle’s {lab} with the 12 commonest {sp_.lower()} names","People & society","pet name",dict(g),"2015–2018","Licensed pets in Seattle.",PS)
g=pt[pt.species=='Dog'].primary_breed.value_counts().head(14)
B.add("A breed’s share of Seattle’s licensed dogs","People & society","dog breed",dict(g),"2015–2018","Primary breed; top 14.",PS,total=(pt.species=='Dog').sum())
er=b23.er
for y,g in er.groupby(er.academic_year):
    s=g.groupby('receiving_country_code').participants.sum().sort_values().tail(14)
    B.add(f"A country’s share of Erasmus+ trips by host country in {y}","People & society","country",{b23.EN.get(k,k):v for k,v in s.items()},str(y),"Erasmus+ mobility; top 14.",b23.ES,total=g.participants.sum(),deck="World")
# History
md=b23.md; MDS=b23.MDS; EXC=b23.EXC
for y in [1500,1600,1700,1870,1938,1973]:
    for col,lab in [('GDP','world economy'),('Population','world’s population')]:
        g=md[(md.Year==y)&~md.Entity.str.contains(EXC)].dropna(subset=[col]).set_index('Entity')[col].sort_values()
        if len(g)<7: continue
        wt=md[(md.Year==y)&(md.Entity=='World')][col]
        B.add(f"A country’s share of the {lab} in {y}","History & politics","country",dict(g.tail(14)),str(y),"Maddison estimates; top 14.",MDS,total=wt.iloc[0] if len(wt) and wt.notna().iloc[0] else g.sum(),deck="World")
for y in [1820,1900,1938,1990]:
    g=md[(md.Year==y)&md.Entity.isin(b23.EU)].dropna(subset=['Population']).set_index('Entity').Population
    B.add(f"A country’s share of Europe’s population in {y} (20 countries)","History & politics","country",dict(g),str(y),"Maddison estimates for 20 European countries.",MDS,deck="World")
la=pd.read_csv(TT+'2019-01-15/launches.csv'); la['dec']=la.launch_year//10*10
for dcd,g in la.groupby('dec'):
    B.add(f"A country’s share of orbital rocket launches in the {dcd}s","History & politics","country",{b22.SC.get(k,k) if hasattr(b22,'SC') else k:v for k,v in g.state_code.value_counts().items()},f"{dcd}s","Including failures.",[("JSR Launch Vehicle Database via TidyTuesday",ttu('2019-01-15'))])
asn=pd.read_csv(D+'astronauts.csv'); AS=[("Astronaut database (Stavnichuk & Corlett) via TidyTuesday",ttu('2020-07-14'))]
a1=asn.drop_duplicates('name')
B.add("A nationality’s share of everyone who has been to space","History & politics","nationality",dict(a1.nationality.value_counts().head(14)),"1961–2019","People, not flights.",AS,total=len(a1))
B.add("An astronaut’s share of the hours spent in space by the 14 most travelled astronauts","History & politics","astronaut",dict(a1.set_index('name').total_hrs_sum.sort_values().tail(14)),"1961–2019","Total mission hours.",AS)
for dcd in [1960,1970,1980,1990,2000,2010]:
    g=asn[(asn.year_of_mission>=dcd)&(asn.year_of_mission<dcd+10)]
    B.add(f"A nationality’s share of the people sent into space in the {dcd}s","History & politics","nationality",dict(g.drop_duplicates('name').nationality.value_counts()),f"{dcd}s","Each person counted once per decade.",AS)
co2=b23.co; cc=b23.cc
for y in [1850,1925,1970]:
    g=cc[cc.year==y].set_index('country').co2.dropna().sort_values().tail(14); tot=co2[(co2.country=='World')&(co2.year==y)].co2.iloc[0]
    B.add(f"A country’s share of the world’s CO₂ emissions in {y}","History & politics","country",dict(g),str(y),"Fossil fuels and industry; top 14.",b23.COS,total=tot,deck="World")
# Science: energy shares within Europe/Asia
e=b22.e; ecc=e[e.iso_code.notna()&(e.iso_code.str.len()==3)]
cm=json.load(open(D+'countries.json')); RG={x['cca3']:x.get('region') for x in cm}
for cont in ['Europe','Asia','Africa','Americas']:
    for fuel in ['solar','wind','nuclear','hydro']:
        g=ecc[(ecc.year==2024)&ecc.iso_code.map(RG).eq(cont)].set_index('country')[fuel+'_electricity'].dropna().sort_values()
        B.add(f"A country’s share of {cont if cont!='Americas' else 'the Americas'}’s {fuel} power","Science & nature","country",dict(g.tail(14)),"2024","Electricity generated; top 14.",b22.ES,total=g.sum(),deck="World")
if __name__=='__main__':
    import collections; print(len(B.Q), collections.Counter(q['cat'] for q in B.Q))
    print(B.commit({},'2026-12-data-11'))
