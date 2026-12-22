import pandas as pd, numpy as np
from qlib import Builder, ttu
import build22_bulk as b22, build23_bulk as b23, build26_bulk as b26
B=Builder('v3_bulk_2026e'); D='/tmp/d2/'
nb=pd.read_csv(D+'nobel.csv'); NS=[("Nobel Prize winners (Kaggle/nobelprize.org) via TidyTuesday",ttu('2019-05-14'))]
nb['bc']=nb.birth_country.fillna('').str.replace(r'.*\((.*)\)$',r'\1',regex=True).replace({'United States of America':'United States','United Kingdom':'United Kingdom','Russia':'Russia','Scotland':'United Kingdom','Northern Ireland':'United Kingdom'})
ind=nb[nb.laureate_type=='Individual'].drop_duplicates(['prize_year','category','full_name'])
for cat in ind.category.unique():
    g=ind[ind.category==cat]; B.add(f"A birth country’s share of Nobel Prize winners in {cat}","History & politics","birth country",dict(g.bc[g.bc!=''].value_counts().head(14)),"1901–2016","By country of birth (today’s borders); top 14.",NS,total=len(g))
ind['dec']=ind.prize_year//10*10
for dcd,g in ind.groupby('dec'):
    if dcd<1900: continue
    B.add(f"A birth country’s share of the Nobel Prizes won in the {dcd}s","History & politics","birth country",dict(g.bc[g.bc!=''].value_counts().head(12)),f"{dcd}s","All categories; by country of birth.",NS,total=len(g))
B.add("A university’s share of the Nobel Prizes won by the 15 most-decorated institutions","History & politics","university",dict(nb.organization_name.dropna().value_counts().head(15)),"1901–2016","Affiliation at the time of the prize.",NS)
B.add("A category’s share of all Nobel Prizes awarded to individuals","History & politics","category",dict(ind.category.value_counts()),"1901–2016","Peace prizes to organisations excluded.",NS,minn=6)
nk=pd.read_csv(D+'nuke.csv'); NKS=[("SIPRI nuclear explosions via TidyTuesday",ttu('2019-08-20'))]
B.add("A test site’s share of all nuclear explosions","History & politics","test site",dict(nk.region.str.title().value_counts().head(14)),"1945–1998","SIPRI data; top 14 sites.",NKS,total=len(nk))
B.add("A decade’s share of all nuclear explosions","History & politics","decade",{f"{k}s":v for k,v in (nk.year//10*10).value_counts().items()},"1945–1998","SIPRI data.",NKS,minn=6)
md=b23.md; MDS=b23.MDS; EXC=b23.EXC
for y in [1990,2010,2018]:
    for col,lab in [('GDP','world economy'),('Population','world’s population')]:
        g=md[(md.Year==y)&~md.Entity.str.contains(EXC)].dropna(subset=[col]).set_index('Entity')[col].sort_values()
        wt=md[(md.Year==y)&(md.Entity=='World')][col]
        B.add(f"A country’s share of the {lab} in {y} (Maddison)","History & politics","country",dict(g.tail(14)),str(y),"Maddison estimates; top 14.",MDS,total=wt.iloc[0] if len(wt) and wt.notna().iloc[0] else g.sum(),deck="World")
AFR=['Egypt','Nigeria','South Africa','Ethiopia','Kenya','Morocco','Algeria','Ghana','Tanzania','Sudan','Uganda','Tunisia','Cameroon','Zimbabwe']
MEA=['Turkey','Iran','Iraq','Saudi Arabia','Syria','Israel','Jordan','Lebanon','Kuwait','Yemen','Oman']
for grp,mem in [('Africa',AFR),('the Middle East',MEA),('Latin America',b26.LAT),('Asia',b26.ASI)]:
    for y in [1913,1950,1973,1990,2010,2018]:
        for col,lab in [('GDP','economy'),('Population','population')]:
            q=f"A country’s share of {grp}’s {lab} in {y}"
            g=md[(md.Year==y)&md.Entity.isin(mem)].dropna(subset=[col]).set_index('Entity')[col]
            if len(g)<7: continue
            B.add(q+f" ({len(g)} countries)","History & politics","country",dict(g),str(y),f"Maddison estimates for {len(g)} countries.",MDS,deck="World")
for gname,codes in b22.G.items():
    if gname not in b22.POLIT: continue
    it=b22.series(b22.pop,codes.split(),1970)
    if len(it)>=0.9*len(codes.split()): B.add(f"A country’s share of the population of {gname} in 1970","People & society","country",it,"1970","Today’s members, counted back in time.",b22.WB,deck="World")
if __name__=='__main__':
    import collections; print(len(B.Q), collections.Counter(q['cat'] for q in B.Q))
    print(B.commit({},'2026-12-data-13'))
