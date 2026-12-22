import sys,json,re,collections,pandas as pd,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/data');from qlib import Builder;from fixnew import fix
G='/tmp/g2/';B=Builder('v4_git52')
def top(s,n=14):s=s.sort_values(ascending=False);return {str(k):float(v) for k,v in s.head(n).items()},float(s.sum())
c=pd.read_csv(G+'wcities.csv');it,t=top(c.country.replace({'Russian Federation':'Russia'}).value_counts());B.add("A country’s share of the world’s towns and cities of 15,000+ people",'Places & flags','country',it,'2024',"GeoNames list of about 34,000 places with at least 15,000 people.",[("GeoNames via datasets/world-cities",'https://github.com/datasets/world-cities')],total=t)
p=pd.DataFrame(json.load(open(G+'vpop.json')))
for y in [1900,2000]:
    s=p[p.year==y].groupby('age').people.sum();lab={a:(f"Aged {a}–{a+4}" if a<90 else "Aged 90+") for a in s.index};it={lab[a]:float(v) for a,v in s.items()}
    B.add(f"An age group’s share of America’s population in {y}",'History & people','age group',it,str(y),f"US census, {y}, in five-year bands.",[("IPUMS USA via vega-datasets",'https://github.com/vega/vega-datasets')],minn=7)
pu=pd.read_csv(G+'pulitzer.csv');s=pu.set_index('Newspaper').iloc[:,5].sort_values(ascending=False);it={k:float(v) for k,v in s.head(14).items()};B.add("A newspaper’s share of Pulitzer Prize winners and finalists among America’s big papers",'History & people','newspaper',it,'1990–2014',"Pulitzer winners and finalists, 1990–2014, for America’s 50 biggest newspapers.",[("FiveThirtyEight Pulitzer data",'https://github.com/fivethirtyeight/data/tree/master/pulitzer')],total=float(s.sum()))
MJ=[("martj42 international football results",'https://github.com/martj42/international_results')]
r=pd.read_csv(G+'intl_results.csv');r['w']=r.home_team.where(r.home_score>r.away_score,r.away_team.where(r.away_score>r.home_score))
for tn,lab,cat in [('UEFA Euro','European Championship','Sport'),('Copa América','Copa América','Sport'),('African Cup of Nations','Africa Cup of Nations','Sport'),('AFC Asian Cup','Asian Cup','Sport'),('Gold Cup','CONCACAF Gold Cup','Sport')]:
    x=r[r.tournament==tn];it,t=top(x.w.value_counts(),12);B.add(f"A country’s share of match wins at the men’s {lab}",cat,'country',it,'to 2026',"Every match won in the finals tournaments (draws and shoot-outs left out).",MJ,total=t)
g=pd.read_csv(G+'intl_goals.csv')
for tm,lab in [('Scotland','Scotland'),('Wales','Wales'),('Northern Ireland','Northern Ireland'),('Republic of Ireland','the Republic of Ireland')]:
    x=g[(g.team==tm)&(~g.own_goal)];it,_=top(x.scorer.value_counts(),12);B.add(f"A player’s share of the goals scored by {lab}’s 12 top scorers",'Sport','player',it,'1916–2026',"Men’s full internationals with a recorded scorer.",MJ,total=sum(it.values()))
WR=[("WRI Global Power Plant Database",'https://github.com/wri/global-power-plant-database')]
pp=pd.read_csv(G+'gppd.csv',low_memory=False);pp.country_long=pp.country_long.replace({'United States of America':'United States'})
s=pp.groupby('primary_fuel').capacity_mw.sum();B.add("A fuel’s share of the world’s power station capacity",'Science & nature','fuel',{k:float(v) for k,v in s.sort_values(ascending=False).head(12).items()},'2021',"Total generating capacity (megawatts) in the Global Power Plant Database.",WR,total=float(s.sum()))
it,t=top(pp.groupby('country_long').capacity_mw.sum());B.add("A country’s share of the world’s power station capacity",'Science & nature','country',it,'2021',"Total generating capacity (megawatts) in the Global Power Plant Database.",WR,total=t)
it,t=top(pp[pp.primary_fuel=='Solar'].country_long.value_counts());B.add("A country’s share of the world’s solar farms",'Science & nature','country',it,'2021',"Counted by number of sites in the Global Power Plant Database.",WR,total=t)
co=json.load(open(G+'countries.json'));un=[x for x in co if x.get('unMember')];cc={x['cca3']:x['name']['common'] for x in co}
s=pd.Series({x['name']['common']:len(x.get('borders',[])) for x in un});it,t=top(s,14);B.add("A country’s share of the world’s land borders",'Places & flags','country',it,'2024',"Each border between two UN member states counts once for each side; China and Russia have 14 neighbours each.",[("mledoze/countries",'https://github.com/mledoze/countries')],total=t)
def suf(d):
    d=d.lower()
    for e in ['ian','an','ese','ish','i','ic','ch','er']:
        if d.endswith(e):return '-'+e
    return 'Other'
s=pd.Series(collections.Counter(suf(x['demonyms']['eng']['m']) for x in un if x.get('demonyms')));t=float(s.sum());s=s.drop('Other',errors='ignore')
B.add("An ending’s share of the words for the world’s nationalities",'Books & words','ending',{k:float(v) for k,v in s.items()},'2024',"English demonyms of the 193 UN member states: -ian (Canadian), -an (Mexican), -ese (Japanese), -ish (British), -i (Pakistani), -ic (Icelandic), -ch (Dutch, French), -er (New Zealander).",[("mledoze/countries",'https://github.com/mledoze/countries')],total=t,minn=7)
s=pd.Series(collections.Counter(len(x['name']['common'].replace(' ','')) for x in un));lab={k:f"{k} letters" for k in s.index};it={lab[k]:float(v) for k,v in s.items() if 4<=k<=12}
B.add("A name length’s share of the world’s country names",'Books & words','length',it,'2024',"Letters in each UN member state’s everyday English name, spaces ignored (Chad and Cuba have four).",[("mledoze/countries",'https://github.com/mledoze/countries')],total=float(s.sum()),minn=7)
W=[w.strip().lower() for w in open('/tmp/dl/words.txt',errors='ignore') if w.strip().isalpha()]
s=pd.Series(collections.Counter(len(w) for w in W));it={f"{k} letters":float(v) for k,v in s.items() if 2<=k<=15}
B.add("A word length’s share of the words in an English dictionary",'Books & words','length',it,'2024',"About 370,000 English words (dwyl list).",[("dwyl/english-words",'https://github.com/dwyl/english-words')],total=float(s.sum()),minn=7)
dc=collections.Counter(m.group(0) for w in W for m in re.finditer(r'(.)\1',w));it={k:float(v) for k,v in sorted(dc.items(),key=lambda x:-x[1])[:14]};B.add("A double letter’s share of the double letters in English words",'Books & words','double letter',it,'2024',"Every pair of the same letter side by side (ll, ss, ee…) across about 370,000 English words.",[("dwyl/english-words",'https://github.com/dwyl/english-words')],total=float(sum(dc.values())))
k=json.load(open(G+'kjv.json',encoding='utf-8-sig'));vc={b['name']:sum(len(ch) for ch in b['chapters']) for b in k};names=[b['name'] for b in k]
s=pd.Series(vc);it,t=top(s,14);B.add("A book’s share of the verses in the Bible",'Books & words','book',it,'1611',"King James Version: 66 books, about 31,100 verses.",[("thiagobodruk/bible (KJV)",'https://github.com/thiagobodruk/bible')],total=t)
nt=pd.Series({n:vc[n] for n in names[39:]});it,t=top(nt,14);B.add("A book’s share of the verses in the New Testament",'Books & words','book',it,'1611',"King James Version: 27 books, about 7,960 verses.",[("thiagobodruk/bible (KJV)",'https://github.com/thiagobodruk/bible')],total=t)
for q in B.Q:print(round(max(q['items'].values())/q['total']*100,1),len(q['items']),q['q'],list(q['items'])[:4])
print(B.commit());print(fix({q['q'] for q in B.Q}))
