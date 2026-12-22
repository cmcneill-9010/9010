import json,csv,collections,sys
sys.path.insert(0,'/home/claude/data')
from qlib import Builder
B=Builder('v4_computed_2026-12-22')
# births
dow=collections.Counter();mon=collections.Counter()
for r in csv.DictReader(open('/tmp/dl/births.csv')):
    n=int(r['births']);dow[int(r['day_of_week'])]+=n;mon[int(r['month'])]+=n
D=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];M=['January','February','March','April','May','June','July','August','September','October','November','December']
SB=[("FiveThirtyEight births data (US Social Security Administration), 2000–2014","https://github.com/fivethirtyeight/data/tree/master/births")]
B.add("A day of the week’s share of US births",'History & people','day',{D[k-1]:v for k,v in dow.items()},'2000–2014',"All US births from 2000 to 2014 (about 60 million), counted by the day of the week they happened. Weekends are low because planned caesareans and inductions are usually booked on weekdays.",SB,deck='People')
B.add("A month’s share of US births",'History & people','month',{M[k-1]:v for k,v in mon.items()},'2000–2014',"All US births from 2000 to 2014, counted by the month they happened. Short months like February have fewer days, so fewer births.",SB,deck='People')
# letters
W=[w.strip() for w in open('/tmp/dl/words.txt') if w.strip().isalpha()]
lc=collections.Counter();fc=collections.Counter()
for w in W:
    w=w.lower();lc.update(w);fc[w[0]]+=1
SW=[("dwyl/english-words: 370,000 English words (Unlicense)","https://github.com/dwyl/english-words")]
B.add("A letter’s share of all the letters in an English dictionary",'Books & words','letter',{k.upper():v for k,v in lc.items() if k.isalpha()},'2024',"Every letter in a list of about 370,000 English words, counted once per appearance. Each word counts once, however common it is.",SW,deck='Words',minn=20)
B.add("A letter’s share of the first letters of English words",'Books & words','letter',{k.upper():v for k,v in fc.items() if k.isalpha()},'2024',"The first letter of each of about 370,000 English words.",SW,deck='Words',minn=20)
# Rolling Stone decades
dec=collections.Counter()
for r in csv.DictReader(open('/tmp/dl/rs.csv')):
    if r['rank_2020'] and r['rank_2020']!='NA' and r['release_year'] not in ('','NA'):
        y=int(float(r['release_year']));dec[f"{y//10*10}s"]+=1
SR=[("Rolling Stone 500 Greatest Albums (2020 list), via TidyTuesday 2024-05-07","https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-05-07")]
B.add("A decade’s share of Rolling Stone’s 500 greatest albums",'TV, film & music','decade',dict(dec),'2020',"Albums on Rolling Stone’s 2020 list of the 500 greatest albums, by the decade they came out.",SR,deck='Music',minn=6)
# flags by world region
F=json.load(open('/home/claude/art3/data/v3_flag_colours.json'))
SUB={};NM={}
for r in csv.DictReader(open('/tmp/dl/iso.csv')):
    reg=r['region'];sr=r['intermediate-region'] or r['sub-region']
    SUB[r['alpha-2']]=('North America' if sr=='Northern America' else 'South America' if sr=='South America' else 'Central America and the Caribbean' if sr in ('Central America','Caribbean') else reg) if reg=='Americas' else reg;NM[r['alpha-2']]=r['name']
SF=[("Flag artwork: hampusborgos/country-flags (public domain), colours measured pixel by pixel","https://github.com/hampusborgos/country-flags"),("UN M49 regions via lukes/ISO-3166-Countries-with-Regional-Codes","https://github.com/lukes/ISO-3166-Countries-with-Regional-Codes")]
REN={'Latin America and the Caribbean':'Latin America','Australia and New Zealand':'Australia and NZ'}
for c in ['Green','Red','Blue','Yellow','Black','White']:
    cnt=collections.Counter()
    for k,v in F.items():
        if v.get(c,0)>=1 and SUB.get(k):cnt[REN.get(SUB[k],SUB[k])]+=1
    B.add(f"A continent’s share of the flags with {c.lower()} in them",'Places & flags','region',dict(cnt),'2026',f"Every national flag with at least 1% {c.lower()}, counted by continent (UN regions; the Americas split into North, Central and Caribbean, and South).",SF,deck='World',minn=6)
dom=collections.Counter()
for k,v in F.items():
    if v:dom[max(v,key=v.get)]+=1
B.add("A colour’s share of flags where it’s the biggest colour",'Places & flags','colour',dict(dom),'2026',"For each national flag, the colour that covers the most area. Then counted across all 197 flags.",SF,deck='World',minn=5)
for q in B.Q:print(q['q'],len(q['items']),sorted(((round(v/sum(q['items'].values())*100,1),k) for k,v in q['items'].items()),reverse=True)[:8])
json.dump(B.Q,open('/tmp/dl/computed.json','w'))
