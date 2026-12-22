import csv,json,re,collections,sys
sys.path.insert(0,'/home/claude/data')
from qlib import Builder,ttu
B=Builder('v4_books_people_2026-12-21')
bank=json.load(open('/home/claude/art3/bank.json'));have={q['q'] for q in bank['questions']}
def ok(items):
    ps=[v for v in items.values() if v>0];t=sum(ps)
    return ps and len(ps)>=7
def add(q,cat,pool,items,asOf,note,src,total=None,**k):
    if q in have:return
    items={a:v for a,v in items.items() if v and v>0}
    tot=total or sum(items.values())
    if len(items)<7:return
    ps=[v/tot*100 for v in items.values()]
    bd=min(abs(p-10) for p in ps);sw=sum(1 for p in ps if 5<=p<=15)
    if bd>5 or (max(ps)>60 and sw<2):return
    B.add(q,cat,pool,items,asOf,note,src,total=tot,**k)
GR=[('goodbooks-10k (Zygmunt Zając), Goodreads ratings','https://github.com/zygmuntz/goodbooks-10k')]
rows=list(csv.DictReader(open('/tmp/d2/goodbooks.csv')))
def title(r):
    t=re.sub(r'\s*\([^)]*#[^)]*\)\s*$','',r['title']).strip()
    if "Sorcerer's Stone" in t:t=t.replace("Sorcerer's Stone","Philosopher's Stone")
    if ':' in t and len(t)>28:t=t.split(':')[0].strip()
    return t
for r in rows:r['A']=r['authors'].split(',')[0].strip();r['T']=title(r);r['R']=int(r['work_ratings_count']);r['Y']=float(r['original_publication_year'] or 0)
byA=collections.defaultdict(list)
for r in rows:byA[r['A']].append(r)
done_authors={'J.K. Rowling','J.R.R. Tolkien','Jane Austen','Stephen King','George R.R. Martin','William Shakespeare','C.S. Lewis','John Steinbeck','John Grisham','Nicholas Sparks','Rick Riordan','Stephenie Meyer','Cassandra Clare','Veronica Roth'}
UKEU=['Charles Dickens','George Orwell','Roald Dahl','Agatha Christie','Terry Pratchett','Neil Gaiman','Ian McEwan','Philip Pullman','Kazuo Ishiguro','Margaret Atwood','Ken Follett','Dan Brown','Oscar Wilde','Thomas Hardy','Virginia Woolf','Arthur Conan Doyle','H.G. Wells','Jules Verne','Leo Tolstoy','Fyodor Dostoyevsky','Douglas Adams','Nick Hornby','Jojo Moyes','Sophie Kinsella','Lee Child','Anthony Horowitz','Jacqueline Wilson','Julia Donaldson','Enid Blyton','Bernard Cornwell','Philippa Gregory','Hilary Mantel','Zadie Smith','Haruki Murakami','Paulo Coelho','Gabriel García Márquez','Ernest Hemingway','F. Scott Fitzgerald','Mark Twain','Kurt Vonnegut','Michael Crichton','Khaled Hosseini','Jodi Picoult','James Patterson','Lemony Snicket','Dr. Seuss','Anne Rice','Isaac Asimov','Malcolm Gladwell','Bill Bryson','Ian Fleming','Patrick Rothfuss','Brandon Sanderson','Robin Hobb','Terry Goodkind','John Green','Suzanne Collins','Diana Gabaldon','Mitch Albom','Jeffrey Archer','Ruth Rendell','P.D. James','Val McDermid','Ian Rankin','Alexander McCall Smith','Joanne Harris','Marian Keyes','Maeve Binchy','Cecelia Ahern','Roddy Doyle','Irvine Welsh','Iain Banks','Robert Galbraith','David Walliams','Anthony Trollope','Jonathan Swift','Daphne du Maurier','Evelyn Waugh','Graham Greene','P.G. Wodehouse','Aldous Huxley','Charlotte Brontë','Lewis Carroll','Rudyard Kipling','Robert Louis Stevenson','Walter Scott','Bram Stoker','Mary Shelley']
nA=0
for a in UKEU+[a for a,_ in sorted(byA.items(),key=lambda x:-sum(r['R'] for r in x[1]))]:
    if a in done_authors or a not in byA:continue
    bs=sorted(byA[a],key=lambda r:-r['R'])
    seen=set();items={}
    for r in bs:
        if r['T'].lower() in seen:continue
        seen.add(r['T'].lower());items[r['T']]=r['R']
        if len(items)==12:break
    if len(items)<7:continue
    k=len(items);before=len(B.Q)
    add(f"A book’s share of the Goodreads ratings for {a}’{'' if a.endswith('s') else 's'} {k} most-rated books" if k==12 else f"A book’s share of the Goodreads ratings for {a}’{'' if a.endswith('s') else 's'} most-rated books",'Books','book',items,'2017',f"Ratings counted across all editions, among {a}’s books in Goodreads’ 10,000 most-rated.",GR)
    done_authors.add(a)
    if len(B.Q)>before:nA+=1
    if nA>=60:break
# B. authors within a period
P=[('first published before 1900',lambda y:0<y<1900),('first published 1900–1959',lambda y:1900<=y<1960),('first published 1960–1989',lambda y:1960<=y<1990),('first published in the 1990s',lambda y:1990<=y<2000),('first published in the 2000s',lambda y:2000<=y<2010),('first published in the 2010s',lambda y:2010<=y<2020)]
for lab,f in P:
    c=collections.Counter();tot=0
    for r in rows:
        if f(r['Y']):c[r['A']]+=r['R'];tot+=r['R']
    add(f"An author’s share of the Goodreads ratings for the most-rated books {lab}",'Books','author',dict(c.most_common(20)),'2017',"Ratings across all editions; the 10,000 most-rated books on Goodreads.",GR,total=tot)
# C. books in a single year
for y in [1997,2000,2003,2005,2008,2010,2012,2014]:
    bs=sorted([r for r in rows if int(r['Y'])==y],key=lambda r:-r['R'])[:12]
    add(f"A book’s share of the Goodreads ratings for the 12 most-rated books first published in {y}",'Books','book',{r['T']:r['R'] for r in bs},'2017',"Ratings across all editions, from Goodreads’ 10,000 most-rated books.",GR)
# D. Gutenberg
GU=[('Project Gutenberg metadata (gutenbergr, TidyTuesday)',ttu('2025-06-03'))]
LN={'fr':'French','de':'German','fi':'Finnish','nl':'Dutch','it':'Italian','es':'Spanish','pt':'Portuguese','zh':'Chinese','sv':'Swedish','la':'Latin','el':'Greek','eo':'Esperanto','da':'Danish','hu':'Hungarian','tl':'Tagalog','ca':'Catalan','cy':'Welsh','pl':'Polish','no':'Norwegian','ja':'Japanese','cs':'Czech','ru':'Russian','ga':'Irish','ia':'Interlingua','he':'Hebrew','enm':'Middle English','ang':'Old English','is':'Icelandic','af':'Afrikaans','gd':'Scottish Gaelic'}
meta=list(csv.DictReader(open('/tmp/tt/2025-06-03/gutenberg_metadata.csv')))
lc=collections.Counter(m['language'] for m in meta if m['language'] and m['language']!='en' and '/' not in m['language'])
add("A language’s share of Project Gutenberg’s books that aren’t in English",'Books','language',{LN.get(k,k):v for k,v in lc.items() if k in LN},'2025',"Single-language books only.",GU,total=sum(lc.values()))
def nm(a):
    p=a.split(', ');return (p[1]+' '+p[0]) if len(p)==2 else a
for code in []:
    c=collections.Counter(nm(m['author']) for m in meta if m['language']==code and m['author'] and m['author'] not in ('Anonymous','Various','Unknown'))
    tot=sum(1 for m in meta if m['language']==code)
    add(f"An author’s share of Project Gutenberg’s books in {LN[code]}",'Books','author',dict(c.most_common(15)),'2025',"Counted by book; anonymous and multi-author collections left out of the answers but counted in the total.",GU,total=tot)
cn=list(csv.DictReader(open('/tmp/tt/2025-12-30/christmas_novels.csv')));ca={r['gutenberg_author_id']:nm(r['author']) for r in csv.DictReader(open('/tmp/tt/2025-12-30/christmas_novel_authors.csv'))}
c=collections.Counter(ca.get(r['gutenberg_author_id'],'') for r in cn);c.pop('',None)
add("An author’s share of the Christmas novels on Project Gutenberg",'Books','author',dict(c.most_common(15)),'2025',"Novels tagged as Christmas stories on Project Gutenberg.",[('Christmas novels on Project Gutenberg (TidyTuesday)',ttu('2025-12-30'))],total=len(cn),deck='Christmas')
# F. NYT
NY=[('Post45 Data Collective, NYT Hardcover Fiction Bestsellers 1931–2020','https://data.post45.org/our-data/')]
ny=list(csv.DictReader(open('/tmp/d2/nyt.tsv'),delimiter='\t'))
for d in range(1950,2020,10):
    c=collections.Counter();tot=0
    for r in ny:
        y=int(r['year'])
        if d<=y<d+10:c[r['author']]+=int(r['total_weeks']);tot+=int(r['total_weeks'])
    add(f"An author’s share of all the weeks on the New York Times fiction bestseller list in the {d}s",'Books','author',dict(c.most_common(15)),'2020',"Weeks summed over every title; a book counts in the decade it first charted.",NY,total=tot)
byN=collections.defaultdict(dict)
SMALL={'a','an','and','the','of','in','on','at','to','for','by','or','from','with'}
def tt(t):
    t=re.sub(r'^"+|"+$','',t).replace('""','"').lower()
    w=t.split(' ');return ' '.join(x if (i and x in SMALL) else re.sub(r"^([^a-z]*)([a-z])",lambda m:m.group(1)+m.group(2).upper(),x) for i,x in enumerate(w))
for r in ny:byN[r['author']][tt(r['title'])]=byN[r['author']].get(tt(r['title']),0)+int(r['total_weeks'])
big=sorted(byN.items(),key=lambda x:-sum(x[1].values()))
k=0
NYW={'John Grisham','Stephen King','Tom Clancy','John le Carré','Ken Follett','Michael Crichton','Daphne du Maurier','Nicholas Sparks','Dan Brown','Agatha Christie','Frederick Forsyth','Jeffrey Archer','Lee Child','Jodi Picoult','Kurt Vonnegut','Wilbur Smith','Maeve Binchy','Rosamunde Pilcher','Danielle Steel'}
for a,bk in big:
    if len(bk)<8 or a not in NYW:continue
    top=dict(sorted(bk.items(),key=lambda x:-x[1])[:12])
    b0=len(B.Q);add(f"A novel’s share of {a}’{'' if a.endswith('s') else 's'} weeks on the New York Times fiction bestseller list",'Books','novel',top,'2020',f"Weeks for {a}’s 12 longest-charting novels, out of all their weeks on the list.",NY,total=sum(bk.values()))
    k+=len(B.Q)>b0
    if k>=20:break
# G. time use
TU=[('The Human Chronome Project, global human day (TidyTuesday)',ttu('2023-09-12'))]
tu=list(csv.DictReader(open('/tmp/tt/2023-09-12/all_countries.csv')))
CN={'GBR':'the UK','IRL':'Ireland','FRA':'France','DEU':'Germany','ITA':'Italy','ESP':'Spain','NLD':'the Netherlands','SWE':'Sweden','POL':'Poland','USA':'the US','JPN':'Japan','IND':'India','NGA':'Nigeria','BRA':'Brazil','CHN':'China','GRC':'Greece','PRT':'Portugal','NOR':'Norway'}
for iso,name in []:
    it={r['Subcategory']:float(r['hoursPerDayCombined']) for r in tu if r['country_iso3']==iso}
    add(f"An activity’s share of the average day in {name}",'People & society','activity',it,'2020',"Hours per person per day across the whole population, all ages, every day of the year.",TU,total=24)
# H. refugees
RF=[('UNHCR refugee data finder (refugees R package, TidyTuesday)',ttu('2023-08-22'))]
rf=list(csv.DictReader(open('/tmp/d2/refugees.csv')))
def clean(n):return {'Iran (Islamic Rep. of)':'Iran','Syrian Arab Rep.':'Syria','Türkiye':'Turkey','Dem. Rep. of the Congo':'DR Congo','Venezuela (Bolivarian Republic of)':'Venezuela','United Kingdom of Great Britain and Northern Ireland':'United Kingdom','United States of America':'United States','Russian Federation':'Russia','Rep. of Moldova':'Moldova','Central African Rep.':'Central African Republic','United Rep. of Tanzania':'Tanzania','Unknown ':''}.get(n,n)
for y in ['2010','2014','2018','2022']:
    o=collections.Counter();h=collections.Counter()
    for r in rf:
        if r['year']!=y:continue
        v=int(r['refugees'] or 0);o[clean(r['coo_name'])]+=v;h[clean(r['coa_name'])]+=v
    for c in (o,h):c.pop('',None);c.pop('Unknown',None)
    T=sum(o.values())
    add(f"A country of origin’s share of the world’s refugees in {y}",'People & society','country',dict(o.most_common(20)),y,"Refugees under UNHCR’s mandate at the end of the year, by the country they fled.",RF,total=T)
    add(f"A host country’s share of the world’s refugees in {y}",'People & society','country',dict(h.most_common(20)),y,"Refugees under UNHCR’s mandate at the end of the year, by the country hosting them.",RF,total=T)
cj=json.load(open('/tmp/d2/countries.json'))
EU=set()
for c in cj:
    if c.get('region')=='Europe':EU.add(c['name']['common'])
for y in ['2014','2018','2022']:
    h=collections.Counter();a=collections.Counter()
    for r in rf:
        if r['year']!=y:continue
        n=clean(r['coa_name'])
        if n in EU or n in('United Kingdom','Russia','Moldova','Czechia'):h[n]+=int(r['refugees'] or 0);a[n]+=int(r['asylum_seekers'] or 0)
    add(f"A country’s share of the refugees hosted in Europe in {y}",'People & society','country',dict(h.most_common(20)),y,"Refugees under UNHCR’s mandate at the end of the year; Countries in Europe, Russia included, Turkey not.",RF,total=sum(h.values()))
    add(f"A country’s share of the people waiting on an asylum claim in Europe in {y}",'People & society','country',dict(a.most_common(20)),y,"Asylum seekers with pending claims at the end of the year (UNHCR).",RF,total=sum(a.values()))
# I. extra people & society
H=list(csv.DictReader(open('/tmp/tt/2021-07-06/holidays.csv')))
MAP={'Spanish Empire':'Spain','Russian Soviet Federative Socialist Republic':'Soviet Union','SFR Yugoslavia':'Yugoslavia','Empire of Japan':'Japan','Ottoman Empire':'Ottoman Empire'}
c=collections.Counter()
for r in H:
    f=r['independence_from'].strip()
    if not f or ' and ' in f:continue
    c[MAP.get(f,f)]+=1
add("A former ruler’s share of the countries that celebrate an independence day",'People & society','country',dict(c),'2021',"Each country’s national independence day, by the state it broke away from; joint cases left out.",[('Wikipedia list of national independence days (TidyTuesday)',ttu('2021-07-06'))])
U=list(csv.DictReader(open('/tmp/tt/2023-06-20/ufo_sightings.csv')))
c=collections.Counter(r['shape'].strip().capitalize() for r in U if r['country_code']=='US' and r['shape'] not in ('NA','','unknown','other'))
add("A shape’s share of the UFO sightings reported in the US",'People & society','shape',dict(c.most_common(18)),'2023',"Reports to the National UFO Reporting Center; unknown and ‘other’ shapes left out of the answers but counted.",[('National UFO Reporting Center (TidyTuesday)',ttu('2023-06-20'))],total=sum(1 for r in U if r['country_code']=='US' and r['shape'] not in ('NA','')),deck='Halloween')
STN={}
for r in csv.DictReader(open('/tmp/tt/2023-10-10/haunted_places.csv')):STN[r['state']]=STN.get(r['state'],0)+1
add("A state’s share of America’s listed haunted places",'People & society','state',dict(sorted(STN.items(),key=lambda x:-x[1])[:20]),'2023',"Places in the Shadowlands Haunted Places Index.",[('Shadowlands Haunted Places Index (TidyTuesday)',ttu('2023-10-10'))],total=sum(STN.values()),deck='Halloween')
C=list(csv.DictReader(open('/tmp/tt/2023-05-30/centenarians.csv')))
for g,lab in [('female','women'),('male','men')]:
    c=collections.Counter(r['place_of_death_or_residence'] for r in C if r['gender']==g)
    add(f"A country’s share of the 100 oldest {lab} ever verified",'People & society','country',dict(c),'2023',"Where they died or, if still alive, where they live.",[('Wikipedia lists of the oldest people (TidyTuesday)',ttu('2023-05-30'))])
G=list(csv.DictReader(open('/tmp/tt/2024-02-13/gifts_age.csv'),))
for r in G:
    a=r.get('\ufeffAge') or r.get('Age')
    if a not in ('18-24','35-44','65+'):continue
    it={'Sweets':r['Candy'],'Flowers':r['Flowers'],'Jewellery':r['Jewelry'],'Greeting cards':r['GreetingCards'],'An evening out':r['EveningOut'],'Clothes':r['Clothing'],'Gift cards':r['GiftCards']}
    add(f"A gift’s share of the Valentine’s gifts Americans aged {a.replace('-','–')} plan to give",'People & society','gift',{k:float(v) for k,v in it.items()},'2022',"Share of each age group planning to give each gift, scaled so the gifts add up to 100%.",[('National Retail Federation Valentine’s Day survey (TidyTuesday)',ttu('2024-02-13'))])
WB=[('World Bank, population (SP.POP.TOTL)','https://data.worldbank.org/indicator/SP.POP.TOTL')]
print(open('/tmp/ow/pop.csv').readline()[:200])
json.dump(B.Q,open('/tmp/b31.json','w'),ensure_ascii=False)
print(B.commit(version='2026-12-21c'))
print(len(B.Q),collections.Counter(q['cat'] for q in B.Q))
