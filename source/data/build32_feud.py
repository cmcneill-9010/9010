import json,re,hashlib,collections
C=json.load(open('/tmp/pq/cands.json'))
pick=[l.split('|') for l in open('/home/claude/data/pq_pick.txt').read().strip().split('\n')]
raw={}
for f in ['/tmp/pq/src/data/train/train.jsonl','/tmp/pq/src/data/dev/dev.scraped.jsonl']:
    for l in open(f):
        r=json.loads(l);raw[r['metadata']['id']]=r
CAT={'F':'Food & drink','H':'Home & family life','W':'Work & jobs','N':'Science & nature','T':'Film & TV','M':'Music','S':'Sport','G':'Geography','O':'Habits & opinions','X':'Money & business','R':'Travel & transport'}
UK=[(r'\bfrench fries\b|\bfries\b','chips'),(r'\bpotato chips\b','crisps'),(r'\bchips\b','crisps'),(r'\bcandy\b','sweets'),(r'\bcandies\b','sweets'),(r'\bcookies\b','biscuits'),(r'\bcookie\b','biscuit'),(r'\bmovies\b','films'),(r'\bmovie\b','film'),(r'\bvacation\b','holiday'),(r'\bapartment\b','flat'),(r'\btrash\b|\bgarbage\b','rubbish'),(r'\bsoccer\b','football'),(r'\bmom\b|\bmommy\b','mum'),(r'\bsneakers\b','trainers'),(r'\bjello\b','jelly'),(r'\bcell ?phone\b','mobile phone'),(r'\bflashlight\b','torch'),(r'\bdiapers?\b','nappies'),(r'\bfaucet\b','tap'),(r'\bzucchini\b','courgette'),(r'\beggplant\b','aubergine'),(r'\bcilantro\b','coriander'),(r'\bgasoline\b','petrol'),(r'\bgas station\b','petrol station'),(r'\btv\b','TV'),(r'\bcolor\b','colour'),(r'\bcolors\b','colours'),(r'\bfavorite\b','favourite'),(r'\bmailman\b','postman'),(r'\bmail\b','post'),(r'\bpants\b','trousers'),(r'\bsweater\b','jumper'),(r'\bcop\b','police officer'),(r'\bcops\b','police'),(r'\bstroller\b','pushchair'),(r'\bgrill\b','barbecue'),(r'\bsoda\b','fizzy drink'),(r'\bpop\b','fizzy drink'),(r'\bband-?aids?\b','plasters'),(r'\bgum\b','chewing gum'),(r'\bstore\b','shop'),(r'\bshopping mall\b','shopping centre'),(r'\bmall\b','shopping centre'),(r'\btrucks?\b','lorry'),(r'\bpurse\b','handbag'),(r'\bwallet\b','wallet'),(r'\btrunk\b','boot'),(r'\bhood\b','bonnet'),(r'\bwindshield\b','windscreen'),(r'\bsidewalk\b','pavement'),(r'\bfall\b','autumn'),(r'\bpopsicles?\b','ice lolly'),(r'\bcotton candy\b','candyfloss'),(r'\bteeter.?totter\b','seesaw'),(r'\bmath\b','maths'),(r'\byard\b','garden'),(r'\bgrandma\b','gran'),(r'\bbathroom\b','toilet'),(r'\brestroom\b','toilet'),(r'\bbangs\b','fringe'),(r'\bsuspenders\b','braces'),(r'\bparking lot\b','car park'),(r'\bcar seat\b','car seat'),(r'\bthanksgiving\b','Thanksgiving'),(r'\brefrigerator\b','fridge'),(r'\bcouch\b','sofa'),(r'\bdresser\b','chest of drawers'),(r'\bstove\b','cooker'),(r'\bfilm theater\b|\bmovie theater\b|\btheater\b','cinema'),(r'\bjewelry\b','jewellery'),(r'\bshoveling\b','shovelling snow'),(r'\bsledding\b','sledging'),(r'\bhorseback riding\b','horse riding'),(r'\bpreperation\b','preparation'),(r'\bshuttering\b','stuttering'),(r'\bmis pronunciation\b','mispronouncing'),(r'\bpinapple\b','pineapple'),(r'\bpalmtree\b','palm tree'),(r'\bsemi lorry\b','lorry'),(r'\bsemi\b','lorry'),(r'\bvacuum cleaner\b','hoover'),(r'\bcarnival\b','funfair'),(r'\bdrapes\b','curtains'),(r'\bgas\b','petrol'),(r'\bamerica\b','America')]
FIX={'Ymca':'YMCA','Tv':'TV','Bbq':'BBQ','Atm':'ATM','Cd':'CD','Cds':'CDs','Dvd':'DVD','Dvds':'DVDs','Ipod':'iPod','Ufo':'UFO','Mri':'MRI','Abba':'ABBA'}
SMALL={'a','an','and','the','of','in','on','at','to','for','by','or','with','de'}
def tcase(s):
    w=s.split();return ' '.join(x if (i and x.lower() in SMALL) else x[:1].upper()+x[1:] for i,x in enumerate(w))
def ukify(s):
    s=s.strip()
    for a,b in UK:s=re.sub(a,b,s,flags=re.I)
    s=s[:1].upper()+s[1:]
    s=re.sub(r'\bi\b','I',s)
    s=' '.join(FIX.get(w,w) for w in s.split())
    return s
Q=[];al={}
for idx,text,cat in pick:
    id,_,_=C[int(idx)];r=raw[id]
    cl=sorted(r['answers']['clusters'].values(),key=lambda c:-c['count'])
    items={};als={};NAMEY=re.search(r'film|singer|character|star|celebrity|actor|artist|show|song|duo|brand|country|state|cheese|dance|play|icon|animal from',text,re.I)
    tot=sum(c['count'] for c in cl if c['count']>0)
    groups=[]
    for c in cl:
        if c['count']<=0:continue
        nm=[ukify(a) for a in c['answers']]
        if NAMEY:nm=[tcase(x) for x in nm]
        g=groups[-1] if groups else None
        if g and c['count']==g['n'] and (tot>110 or any(x.lower() in y.lower() or y.lower() in x.lower() for x in nm for y in g['names'])):
            g['names']+=nm
        else:groups.append({'n':c['count'],'names':nm})
    for g in groups:
        ns=list(dict.fromkeys(g['names']))
        wc=collections.Counter(w for x in ns for w in set(x.lower().split()))
        best=sorted(ns,key=lambda x:(-max(wc[w] for w in x.lower().split()),len(x)))[0]
        extra=[]
        if '/' in best:
            parts=[p.strip() for p in best.split('/') if p.strip()];best=parts[0][:1].upper()+parts[0][1:];extra=parts[1:]
        if best in items:items[best]+=g['n'];continue
        items[best]=g['n'];als[best]=[x for x in ns+extra if x!=best]
    if sum(items.values())>105:continue
    if len(items)<6:continue
    qq='We asked 100 people: '+text[0].lower()+text[1:]
    if not qq.rstrip().endswith(('?','.','!','"')):pass
    Q.append(dict(id='fd'+hashlib.md5(id.encode()).hexdigest()[:8],pq=id,q=qq,cat=CAT[cat],items=items,als=als,christ=bool(re.search(r'christmas|santa|turkey',text,re.I)),hallo=bool(re.search(r'halloween|vampire',text,re.I))))
json.dump(Q,open('/tmp/pq/feud.json','w'),ensure_ascii=False)
print(len(Q),collections.Counter(q['cat'] for q in Q))
import random;random.seed(5)
for q in random.sample(Q,14):print(q['q'],'|',', '.join(f"{k} {v}" for k,v in q['items'].items()))

B=json.load(open('/home/claude/art3/bank.json'));qs=B['questions'];have={q['id'] for q in qs};proto={k:v for k,v in qs[0].items() if k!='items'}
n=0
for d in Q:
    if d['id'] in have:continue
    its=sorted([{"n":k,"v":v,"p":float(v)} for k,v in d['items'].items()],key=lambda x:-x['p'])
    near=sum(1 for i in its if abs(i['p']-10)<=5)
    q=dict(proto);q.update({"id":d['id'],"q":d['q'],"theme":d['q'],"cat":d['cat'],"pool":"answer","structure":"partition","unit":"people","total":100,"asOf":"","method":"protoqa","conf":"speculative","note":"Feud classic (speculative): answers from a US Family Feud survey of 100 people, via ProtoQA question "+d['pq']+". A rough guide, not hard data.","src":[{"name":"ProtoQA (Boratko et al., 2020), CC BY 4.0: Family Feud survey of 100 people","url":"https://github.com/iesl/protoqa-data"}],"deck":"Christmas" if d['christ'] else ("Halloween" if d['hallo'] else ""),"w":1,"broad":True,"diff":"easy" if near>=3 else ("medium" if near else "hard"),"style":"A","pq":d['pq'],"items":its})
    qs.append(q);n+=1
    for k,v in d['als'].items():
        v=[x for x in v if x and x.lower()!=k.lower()]
        if v:
            cur=B['aliases'].get(k,[]);B['aliases'][k]=cur+[x for x in v if x not in cur][:8]
B['version']='2026-12-21d'
json.dump(B,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(Q,open('/home/claude/art3/data/v4_feud_classics_2026-12-21.json','w'),ensure_ascii=False)
print('added',n,'bank',len(qs))
