import json,re,collections,statistics as st
p='/home/claude/art3/bank.json'; b=json.load(open('/home/claude/art3/bank.pre_cull.json')); Q=b['questions']; cut={}
def drop(q,why): cut.setdefault(q['id'],(q,why))
YR=re.compile(r'(?<![–\-\d])\b(1[0-9]\d\d|20\d\d)\b(?![–\-]\d)')
FAMOUS_AUTH={'J.K. Rowling','J.R.R. Tolkien','Jane Austen','Charles Dickens','Stephen King','Agatha Christie','George Orwell','Roald Dahl','Terry Pratchett','George R.R. Martin','Dan Brown','Neil Gaiman','Margaret Atwood','William Shakespeare','C.S. Lewis','Ernest Hemingway','F. Scott Fitzgerald','John Steinbeck','Mark Twain','Paulo Coelho','Haruki Murakami','John Grisham','James Patterson','Nicholas Sparks','Jodi Picoult','Lee Child','Dr. Seuss','Rick Riordan','Suzanne Collins','Stephenie Meyer','John Green','Michael Crichton','Douglas Adams','Philip Pullman','Ken Follett','Bill Bryson','Sophie Kinsella','Nick Hornby','Thomas Hardy','Oscar Wilde','Leo Tolstoy','Arthur Conan Doyle','Lewis Carroll','Ian Fleming','Enid Blyton','Jacqueline Wilson','Anthony Horowitz','Khaled Hosseini','Malcolm Gladwell','Colleen Hoover','Sarah J. Maas','Sally Rooney','Hilary Mantel','Kazuo Ishiguro','Ian McEwan','Gillian Flynn','Cassandra Clare','Lemony Snicket','Isaac Asimov','Ray Bradbury','Aldous Huxley','Frank Herbert','Brandon Sanderson','Anne Rice','Diana Gabaldon','Victor Hugo','Fyodor Dostoyevsky','Charlotte Brontë','Daphne du Maurier','John le Carré','Toni Morrison','Gabriel García Márquez','Jules Verne','H.G. Wells','Kurt Vonnegut','Zadie Smith','Virginia Woolf','Alexandre Dumas','Robert Jordan','Jim Butcher','Philippa Gregory','Ann M. Martin'}
ANCHOR={1500,1600,1700,1820,1850,1870,1900,1913,1929,1938,1950,1960,1970,1973,1980,1990}
for q in Q:
    t=q['q']; ps=[i['p'] for i in q['items']]; vs=[i['v'] for i in q['items'] if isinstance(i.get('v'),(int,float))]
    if len(q['items'])<7: drop(q,'fewer than 7 answers'); continue
    # --- lessons from the bin
    if q.get('pool','').lower() in ('day','weekday','month','day of the week') or re.match(r'A (day of the week|weekday|month)’s share',t): drop(q,'bin lesson: fixed set of answers (days, months)'); continue
    if re.search(r'share of the population of (the EU|the G7|the G20 countries|the BRICS countries|ASEAN|NATO|OPEC|the Arab League|the eurozone)|NATO’s combined population',t): drop(q,'bin lesson: membership-club population'); continue
    if vs and sum(vs)<=40 and all(float(v).is_integer() for v in vs):
        c=collections.Counter(vs); 
        if max(c.values())>=len(vs)/2: drop(q,'bin lesson: tiny tallies with lots of ties'); continue
    if q.get('pool','').lower() in ('decade',) or re.match(r'A decade’s share',t): drop(q,'bin lesson: decade-of-X'); continue
    if re.search(r'letter names|Prime Meridian|drive on the left|seaplane|heliport|medium-sized airports|whose name|regnal|flavour’s share|texture',t,re.I): drop(q,'bin lesson: contrived grouping or descriptor'); continue
    if 'counted back in time' in q.get('note','') : drop(q,'bin lesson: today’s members counted back in time'); continue
    # --- year review
    yrs=[int(y) for y in YR.findall(t)]
    if yrs:
        y=min(yrs); keep=True
        if y>=1995: keep=True
        elif 'World Cup' in t: keep=True
        elif q['cat']=='History & politics' and y in ANCHOR: keep=True
        elif re.search(r'GDP|population|economy|people in|CO₂',t) and y in ANCHOR: keep=True
        elif re.search(r'(Premier League|La Liga|Serie A|Bundesliga|Ligue 1)$',t) and y>=1995: keep=True
        else: keep=False
        if not keep: drop(q,f'year review: {y} is hard to place'); continue
Q2=[q for q in Q if q['id'] not in cut]
# --- obscurity score
NICHE={'subgenre','writer','location','test site','province','astronaut','volcano','paint colour','password type','ufo shape','dog breed','pet name','surname','subject area','studio','bean origin','company','birth country','university','nationality','country of origin','host country','f1 team','genre','language'}
def score(q):
    t=q['q']; s=0
    if q.get('pool','').lower() in NICHE: s+=2
    m=re.search(r'for (.+?)’s (\d+ )?most-rated books',t)
    if m and m.group(1) not in FAMOUS_AUTH: s+=3
    if re.search(r'Top 10 chart places|weeks at No\. 1|bestseller list for novels first listed',t): s+=2
    if re.search(r'Erasmus|refugees by|UFO|Seattle|Simpsons|Bob Ross|ultra-trail|Spotify’s genre|Gutenberg|Super Bowl ads|haunted|plastic|Roman emperors|launches in the|sent into space',t): s+=2
    if re.search(r'constructors’ points|pole positions',t): s+=1
    if re.search(r'(La Liga|Serie A|Bundesliga|Ligue 1)$',t): s+=1
    yrs=[int(y) for y in YR.findall(t)]
    if yrs and min(yrs)<2005: s+=1
    if sum(len(i['n']) for i in q['items'])/len(q['items'])>24: s+=1
    if q.get('broad'): s-=2
    return s
sc=sorted(Q2,key=lambda q:-score(q)); n=round(len(Q2)*0.10)
for q in sc[:n]: drop(q,f'obscurity cut (score {score(q)})')
keep=[q for q in Q if q['id'] not in cut]
for q in keep: q['w']=1
b['questions']=keep; b['version']='2026-12-data-15'
json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
rep=[{'q':q['q'],'cat':q['cat'],'why':w} for q,w in cut.values()]
json.dump(rep,open('/home/claude/art3/data/v4_cull_2026-12-21.json','w'),ensure_ascii=False,indent=0)
print('cut',len(cut),'kept',len(keep)); print(collections.Counter(w.split(':')[0] for _,w in cut.values()))
print(sorted(collections.Counter(q['cat'] for q in keep).items(),key=lambda x:x[1]))
