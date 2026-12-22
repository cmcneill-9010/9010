import json,re,collections,sys
b=json.load(open('/home/claude/art3/bank.json'));Q=b['questions']
Y=r'(\d{4}s?)'
R=[ # (pattern, replacement) applied in order; \g<n> groups
(r'^A song’s share of the weeks (.+?)’s? (?:\d+|ten|twelve) biggest hits spent on the US Hot 100$', 'SONG', 'Among their biggest hits on the US Hot 100.'),
(r'^A programme’s share of the viewers of the UK’s ten most-watched TV broadcasts of '+Y+'$', r'A programme’s share of \1’s top-ten UK TV audiences', None),
(r'^A model’s share of the sales of the UK’s ten best-selling new cars in '+Y+'$', r'A car model’s share of \1’s top-ten UK new-car sales', None),
(r'^A film’s share of the worldwide takings of the '+Y+'’ ten biggest films(?: \(in this dataset\))?$', r'A film’s share of the \1’ top-ten box office', 'Among the biggest films in this dataset.'),
(r'^A film’s share of the worldwide box office takings of the ten biggest films of '+Y+'$', r'A film’s share of \1’s top-ten box office', None),
(r'^A film’s share of the Oscar nominations of the ten most-nominated films at the '+Y+' ceremony$', r'A film’s share of the top-ten nominees’ Oscar nods, \1', None),
(r'^A book’s share of the Goodreads ratings for the 15 most-rated (.+) books$', r'A book’s share of Goodreads ratings for the top 15 \1 books', None),
(r'^An author’s share of the Goodreads ratings for the most-rated (.+) books$', r'An author’s share of Goodreads ratings for \1 books', None),
(r'^An author’s share of the Goodreads ratings for the most-rated books first published (.+)$', r'An author’s share of Goodreads ratings for books from \1', None),
(r'^A book’s share of the Goodreads ratings for the 12 most-rated books first published in '+Y+'$', r'A book’s share of Goodreads ratings for \1’s top 12 books', None),
(r'^A book’s share of the Goodreads ratings for (.+?)’s? (?:\d+ )?most-rated books$', r'A book’s share of Goodreads ratings for \1’s books', 'Among their most-rated books on Goodreads.'),
(r'^(A[n]? [^’]+’s share of) the GDP of (.+?) in '+Y+'$', r'\1 \2’s GDP, \3', None),
(r'^(A[n]? [^’]+’s share of) the GDP of (.+)$', r'\1 \2’s GDP', None),
(r'^(A[n]? [^’]+’s share of) the population of all (?:the )?countries', r'\1 the combined population of countries', None),
(r'^(A[n]? [^’]+’s share of) the population of all ', r'\1 the combined population of all ', None),
(r'^(A[n]? [^’]+’s share of) the population of (.+?) in '+Y+'$', r'\1 \2’s population, \3', None),
(r'^(A[n]? [^’]+’s share of) the population of (.+)$', r'\1 \2’s population', None),
(r'^(A[n]? [^’]+’s share of) the world’s (.+?) in '+Y+'$', r'\1 world \2, \3', None),
(r'^(A[n]? [^’]+’s share of) the world’s ', r'\1 world ', None),
(r'^(A[n]? [^’]+’s share of) all the ', r'\1 all ', None),
]

R2=[
(r'the views of Netflix’s ten most-watched (films|shows|series|programmes) in (\d{4}) \((.+?)\)$', r'Netflix’s top-ten \1 views, \3 \2', None),
(r'the views of Netflix’s ten most-watched (films|shows|series|programmes) in (\d{4})$', r'Netflix’s top-ten \1 views, \2', None),
(r'the cocoa beans in (?:the world’s )?(?:rated|reviewed) craft chocolate bars$', r'beans in rated craft chocolate', None),
(r'^A university’s share of degrees held by winners of the big British literary prizes$', r'A university’s share of big British literary prize winners', 'By degrees held.'),
(r'people in countries that have won the men’s World Cup$', r'people in World Cup-winning countries', 'Men’s World Cup winners.'),
(r'all (?:the )?gold medals ever won in the old Olympic art competitions$', r'old Olympic art-competition golds', None),
(r'all weeks at number one on the Billboard Hot 100$', r'weeks at Hot 100 number one', None),
(r'men’s Wimbledon singles titles in the Open Era$', r'Open-era men’s Wimbledon titles', None),
(r'combined population of all (.+?)’s neighbours$', r'\1’s neighbours’ population', None),
(r'the combined population of (?:all )?countries where (\w+) is an official language$', r'people in \1-speaking countries', 'Countries where {0} is an official language.'),
(r'the land area of all (?:the )?countries where (\w+) is an official language$', r'land in \1-speaking countries', 'Countries where {0} is an official language.'),
(r'the combined population of countries whose currency is called an? (\w+)$', r'people in \1 countries', 'Countries whose currency is called a {0}.'),
(r'the combined population of countries with an? (.+?) coast$', r'people in \1 countries', 'Countries with a {0} coast.'),
(r'the combined population of (?:all )?(?:the )?countries ', r'people in countries ', None),
(r'the combined population of all ', r'people in all ', None),
(r'the land area of all (?:the )?countries ', r'land in countries ', None),
(r'the Oscars won by the ten most-awarded films of the (\d+s)$', r'\1 Oscar wins', 'Among the ten most-awarded films of the decade.'),
(r'all (men|women)’s Grand Slam singles titles in the Open [Ee]ra$', r'Open-era \1’s Grand Slam titles', None),
(r'the (men|women)’s singles titles at (?:the )?(.+?) in the Open era$', r'Open-era \1’s \2 titles', None),
(r'the worldwide box office of the ten biggest films of the (\d+s)$', r'the \1’ top-ten box office', None),
(r'^A film’s share of the worldwide box office of the eight Harry Potter films$', r'A Harry Potter film’s share of the series’ box office', None),
(r'^A film’s share of the worldwide box office of the nine Star Wars Skywalker films$', r'A Skywalker saga film’s share of its box office', None),
(r'^A film’s share of the worldwide box office of the Jurassic Park and Jurassic World films$', r'A Jurassic film’s share of the series’ box office', None),
(r'^A film’s share of the worldwide box office of all 25 Eon James Bond films$', r'A Bond film’s share of the series’ box office', 'All 25 Eon Bond films.'),
(r'the (\w+) medals won by its ten most decorated Olympians$', r'the top ten Olympic \1 medallists’ haul', None),
(r'the medals won by (Team GB|the USA)’s ten most decorated Olympians$', r'\1’s top ten Olympians’ medals', None),
(r'^A show’s share of the Broadway box office of the 12 highest-grossing Broadway shows$', r'A show’s share of Broadway’s top-12 box office', None),
(r'^A Christmas song’s share of all weeks Christmas songs spent in the US Hot 100$', r'A Christmas song’s share of festive Hot 100 weeks', 'All weeks Christmas songs spent in the US Hot 100.'),
(r'^A singer’s share of the weeks Christmas songs spent in the US Hot 100$', r'A singer’s share of festive Hot 100 weeks', 'All weeks Christmas songs spent in the US Hot 100.'),
(r'^An author’s share of the weeks spent on the New York Times fiction bestseller list by the 12 biggest names$', r'An author’s share of NYT fiction bestseller weeks', 'Among the 12 biggest names.'),
(r'^A dictator’s share of the people killed by the 20th century’s nine deadliest dictators$', r'A dictator’s share of deaths under the 20th century’s worst nine', None),
(r'^A club’s share of the combined value of the world’s 30 most valuable football clubs$', r'A club’s share of the top 30 football clubs’ value', None),
(r'^A programme’s share of the viewers of the 20 most-watched UK TV programmes ever$', r'A programme’s share of the UK’s top-20 TV audiences ever', None),
(r'^An author’s share of the books by the 14 most-published authors on Project Gutenberg$', r'An author’s share of Project Gutenberg books', 'Among its 14 most-published authors.'),
(r'^A novel’s share of the weeks spent on the NYT bestseller list by the 15 longest-running novels$', r'A novel’s share of NYT bestseller weeks', 'Among the 15 longest-running novels.'),
(r'^A driver’s share of the pole positions of the 15 drivers with the most poles$', r'A driver’s share of F1 pole positions', 'Among the 15 drivers with the most poles.'),
(r'^An astronaut’s share of the hours spent in space by the 14 most travelled astronauts$', r'An astronaut’s share of hours in space', 'Among the 14 most travelled astronauts.'),
(r'^A driver’s share of the Formula 1 race wins of the 12 winningest drivers$', r'A driver’s share of F1 race wins', 'Among the 12 winningest drivers.'),
(r'^An artist’s share of all Billboard Hot 100 number ones by the ten artists with the most$', r'An artist’s share of Hot 100 number ones', 'Among the ten artists with the most.'),
(r'^An artist’s share of the (\d+s) Billboard Hot 100 number ones, among that decade’s 10 most successful artists$', r'An artist’s share of \1 Hot 100 number ones', 'Among the decade’s ten most successful artists.'),
(r'^An artist’s share of all weeks at US number one held by the 12 biggest chart-toppers$', r'An artist’s share of weeks at US number one', 'Among the 12 biggest chart-toppers.'),
(r'^A songwriter’s share of US number-one hits written by the 12 most successful songwriters$', r'A songwriter’s share of US number-one hits', 'Among the 12 most successful songwriters.'),
(r'^An artist’s share of the Rolling Stone 500 Greatest Albums by the 12 artists with the most entries$', r'An artist’s share of Rolling Stone’s 500 Greatest Albums', 'Among the 12 artists with the most entries.'),
(r'^An author’s share of all weeks on the New York Times fiction best-seller list$', r'An author’s share of NYT fiction bestseller weeks', None),
(r'^A country’s share of the people waiting on an asylum claim in Europe, ', r'A country’s share of Europe’s pending asylum claims, ', None),
(r'Goodreads ratings for the top 15 (.+) books$', r'Goodreads ratings for top \1 books', 'Among the 15 most-rated.'),
(r'^A type of litter’s share of the items fished out of Baltimore harbour by its trash wheels$', r'A litter type’s share of Baltimore’s trash-wheel haul', None),
(r'^A type of life’s share of all species recorded in America’s busiest national parks$', r'A type of life’s share of US national park species', 'In America’s busiest national parks.'),
(r'^A county’s share of all treasure finds reported in England, Wales and Northern Ireland$', r'A county’s share of reported treasure finds', 'England, Wales and Northern Ireland.'),
(r'^A film’s share of Britons who say it’s the most famous film they’ve never seen$', r'A film’s share of Brits’ “famous film I’ve never seen” votes', None),
]
GEN=[(r'\s*\((?:in this dataset|[^)]{3,60})\)$', 'paren'),(r' in '+Y+'$','year'),(r',? among (?:the|its|their) [^,]+$', 'among'),(r', excluding [^,]+$','excl')]
def fix(q):
    s=q['q'];orig=s;extra=[]
    if q.get('method') in ('protoqa','recognition') or q.get('style')=='C':return s,[]
    for pat,rep,note in R:
        if rep=='SONG':
            m=re.match(pat,s)
            n=('A song’s share of '+m.group(1)+('’' if m.group(1).endswith('s') else '’s')+' US Hot 100 weeks') if m else s
        else:n=re.sub(pat,rep,s)
        if n!=s:
            s=n
            if note:extra.append(note)
    for pat,rep,note in R2:
        m=re.search(pat,s)
        if m:
            s=s[:m.start()]+m.expand(rep)+s[m.end():]
            if note:extra.append(note.format(*m.groups()))
    for pat,kind in GEN:
        m=re.search(pat,s)
        if m and kind=='year':
            s=s[:m.start()]+', '+m.group(1);continue
        if m and len(s.split())>9:
            frag=m.group(0).strip(' ,()')
            s=s[:m.start()];extra.append(frag[0].upper()+frag[1:]+'.')
    for pat,rep,note in R2:
        m=re.search(pat,s)
        if m:
            s=s[:m.start()]+m.expand(rep)+s[m.end():]
            if note:extra.append(note.format(*m.groups()))
    s=re.sub(r'\bworld (\d[\d,]* )',r'the \1',s)
    s=re.sub(r'\bworld (most|biggest|largest|tallest|longest|highest|deadliest|busiest|best|top|richest|oldest)\b',r'the world’s \1',s)
    s=s.replace('s’s ','s’ ')
    s=re.sub(r'top-ten (film|show|series|programme)s views',r'top-ten \1 views',s)
    s=re.sub(r'\s+',' ',s).strip()
    s=s.replace(' the the ',' the ')
    return s,extra
BIN={'d65e153cd','df9f0790d','d0d58cf7d','dfce897f4','d1d6c6266','d745501df','d4370916e','dd89c30fa','db7182858','dc3b73b10','d0555d00d','df1360057','de6c9065b','d30bac172','d57d11b08','d80e619ca','d2f068610','d56630dea','d1e394d32'}
binned=[q for q in Q if q['id'] in BIN]
if '--commit' in sys.argv:
    Q[:]=[q for q in Q if q['id'] not in BIN];b['questions']=Q
    json.dump({'reason':'Duplicate of a newer or fuller question, found while tightening wording','questions':binned},open('/home/claude/art3/data/v4_wording_dupes.json','w'),ensure_ascii=False,indent=1)
ch=[];long=[]
for q in Q:
    n,ex=fix(q)
    if n!=q['q']:
        ch.append((q['q'],n,ex))
        if '--commit' in sys.argv:
            q.setdefault('q_orig',q['q']);q['q']=n
            nt=q.get('note','').rstrip()
            for e in ex:
                if e.rstrip('.').lower() not in nt.lower():nt=(nt+' '+e).strip()
            q['note']=nt
    if len(n.split())>13 and q.get('method')!='protoqa':long.append(n)
print('changed',len(ch),'still >13 words',len(long))
import random;random.seed(7)
for a,n,e in random.sample(ch,30):print(f' {a}\n  → {n}  {e if e else ""}')
if '--commit' in sys.argv:json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(long,open('/tmp/long.json','w'),ensure_ascii=False)
