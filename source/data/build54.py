import sys,json,pandas as pd,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/data');from qlib import Builder;from fixnew import fix
B=Builder('v4_life54');G='/tmp/g3/';SG=G+'sg/countries-etc-datapoints/'
geo=pd.read_csv(G+'sg/ddf--entities--geo--country.csv');nm=dict(zip(geo.country,geo.name))
GM=lambda f:[("Gapminder Systema Globalis ("+f+")",'https://github.com/open-numbers/ddf--gapminder--systema_globalis')]
def rate(q,cat,f,year,note,src,clip=100,minv=0):
    d=pd.read_csv(SG+f"ddf--datapoints--{f}--by--geo--time.csv");c=d.columns[-1];x=d[d.time==year] if year else d[d.time==d.time.max()]
    it={nm.get(g,g):float(v) for g,v in zip(x.geo,x[c]) if v==v and v>minv}
    B.Q.append(dict(q=q,cat=cat,pool='country',items=it,total=100.0,asOf=str(year or int(d.time.max())),note=note,src=src,deck='Object',structure='poll',w=1));return it
m=pd.read_csv(G+'msleep.csv');it={r['name']:round(r['sleep_total']/24*100,2) for _,r in m.iterrows()}
B.Q.append(dict(q="Sleep’s share of an animal’s day",cat='Animals',pool='animal',items=it,total=100.0,asOf='2007',note="Average hours asleep per day for 83 mammals, as a share of 24 hours. Giraffes sleep under two hours; little brown bats nearly twenty.",src=[("Savage & West (2007) via ggplot2 msleep",'https://github.com/tidyverse/ggplot2')],deck='Object',structure='poll',w=1))
a=pd.read_csv(G+'anage.csv');a=a[a.Class.isin(['Mammalia','Aves','Reptilia','Amphibia'])|a['Common.name'].isin(['Goldfish','Common carp','Koi'])].dropna(subset=['Maximum.longevity.yrs','Common.name'])
a=a.drop_duplicates('Common.name');it={r['Common.name']:round(100/r['Maximum.longevity.yrs'],3) for _,r in a.iterrows() if r['Maximum.longevity.yrs']>=1}
B.Q.append(dict(q="One year’s share of an animal’s longest recorded life",cat='Animals',pool='animal',items=it,total=100.0,asOf='2017',note="One year as a share of the oldest any member of the species is known to have lived. An animal with a 10-year record scores exactly 10%. Records from the AnAge database (mammals, birds, reptiles and amphibians).",src=[("AnAge Database of Animal Ageing and Longevity (CMU data repository copy)",'https://github.com/cmustatistics/data-repository')],deck='Object',structure='poll',w=1))
d=pd.read_csv(SG+'ddf--datapoints--new_births_total_number_estimated--by--geo--time.csv');x=d[d.time==2015];x=x.sort_values(x.columns[-1],ascending=False)
it={nm.get(g,g):float(v) for g,v in zip(x.geo.head(15),x[x.columns[-1]].head(15))};B.add("A country’s share of the world’s births",'History & people','country',it,'2015',"About 140 million babies were born worldwide in 2015.",GM('new births'),total=float(x[x.columns[-1]].sum()))
rate("Child deaths’ share of a country’s births",'History & people','under_five_mortality_from_cme_per_1000_born',None,"Children who die before their fifth birthday, as a share of births (UN IGME estimates). The world average is under 4%.",GM('under-five mortality'))
for q in B.Q:
    if q['q'].startswith('Child deaths'):q['items']={k:v/10 for k,v in q['items'].items()}
rate("Child deaths’ share of a country’s births in 1900",'History & people','under_five_mortality_from_cme_per_1000_born',1900,"Children who died before their fifth birthday in 1900, as a share of births. Only countries with records that far back.",GM('under-five mortality'))
for q in B.Q:
    if q['q'].endswith('in 1900'):q['items']={k:v/10 for k,v in q['items'].items()}
rate("Farm workers’ share of a country’s workforce",'Money & work','agriculture_workers_percent_of_employment',2023,"Share of all jobs that are in farming, forestry or fishing (ILO estimates).",GM('agriculture workers'))
rate("City dwellers’ share of a country’s population",'Places & flags','urban_population_percent_of_total',2024,"Share of people living in towns and cities (UN definitions vary by country).",GM('urban population'))
rate("Internet users’ share of a country’s population in 2000",'Tech & brands','internet_users',2000,"Share of people using the internet in 2000. Iceland and Sweden led the world.",GM('internet users'))
for q in B.Q:print(len(q['items']),q['q'],sorted(q['items'].items(),key=lambda x:abs(x[1]-10))[:4])
print(B.commit({'Domestic dog':['dog','dogs','puppy'],'Domestic cat':['cat','cats','kitten'],'European rabbit':['rabbit','bunny'],'Golden hamster':['hamster'],'House mouse':['mouse','mice'],'Western European hedgehog':['hedgehog'],'Red junglefowl':['chicken','hen'],'Grey parrot':['parrot','african grey'],'Guinea pig':['guinea pig']}))
print(fix({q['q'] for q in B.Q}))
