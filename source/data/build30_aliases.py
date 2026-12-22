import json,collections,re,unicodedata
b=json.load(open('/home/claude/art3/bank.json'));A=b['aliases'];Q=b['questions']
def nz(s):
    s=unicodedata.normalize('NFD',str(s));s=''.join(c for c in s if unicodedata.category(c)!='Mn').lower().replace('&','and');s=re.sub(r'^the\s+','',s);return re.sub(r'[^a-z0-9]','',s)
# 1. clean non-breaking spaces in names
fixed=0
for q in Q:
    for it in q['items']:
        n2=re.sub(r'\s+',' ',it['n'].replace('\xa0',' ')).strip()
        if n2!=it['n']:it['n']=n2;fixed+=1
names=collections.Counter(i['n'] for q in Q for i in q['items'])
M={ # manual nicknames and short forms
'Manchester United':['Man Utd','Man United','United','MUFC'],'Manchester City':['Man City','City','MCFC'],'Tottenham Hotspur':['Spurs','Tottenham'],'Wolverhampton Wanderers':['Wolves'],'Aston Villa':['Villa'],'Nottingham Forest':['Forest','Notts Forest'],'Newcastle United':['Newcastle','Toon'],'West Ham United':['West Ham','Hammers'],'Brighton & Hove Albion':['Brighton'],'Leeds United':['Leeds'],'Leicester City':['Leicester'],'Arsenal':['Gunners'],'Sheffield Wednesday':['Wednesday','Sheff Wed'],'Sheffield United':['Sheff Utd','Blades'],'Queens Park Rangers':['QPR'],'West Bromwich Albion':['West Brom','WBA'],'Blackburn Rovers':['Blackburn'],'Bolton Wanderers':['Bolton'],'Celtic':['Celtic FC'],'Rangers':['Rangers FC','Gers'],'Bayern Munich':['Bayern','FC Bayern'],'Paris Saint-Germain':['PSG','Paris SG'],'Real Madrid':['Real','Madrid'],'Barcelona':['Barca','Barça','FC Barcelona'],'Internazionale':['Inter','Inter Milan'],'Inter Milan':['Inter','Internazionale'],'AC Milan':['Milan'],'Juventus':['Juve'],'Borussia Dortmund':['Dortmund','BVB'],'Atlético Madrid':['Atletico','Atleti'],
'Great Britain':['GB','Britain','Team GB','UK','United Kingdom'],'United Kingdom':['UK','Britain','GB','Great Britain'],'United States':['USA','US','America','United States of America'],
'Strictly Come Dancing':['Strictly'],'The Great British Bake Off':['Bake Off','GBBO','Great British Bake Off'],"I'm a Celebrity... Get Me Out of Here!":["I'm a Celeb","I'm a Celebrity",'Im a Celeb'],"Britain's Got Talent":['BGT'],'Coronation Street':['Corrie'],'EastEnders':['Eastenders','Enders'],'The X Factor':['X Factor'],'Doctor Who':['Dr Who'],
'Gas':['Natural gas','Gas power'],'Hydro':['Hydroelectric','Hydropower','Hydro power'],'Bioenergy':['Biomass','Biofuels','Bio energy'],'Wind':['Wind power','Wind farms'],'Solar':['Solar power','Solar panels'],'Coal':['Coal power'],'Nuclear':['Nuclear power'],'Oil':['Petroleum'],
'Red Bull':['Red Bull Racing'],'Mercedes':['Merc','Mercedes-AMG'],'Volkswagen Golf':['VW Golf','Golf'],'Volkswagen Polo':['VW Polo','Polo'],'Mercedes-Benz A-Class':['A Class','A-Class','Merc A Class'],'BMW 3 Series':['3 Series'],
'Athina 2004':['Athens 2004','Athens'],'Moskva 1980':['Moscow 1980','Moscow'],'Antwerpen 1920':['Antwerp 1920','Antwerp'],'London 2012':['London'],'Beijing 2008':['Beijing'],'Sydney 2000':['Sydney'],'Rio de Janeiro 2016':['Rio 2016','Rio'],'Barcelona 1992':['Barcelona'],'Atlanta 1996':['Atlanta'],'Tokyo 1964':['Tokyo'],
'Bosnia & Herzegovina':['Bosnia','Bosnia and Herzegovina'],'Côte d’Ivoire':['Ivory Coast',"Cote d'Ivoire"],'West Germany':['FRG','Germany (West)'],'East Germany':['GDR','DDR'],'Soviet Union':['USSR','Soviets'],'Czechoslovakia':['Czecho'],
'Sub-Saharan Africa':['Africa'],'Latin America and Caribbean':['Latin America','South America'],'East Asia and Pacific':['East Asia','Asia Pacific'],'Europe and Central Asia':['Europe'],'North America':['America'],
'Lamb and goat':['Lamb','Goat'],'Lamb & Goat':['Lamb','Goat'],'Poultry':['Chicken'],'Soybeans':['Soya','Soy'],'Milk - inc. cheese':['Milk','Dairy','Cheese'],'Wheat and Wheat Products':['Wheat','Bread'],'Nuts inc. Peanut Butter':['Nuts','Peanuts','Peanut butter'],
'Equestrianism':['Equestrian','Horse riding','Show jumping','Dressage'],'Canoeing':['Canoe','Kayaking','Canoe/kayak'],'Football':['Soccer'],'Ice Hockey':['Hockey (ice)'],'Hockey':['Field hockey'],
'Walt Disney':['Disney'],'Warner Bros.':['Warner Brothers','Warners','Warner'],'Sony Pictures':['Sony','Columbia'],'20th Century Fox':['Fox','Twentieth Century Fox'],'Paramount Pictures':['Paramount'],'Universal Pictures':['Universal'],
'Juan Fangio':['Fangio','Juan Manuel Fangio'],'Sergio Pérez':['Checo','Perez'],'Michael Schumacher':['Schumi'],
}
US={'California':'CA','Texas':'TX','New York':'NY','Florida':'FL','Illinois':'IL','Pennsylvania':'PA','Ohio':'OH','Massachusetts':'MA','Michigan':'MI','New Jersey':'NJ','Virginia':'VA','North Carolina':'NC','Washington':'WA','Georgia':'GA'}
added=collections.Counter()
def add(n,al,why):
    if n not in names:return
    cur=A.setdefault(n,[]);ks={nz(x) for x in cur}|{nz(n)}
    for x in al:
        if nz(x) and nz(x) not in ks:cur.append(x);ks.add(nz(x));added[why]+=1
for n,al in M.items():add(n,al,'manual')
for n,ab in US.items():add(n,[ab],'us states')
# 3. surnames for people pools, only when the surname is unique across the whole bank
PP=re.compile(r'driver|player|actor|actress|artist|singer|author|Olympian|athlete|manager|presenter|character|winner|scorer|cyclist|golfer|boxer',re.I)
people=set()
for q in Q:
    if PP.search(q['pool']):
        for it in q['items']:
            w=it['n'].split()
            if 2<=len(w)<=3 and all(x[:1].isupper() for x in w):people.add(it['n'])
sur=collections.defaultdict(set)
for p in people:sur[nz(p.split()[-1])].add(p)
allnames={nz(n) for n in names}
for s,ps in sur.items():
    if len(ps)==1 and len(s)>=4 and s not in allnames:
        p=next(iter(ps));add(p,[p.split()[-1]],'surnames')
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'manual':M,'us':US,'added':dict(added),'nbsp_fixed':fixed},open('/home/claude/art3/data/v4_aliases_2026-12-21.json','w'),ensure_ascii=False,indent=1)
print('nbsp fixed',fixed,'added',dict(added),'alias entries',len(A))
