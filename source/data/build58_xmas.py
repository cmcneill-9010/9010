import sys,pandas as pd
sys.path.insert(0,'/home/claude/data')
from qlib import Builder,ttu
from fixnew import fix
B=Builder('build58_xmas')
m=pd.read_csv('/tmp/xmas/holiday_movies.csv');mv=m[(m.christmas==True)&(m.title_type=='movie')]
dec=(mv.year//10*10).value_counts()
B.add("A decade’s share of Christmas films","TV, film & music","decade",{f"{int(k)}s":v for k,v in dec.items()},"1929–2023","Feature films on IMDb with a Christmas word in the title, by decade of release. Over three-quarters came out after 2010.",[("IMDb via TidyTuesday",ttu('2023-12-12'))],deck='Christmas')
top=mv.sort_values('num_votes',ascending=False).head(15)
B.add("A film’s share of IMDb votes for films with Christmas in the title","TV, film & music","film",{r.primary_title:r.num_votes for r in top.itertuples()},"2023","The 15 most-rated feature films on IMDb with Christmas in the title. Home Alone and Elf don’t count: no Christmas in their names.",[("IMDb via TidyTuesday",ttu('2023-12-12'))],deck='Christmas')
s=pd.read_csv('/tmp/xmas/christmas_songs.csv');first=s.groupby('songid').year.min();d=(first//10*10).value_counts()
B.add("A decade’s share of Christmas songs that made the US charts","TV, film & music","decade",{f"{int(k)}s":v for k,v in d.items()},"1958–2017","Christmas songs that entered the Billboard Hot 100, by the decade they first charted. The 1960s were the peak.",[("Billboard Hot 100 via TidyTuesday",ttu('2019-12-24'))],deck='Christmas',minn=6)
b=pd.read_csv('/tmp/xmas/bird_counts.csv');r=b[b.year>=2000].groupby('species').how_many_counted.sum().sort_values(ascending=False).head(12)
B.add("A bird’s share of a Christmas Bird Count","Animals","bird",r.to_dict(),"2000–2017","The 12 most-counted species in the Hamilton, Ontario Christmas Bird Count since 2000. The count has run every Christmas since 1921.",[("Hamilton Naturalists’ Club via TidyTuesday",ttu('2019-06-18'))],deck='Christmas')
AL={'Home Alone':[]}
print(B.commit({},version='2026-12-22f'))
print(fix([q['q'] for q in B.Q]))
