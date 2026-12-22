import pandas as pd, numpy as np, json
from qlib import Builder, ttu
import build22_bulk as b22, build23_bulk as b23, build25_bulk as b25
B=Builder('v3_bulk_2026d'); D='/tmp/d2/'
w=b25.w; F1S=b22.F1S
for dcd in range(1950,2020,10):
    g=w[(w.year>=dcd)&(w.year<dcd+10)]
    B.add(f"A driver’s share of F1 race wins in the {dcd}s","Sport","F1 driver",dict(g.nm.value_counts().head(12)),f"{dcd}s","Top 12 drivers; the rest count in the total.",F1S,total=len(g))
ra=pd.read_csv('/tmp/tt/2021-09-07/races.csv'); ci=pd.read_csv('/tmp/tt/2021-09-07/circuits.csv'); x=ra[ra.year<=2020].merge(ci,on='circuitId')
B.add("A country’s share of all the F1 grands prix ever held","Sport","country",dict(x.country.value_counts().head(14)),"1950–2020","By circuit country.",F1S,total=len(x))
pole=b25.pole.merge(pd.read_csv('/tmp/tt/2021-09-07/constructors.csv'),on='constructorId')
B.add("A team’s share of all F1 pole positions","Sport","F1 team",dict(pole.name.value_counts().head(14)),"1950–2020","Top 14 teams.",F1S,total=len(pole))
os_=b25.os_; OSC=b23.OSC
win=os_[os_.W&os_.Film.notna()]
for cy in range(2012,2026):
    g=win[win.cy==cy].Film.value_counts()
    B.add(f"A film’s share of the Oscars handed out at the {cy} ceremony","Film & TV","film",dict(g),str(cy),"Competitive categories, films only.",OSC)
pop=b22.pop
for gname,codes in b22.G.items():
    if gname not in b22.POLIT: continue
    for y in [1965,1980,2000,2010]:
        it=b22.series(pop,codes.split(),y)
        if len(it)>=0.9*len(codes.split()): B.add(f"A country’s share of the population of {gname} in {y}","People & society","country",it,str(y),"Today’s members, counted back in time.",b22.WB,deck="World")
for y in [1965,1975,1985,1995,2000,2005,2015,2020]:
    g=pop[(pop.Year==y)&pop['Country Name'].isin(b22.REG)]
    B.add(f"A region’s share of the world’s population in {y}","People & society","world region",{b22.REG[a]:v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank regions.",b22.WB,deck="World")
cc=b23.cc
for y in [1970,1990,2010,2020]:
    g=pop[(pop.Year==y)&(pop['Country Code'].isin(set(cc.iso_code)))].sort_values('Value').tail(15); wv=pop[(pop.Year==y)&(pop['Country Name']=='World')].Value.iloc[0]
    B.add(f"A country’s share of the world’s population in {y}","People & society","country",{b22.NM.get(a,a):v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank; top 15.",b22.WB,total=wv,deck="World")
mj=pd.read_csv(D+'majors.csv'); S538=[("FiveThirtyEight data","https://github.com/fivethirtyeight/data/tree/master/college-majors")]
for col,lab in [('Women','women'),('Men','men')]:
    B.add(f"A subject area’s share of recent US college graduates who are {lab}","People & society","subject area",dict(mj.groupby('Major_category')[col].sum().sort_values().tail(14)),"2010–2012","American Community Survey.",S538,total=mj[col].sum())
md=b23.md; MDS=b23.MDS; EXC=b23.EXC
for y in [1900,1929,1960,1980,2000]:
    for col,lab in [('GDP','world economy'),('Population','world’s population')]:
        g=md[(md.Year==y)&~md.Entity.str.contains(EXC)].dropna(subset=[col]).set_index('Entity')[col].sort_values()
        wt=md[(md.Year==y)&(md.Entity=='World')][col]
        B.add(f"A country’s share of the {lab} in {y}","History & politics","country",dict(g.tail(14)),str(y),"Maddison estimates; top 14.",MDS,total=wt.iloc[0] if len(wt) and wt.notna().iloc[0] else g.sum(),deck="World")
LAT=['Argentina','Brazil','Chile','Colombia','Mexico','Peru','Uruguay','Venezuela','Cuba','Ecuador','Bolivia']
ASI=['China','India','Japan','Indonesia','South Korea','Philippines','Thailand','Turkey','Iran','Pakistan','Bangladesh','Vietnam','Malaysia','Sri Lanka','Myanmar']
for grp,mem in [('Latin America',LAT),('Asia',ASI),('Europe',b23.EU)]:
    for y in [1820,1900,1929,1960,1980,2000]:
        for col,lab in [('GDP','economy'),('Population','population')]:
            if grp=='Europe' and ((col=='GDP' and y in (1870,1913,1950,1973)) or (col=='Population' and y in (1820,1900,1938,1990))): continue
            g=md[(md.Year==y)&md.Entity.isin(mem)].dropna(subset=[col]).set_index('Entity')[col]
            if len(g)<7: continue
            B.add(f"A country’s share of {grp}’s {lab} in {y} ({len(g)} countries)","History & politics","country",dict(g),str(y),f"Maddison estimates for {len(g)} countries.",MDS,deck="World")
co=b23.co
for y in [1875,1900,1925,1950,1975,2000]:
    g=co[(co.year==y)&co.iso_code.isin(set(cc.iso_code))].set_index('country').population.dropna().sort_values()
    wv=co[(co.country=='World')&(co.year==y)].population
    if y in (1900,1950): continue
    B.add(f"A country’s share of the world’s people in {y}","History & politics","country",dict(g.tail(14)),str(y),"Our World in Data population estimates; top 14.",b23.COS,total=wv.iloc[0] if len(wv) else g.sum(),deck="World")
e=b22.e; uk=e[e.country=='United Kingdom']
SRC={'Coal':'coal','Gas':'gas','Oil':'oil','Nuclear':'nuclear','Hydro':'hydro','Wind':'wind','Solar':'solar','Bioenergy':'biofuel','Other renewables':'other_renewables'}
for y in range(1965,2026,2):
    r=uk[uk.year==y]
    if not len(r): continue
    r=r.iloc[0]; m={k:r.get(v+'_share_energy',0) for k,v in SRC.items() if pd.notna(r.get(v+'_share_energy',np.nan))}
    if 'Other renewables' in m and 'Bioenergy' in m: m['Other renewables']=max(0,m['Other renewables']-m['Bioenergy'])
    B.add(f"An energy source’s share of all the energy the UK used in {y}","UK","energy source",m,str(y),"Primary energy (not just electricity).",b22.ES)
if __name__=='__main__':
    import collections; print(len(B.Q), collections.Counter(q['cat'] for q in B.Q))
    print(B.commit({},'2026-12-data-12'))
