import csv,json,re,collections,sys
sys.path.insert(0,'/home/claude/data')
from qlib import Builder
G='/tmp/gb/src/'
books={r['goodreads_book_id']:r for r in csv.DictReader(open(G+'books.csv'))}
tags={r['tag_id']:r['tag_name'] for r in csv.DictReader(open(G+'tags.csv'))}
bt=collections.defaultdict(list)
for r in csv.DictReader(open(G+'book_tags.csv')):bt[r['goodreads_book_id']].append((tags.get(r['tag_id'],''),int(r['count'])))
GEN={'fantasy':['fantasy'],'science fiction':['science-fiction','sci-fi'],'crime and mystery':['mystery','crime','mysteries'],'thriller':['thriller','thrillers','suspense'],'romance':['romance'],'horror':['horror'],'historical fiction':['historical-fiction'],'young adult':['young-adult','ya'],'classic':['classics','classic'],'non-fiction':['non-fiction','nonfiction'],'memoir and biography':['memoir','biography','autobiography'],'children’s':['childrens','children','children-s-books','kids'],'dystopian':['dystopian','dystopia'],'comedy':['humor','humour','comedy','funny']}
def title(r):
    t=re.sub(r'\s*\([^)]*#[^)]*\)\s*$','',r['title']).strip()
    t=t.replace("Sorcerer's Stone","Philosopher's Stone");t=re.sub(r'\s*\([^)]*\)\s*$','',t)
    if ':' in t and len(t)>28:t=t.split(':')[0].strip()
    return t
member=collections.defaultdict(list)
for gid,r in books.items():
    ALLG={k for v in GEN.values() for k in v}
    ts=[x for x in sorted(bt[gid],key=lambda x:-x[1]) if x[0] in ALLG]
    if not ts:continue
    mx=ts[0][1]
    for g,keys in GEN.items():
        if any(n in keys and c>=0.35*mx for n,c in ts):member[g].append(r)
B=Builder('v4_book_genres_2026-12-21')
SRC=[('goodbooks-10k (Zygmunt Zając): Goodreads ratings and shelf tags','https://github.com/zygmuntz/goodbooks-10k')]
out=[]
def ok(items,tot):
    ps=[v/tot*100 for v in items.values()]
    return len(ps)>=6 and max(ps)<=60
for g,L in member.items():
    tot=sum(int(r['work_ratings_count']) for r in L)
    bk={};seen=set()
    for r in sorted(L,key=lambda r:-int(r['work_ratings_count'])):
        t=title(r)
        if t.lower() in seen:continue
        seen.add(t.lower());bk[t]=int(r['work_ratings_count'])
        if len(bk)==15:break
    au=collections.Counter()
    for r in L:au[r['authors'].split(',')[0].strip()]+=int(r['work_ratings_count'])
    top=dict(au.most_common(15))
    qa=f"An author’s share of the Goodreads ratings for its most-rated {g} books"
    qa=qa.replace("its most-rated","the most-rated")
    if ok(top,tot):B.add(qa,'Books','author',top,'2017',f"Ratings across all editions for every {g} book among Goodreads’ 10,000 most-rated, going by readers’ shelf tags.",SRC,total=tot);out.append((qa,top,tot))
    qb=f"A book’s share of the Goodreads ratings for the 15 most-rated {g} books"
    t2=sum(bk.values())
    if ok(bk,t2):B.add(qb,'Books','book',bk,'2017',f"Ratings across all editions; genre from readers’ Goodreads shelf tags.",SRC,total=t2);out.append((qb,bk,t2))
for q,it,t in out:
    s=sorted(it.items(),key=lambda x:-x[1])
    print(q[:80],'|',len(member[re.sub(r'.*most-rated (.*) books','\\1',q)]),'|',', '.join(f"{k} {v/t*100:.0f}" for k,v in s[:6]))
json.dump([o[0] for o in out],open('/tmp/gb/qs.json','w'))
if '--commit' in sys.argv:print(B.commit(version='2026-12-21g'))
