import json,re,collections,pandas as pd
from qlib import Builder
T='/tmp/tt/'
def nice(a):
    if not isinstance(a,str):return None
    a=re.sub(r'\s*\(.*?\)','',a).strip()
    if ',' in a:
        p=[x.strip() for x in a.split(',')];a=(p[1]+' '+p[0]) if len(p)>=2 and p[1] else p[0]
    return a.strip()
BAD=re.compile(r'^(various|anonymous|unknown|n/?a)$',re.I)
AL={}
def alias(n):
    parts=n.split()
    if len(parts)>=2:AL.setdefault(n,[]).append(parts[-1])
B=Builder('v4_books_hist_uk_2026-12-21');meta={}
def add(q,cat,pool,items,asOf,note,src,sub,diff='medium',minn=6,structure='partition',total=None):
    if B.add(q,cat,pool,items,asOf,note,src,total=total,deck='World',structure=structure,minn=minn):meta[q]=(sub,diff)
GSRC=[("Project Gutenberg catalogue, via TidyTuesday (2025-06-03)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-06-03")]
m=pd.read_csv(T+'2025-06-03_gutenberg_metadata.csv');m['who']=m.author.map(nice)
LN={'fr':'French','fi':'Finnish','de':'German','nl':'Dutch','it':'Italian','es':'Spanish','pt':'Portuguese','hu':'Hungarian','zh':'Chinese','sv':'Swedish','el':'Greek','eo':'Esperanto','la':'Latin','da':'Danish','tl':'Tagalog','ca':'Catalan','pl':'Polish','ja':'Japanese','no':'Norwegian','cy':'Welsh'}
lc=m[m.language.isin(LN)].language.value_counts()
add("A language’s share of Project Gutenberg’s non-English books","Books & words","language",{LN[k]:v for k,v in lc.head(16).items()},"2025","Books in the free Project Gutenberg library written in one language other than English.",GSRC,'Books','easy')
for code in ['fr','de','es','it','pt','nl','fi','sv']:
    c=m[(m.language==code)&m.who.notna()].who
    c=c[~c.str.match(BAD)].value_counts().head(12)
    for n in c.index:alias(n)
    add(f"An author’s share of Project Gutenberg’s {LN[code]} books","Books & words","author",c.to_dict(),"2025",f"Among the 12 authors with the most {LN[code]}-language books in the Project Gutenberg library.",GSRC,'Books','medium')
SH={'Browsing: Poetry':'poetry','Browsing: Crime':'crime and mystery books','Browsing: Science-Fiction & Fantasy':'science fiction and fantasy','Browsing: Humour':'humour books','Browsing: Children & Young Adult Reading':'children’s books','Browsing: Travel & Geography':'travel books','Browsing: History - British':'British history books','Browsing: Biographies':'biographies','Browsing: Philosophy & Ethics':'philosophy books','Browsing: Performing Arts':'plays and performing arts books','Browsing: Cooking & Drinking':'cookery books','Browsing: Sports':'sport and hobby books','Browsing: Music':'music books','Browsing: Nature':'nature books','Browsing: Art & Photography':'art books','Browsing: History - Warfare':'war history books','Browsing: Science - General':'science books','Browsing: Religion':'religion books'}
en=m[(m.language=='en')&m.gutenberg_bookshelf.notna()&m.who.notna()]
en=en[~en.who.str.match(BAD)]
catc=collections.Counter()
for s in m[m.language=='en'].gutenberg_bookshelf.dropna():
    for x in set(s.split('/')):
        x=x.strip()
        if x.startswith('Browsing: '):catc[x[10:]]+=1
add("A topic’s share of Project Gutenberg’s English books","Books & words","topic",dict(catc.most_common(16)),"2025","Browsing topics in the Project Gutenberg library; a book can sit under more than one, so each listing counts.",GSRC,'Books','medium')
for shelf,lab in SH.items():
    c=en[en.gutenberg_bookshelf.str.contains(re.escape(shelf),regex=True)].who.value_counts().head(12)
    for n in c.index:alias(n)
    add(f"An author’s share of Project Gutenberg’s {lab}","Books & words","author",c.to_dict(),"2025",f"Among the 12 authors with the most English-language books under ‘{shelf[10:]}’ in the Project Gutenberg library.",GSRC,'Books','medium')
SSRC=[("Shakespeare dialogue (Project Gutenberg texts), via TidyTuesday (2024-09-17)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-09-17")]
for f,play in [('hamlet','Hamlet'),('macbeth','Macbeth'),('romeo_juliet','Romeo and Juliet')]:
    d=pd.read_csv(T+f'2024-09-17_{f}.csv');d=d[~d.character.str.startswith('[')]
    d['w']=d.dialogue.astype(str).str.split().str.len()
    c=d.groupby('character').w.sum().sort_values(ascending=False).head(12)
    add(f"A character’s share of the words spoken in {play}","Books & words","character",c.to_dict(),"1600s",f"Words of dialogue spoken by each of the 12 biggest parts in {play}.",SSRC,'Books','easy')
H=pd.read_csv(T+'2025-11-18_holmes.csv');HSRC=[("The Complete Sherlock Holmes (Project Gutenberg), via TidyTuesday (2025-11-18)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-11-18")]
H['w']=H['text'].fillna('').astype(str).str.split().str.len()
add("A book’s share of the Sherlock Holmes stories’ words","Books & words","book",H.groupby('book').w.sum().to_dict(),"1887–1927","Words in each of the nine Sherlock Holmes books: four novels and five story collections.",HSRC,'Books','medium')
txt=' '.join(map(str,H['text'].fillna('').tolist()))
NM={'Holmes':r'\bHolmes\b','Watson':r'\bWatson\b','Lestrade':r'\bLestrade\b','Mycroft':r'\bMycroft\b','Moriarty':r'\bMoriarty\b','Mrs Hudson':r'\bHudson\b','Gregson':r'\bGregson\b','Irene Adler':r'\bIrene\b|\bAdler\b','Mary Morstan':r'\bMorstan\b','Toby the dog':r'\bToby\b','Wiggins':r'\bWiggins\b','Hopkins':r'\bHopkins\b','Moran':r'\bMoran\b','Baskerville':r'\bBaskerville\b'}
cnt={k:len(re.findall(p,txt)) for k,p in NM.items()}
add("A character’s share of name-checks in Sherlock Holmes","Books & words","character",cnt,"1887–1927","How often each name appears across all 60 Sherlock Holmes stories (‘Baskerville’ counts the whole family).",HSRC,'Books','easy')
L=pd.read_csv(T+'2025-12-23_languages.csv');F=pd.read_csv(T+'2025-12-23_families.csv');GL=[("Glottolog languages of the world, via TidyTuesday (2025-12-23)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-12-23")]
cm=json.load(open('/tmp/d2/countries.json'));NAME={x['cca2']:x['name']['common'] for x in cm};REG={x['cca2']:x.get('region') for x in cm}
cc=collections.Counter()
for s in L.countries.dropna():
    for c in str(s).split(';'):
        if c in NAME:cc[NAME[c]]+=1
add("A country’s share of the world’s languages","Books & words","country",dict(cc.most_common(20)),"2025","Languages spoken in each of the 20 countries with the most; a language spoken in two countries counts in both.",GL,'Language','easy')
for reg,lab in [('Africa','Africa’s'),('Asia','Asia’s'),('Americas','the Americas’'),('Europe','Europe’s'),('Oceania','Oceania’s')]:
    r=collections.Counter()
    for s in L.countries.dropna():
        for c in str(s).split(';'):
            if c in NAME and REG.get(c)==reg:r[NAME[c]]+=1
    add(f"A country’s share of {lab} languages","Books & words","country",dict(r.most_common(15)),"2025",f"Languages spoken in each of {lab.replace('’s','').replace('’','')}'s 15 most language-rich countries; shared languages count in each.".replace("'s 15","’s 15"),GL,'Language','medium')
L2=L.merge(F,left_on='family_id',right_on='id',how='left')
add("A language family’s share of the world’s languages","Books & words","language family",L2.family.value_counts().head(15).to_dict(),"2025","Languages in each of the 15 biggest language families (isolates and unclassified languages left out).",GL,'Language','hard')
w=[x.strip() for x in open(T+'words_alpha.txt') if x.strip().isalpha()]
WS=[("dwyl/english-words word list (about 370,000 English words)","https://github.com/dwyl/english-words")]
add("A letter’s share of English words’ first letters","Books & words","letter",dict(collections.Counter(x[0].upper() for x in w)),"2025","Share of all words in a big English word list that start with each letter.",WS,'Language','easy',minn=6)
add("A letter’s share of English words’ last letters","Books & words","letter",dict(collections.Counter(x[-1].upper() for x in w)),"2025","Share of all words in a big English word list that end with each letter.",WS,'Language','easy')
add("A letter’s share of the letters in English words","Books & words","letter",dict(collections.Counter(ch.upper() for x in w for ch in x)),"2025","Share of all letters across a big English word list.",WS,'Language','easy')
P=pd.read_csv(T+'2025-10-28_prizes.csv');PS=[("Selected British literary prizes 1990–2022 (Post45 Data Collective), via TidyTuesday","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-10-28")]
bk=P[(P.prize_alias=='Booker Prize')]
add("A degree subject’s share of Booker Prize nominees’ degrees","Books & words","degree subject",bk.degree_field.dropna().value_counts().head(12).to_dict(),"1990–2022","Highest-degree subject of Booker Prize winners and shortlisted authors, 1990–2022, where known.",PS,'Books','hard')
# History
MSRC=[("English monarchs and marriages, via TidyTuesday (2024-08-20)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-08-20")]
mm=pd.read_csv(T+'2024-08-20_english_monarchs_marriages_df.csv')
add("A king’s share of English kings’ marriages","History & people","king",mm.king_name.value_counts().to_dict(),"851–1840","Marriages of English and British monarchs since 851; each marriage counts once.",MSRC,'History','easy',minn=6)
CS=[("Verified oldest people (Gerontology Research Group / Wikipedia), via TidyTuesday (2023-05-30)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2023/2023-05-30")]
ce=pd.read_csv(T+'2023-05-30_centenarians.csv')
add("A country’s share of the oldest people ever verified","History & people","country",ce.place_of_death_or_residence.value_counts().to_dict(),"2023","Where the 200 oldest verified people (100 men, 100 women) died or lived.",CS,'People','easy')
for g,lab in [('female','women'),('male','men')]:
    add(f"A country’s share of the oldest {lab} ever verified","History & people","country",ce[ce.gender==g].place_of_death_or_residence.value_counts().to_dict(),"2023",f"Where the 100 oldest verified {lab} died or lived.",CS,'People','medium')
WF=pd.read_csv(T+'2024-08-13_worlds_fairs.csv');WS2=[("World’s fairs (Wikipedia), via TidyTuesday (2024-08-13)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-08-13")]
add("A country’s share of World’s Fairs held","History & people","country",WF.country.value_counts().to_dict(),"1851–2025","Every World Expo and specialised expo since the Great Exhibition of 1851.",WS2,'History','easy')
add("A country’s share of World’s Fair visitors","History & people","country",WF.groupby('country').visitors.sum().to_dict(),"1851–2025","Total visitors, in millions, to the expos each country has hosted since 1851.",WS2,'History','medium')
CA=pd.read_csv(T+'2026-09-01_world_castles.csv');CAS=[("World castles, fortresses and palaces (Wikidata), via TidyTuesday (2026-09-01)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2026/2026-09-01")]
cent=CA.century.dropna();cent=cent[cent.str.match(r'^\d+(st|nd|rd|th) century$')]
add("A century’s share of when the world’s castles were built","History & people","century",cent.value_counts().head(14).to_dict(),"2026","When the world’s castles, forts and palaces with a known build date were built.",CAS,'History','medium')
TC=pd.read_csv(T+'2026-05-12_cities.csv');TL=pd.read_csv(T+'2026-05-12_links.csv');TS=[("Twinned cities (Wikidata), via TidyTuesday (2026-05-12)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2026/2026-05-12")]
co=dict(zip(TC.id,TC.country))
pairs=[(co.get(a),co.get(b)) for a,b in zip(TL.source,TL.target) if co.get(a) and co.get(b)]
for home in ['United Kingdom','France','Germany','United States','Italy','Poland','Japan']:
    c=collections.Counter(y for x,y in pairs if x==home and y!=home)+collections.Counter(x for x,y in pairs if y==home and x!=home)
    lab={'United Kingdom':'UK','United States':'US'}.get(home,home)
    add(f"A country’s share of {lab} towns’ twins abroad","History & people","country",dict(c.most_common(15)),"2026",f"Where {lab} towns’ twin towns abroad are, among the 15 most common countries.",TS,'UK' if home=='United Kingdom' else 'People','easy')
tot=collections.Counter();[tot.update([x,y]) for x,y in pairs]
add("A country’s share of the world’s town twinnings","History & people","country",dict(tot.most_common(20)),"2026","Twin-town links involving each of the 20 most-twinned countries; each link counts for both countries.",TS,'People','easy')
# UK weather
MS=pd.read_csv(T+'2025-10-21_historic_station_met.csv');MSS=[("Met Office historic station data, via TidyTuesday (2025-10-21)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-10-21")]
MON=['January','February','March','April','May','June','July','August','September','October','November','December']
ST={'oxford':'Oxford','armagh':'Armagh','braemar':'Braemar','heathrow':'Heathrow','cardiff':'Cardiff','stornoway':'Stornoway','eastbourne':'Eastbourne','durham':'Durham','valley':'Anglesey (Valley)','lerwick':'Lerwick'}
for sid,lab in ST.items():
    d=MS[(MS.station==sid)&(MS.year>=1991)&(MS.year<=2020)]
    if len(d)<200:continue
    r=d.groupby('month').rain.mean().dropna()
    if len(r)==12:add(f"A month’s share of {lab}’s yearly rain","Science & nature","month",{MON[k-1]:v for k,v in r.items()},"1991–2020",f"Average monthly rainfall at the Met Office station at {lab}, 1991–2020.",MSS,'UK','medium')
    s=d.groupby('month').sun.mean().dropna()
    if len(s)==12 and sid in ('oxford','eastbourne','lerwick','stornoway','heathrow'):add(f"A month’s share of {lab}’s yearly sunshine","Science & nature","month",{MON[k-1]:v for k,v in s.items()},"1991–2020",f"Average monthly sunshine hours at the Met Office station at {lab}, 1991–2020.",MSS,'UK','medium')
RB=pd.read_csv(T+'2025-12-16_roundabouts_clean.csv');RS=[("Kittelson roundabouts database, via TidyTuesday (2025-12-16)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-12-16")]
RB=RB[RB.status=='Existing'] if 'status' in RB else RB
add("A country’s share of the world’s mapped roundabouts","Places & flags","country",RB.country.value_counts().head(15).to_dict(),"2025","Existing roundabouts in an international roundabouts database, among the 15 countries with the most.",RS,'Places','medium')
print(len(B.Q))
print(B.commit(AL,'2026-12-21r'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in meta:
        q.update(sub=meta[q['q']][0],diff=meta[q['q']][1],style='A',sample='n/a (records or official statistics)',broad=True);q.pop('q_orig',None)
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
for q in b['questions']:
    if q['q'] in meta:print(' ',q['cat'][:10],'|',q['q'],len(q['items']),[(i['n'],round(i['p'])) for i in q['items'][:3]],sum(1 for i in q['items'] if 7<=i['p']<=13))
