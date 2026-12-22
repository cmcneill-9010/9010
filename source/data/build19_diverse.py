import json, hashlib, copy, pandas as pd
TT="/tmp/tt/"; F="/tmp/dl/"
def ttu(w): return f"https://github.com/rfordatascience/tidytuesday/tree/main/data/{w[:4]}/{w}"
def f538(d): return f"https://github.com/fivethirtyeight/data/tree/master/{d}"
def counts(s,drop=(),ren=None,top=None):
    s=s.dropna().astype(str).str.strip()
    if ren: s=s.map(lambda x:ren.get(x,x))
    v=s.value_counts(); tot=float(v.sum()); v=v[[k for k in v.index if k not in drop]]
    if top: v=v.head(top)
    return {k:float(x) for k,x in v.items()}, tot
Q=[]
def add(key,q,cat,pool,items,total,asof,note,src,partition=True,unit="",broad=True):
    Q.append(dict(key=key,q=q,cat=cat,pool=pool,items=items,total=total,asOf=asof,note=note,src=src,partition=partition,unit=unit,broad=broad))
# --- FiveThirtyEight ---
s=pd.read_csv(F+'steak-survey/steak-risk-survey.csv',encoding='latin1'); c=[x for x in s.columns if 'steak prepared' in x][0]
it,t=counts(s[c].iloc[1:],drop=('Response',)); add('steak',"A steak order’s share of how Americans like their steak","Food & drink","steak order",it,t,"FiveThirtyEight survey, 2014","Asked of steak eaters.",[("FiveThirtyEight steak survey",f538('steak-survey'))])
f=pd.read_csv(F+'flying-etiquette-survey/flying-etiquette.csv',encoding='latin1'); c=[x for x in f.columns if 'recline your seat when you fly' in x][0]
it,t=counts(f[c]); add('recline',"An answer’s share of how often air passengers recline their seat","People & society","answer",it,t,"FiveThirtyEight survey, 2014","US adults who fly; answers: always, usually, about half the time, once in a while, never.",[("FiveThirtyEight flying etiquette survey",f538('flying-etiquette-survey'))])
w=pd.read_csv(F+'weather-check/weather-check.csv'); it,t=counts(w[w.columns[2]],drop=('-',),ren={"A specific website or app (please provide the answer)":"A weather website or app","The default weather app on your phone":"Phone weather app"})
add('weather',"A source’s share of how Americans check the weather","People & society","source",it,t,"FiveThirtyEight survey, 2015","",[("FiveThirtyEight weather check survey",f538('weather-check'))])
d=pd.read_csv(F+'daily-show-guests/daily_show_guests.csv'); it,t=counts(d['Group'],top=12)
add('daily',"A profession’s share of all guests on The Daily Show with Jon Stewart","Film & TV","profession",it,t,"1999–2015","Guests grouped by occupation.",[("FiveThirtyEight Daily Show guests",f538('daily-show-guests'))])
sw=pd.read_csv(F+'star-wars-survey/StarWars.csv',encoding='latin1'); names=["The Phantom Menace","Attack of the Clones","Revenge of the Sith","A New Hope","The Empire Strikes Back","Return of the Jedi"]
r1={names[i]:float((pd.to_numeric(sw.iloc[1:,9+i],errors='coerce')==1).sum()) for i in range(6)}
add('swfav',"A film’s share of Star Wars fans’ votes for the best original six films","Film & TV","Star Wars film",r1,sum(r1.values()),"FiveThirtyEight survey, 2014","Share ranking each film number one.",[("FiveThirtyEight Star Wars survey",f538('star-wars-survey'))])
b=pd.read_csv(F+'biopics/biopics.csv',encoding='latin1'); it,t=counts(b['type_of_subject'],drop=('Other',),top=14)
add('biopic',"A type of person’s share of the subjects of Hollywood biopics","Film & TV","type of person",it,t,"Biopics 1915–2014","'Other' subjects count in the total.",[("FiveThirtyEight biopics",f538('biopics'))])
# --- TidyTuesday ---
g=pd.read_csv(TT+'2023-09-12/global_human_day.csv'); REN={"Sleep & bedrest":"Sleeping","Passive":"Passive leisure (TV, reading, resting)","Meals":"Eating","Social":"Socialising","Schooling & research":"School and study","Hygiene & grooming":"Washing and grooming","Food preparation":"Cooking","Human transportation":"Travelling","Interactive":"Active leisure (games, hobbies, sport)","Allocation":"Admin and shopping","Food growth & collection":"Farming and fishing","Inhabited environment":"Housework","Active recreation":"Exercise"}
it={REN.get(r.Subcategory,r.Subcategory):float(r.hoursPerDay) for r in g.itertuples()}
add('day',"An activity’s share of the average human’s day","People & society","activity",dict(sorted(it.items(),key=lambda x:-x[1])[:14]),24.0,"Global Human Day study, 2023","Average across all people on Earth; 24 hours.",[("The Global Human Day (PNAS), via TidyTuesday",ttu('2023-09-12'))],unit="hours")
a=pd.read_csv(TT+'2021-06-29/animal_rescues.csv'); a['g']=a.animal_group_parent.str.strip().str.capitalize(); it,t=counts(a['g'],drop=('Unknown - domestic animal or pet','Unknown - wild animal','Unknown - heavy livestock animal','Unknown - animal rescue from water','Unknown - animal rescue from below ground'),top=12)
add('lfb',"An animal’s share of all London Fire Brigade animal rescues","UK","animal",it,t,"2009–2021","Unknown animals count in the total.",[("London Fire Brigade animal rescues, via TidyTuesday",ttu('2021-06-29'))])
tr=pd.read_csv(TT+'2026-12-22/treasure.csv'); s2=tr.groupby('Area').n.sum().sort_values(ascending=False)
add('treasure',"A county’s share of all treasure finds reported in England, Wales and Northern Ireland","UK","county",{k.replace('Yorkshire, North','North Yorkshire').replace('Yorkshire, East','East Yorkshire').replace('Wiltshire and Swindon','Wiltshire'):float(v) for k,v in s2.head(14).items()},float(s2.sum()),"1998–2025","Reported under the Treasure Act.",[("Treasure Annual Reports, via TidyTuesday",ttu('2026-12-22'))])
m=pd.read_csv(TT+'2020-09-22/members.csv'); ev=m[(m.peak_name=='Everest')&(m.success==True)]; it,t=counts(ev.citizenship,ren={"USA":"United States","UK":"United Kingdom","S Korea":"South Korea"},top=12)
add('everest',"A nationality’s share of everyone who has summited Everest","Sport","nationality",it,t,"Himalayan Database, to 2019","Counts summit successes, so repeat climbers count each time.",[("The Himalayan Database, via TidyTuesday",ttu('2020-09-22'))])
n=pd.read_csv(TT+'2021-04-20/netflix_titles.csv'); gg=n.listed_in.str.split(', ').explode(); it,t=counts(gg,top=14)
add('netflixg',"A genre’s share of the genre tags across Netflix’s catalogue","Film & TV","genre",it,t,"2021","Titles can carry several genre tags.",[("Netflix titles, via TidyTuesday",ttu('2021-04-20'))])
dp=pd.read_csv(TT+'2021-04-27/departures.csv'); CODE={1:"Died",2:"Ill health",3:"Fired for performance",4:"Fired for legal or ethical reasons",5:"Retired",6:"Left for a new job",7:"Other reasons"}
v=dp.departure_code.map(CODE).dropna().value_counts(); add('ceo',"A reason’s share of why big-company CEOs leave","Money & business","reason",{k:float(x) for k,x in v.items()},float(v.sum()),"S&P 1500 firms, 2000–2018","Gentry et al. CEO dismissal dataset.",[("CEO departures (Gentry et al.), via TidyTuesday",ttu('2021-04-27'))])
rp=pd.read_csv(TT+'2026-04-07/repairs.csv',low_memory=False); it,t=counts(rp.category,drop=('Other',),ren={"Household appliances electric":"Electrical household appliances","Household appliances non-electric":"Non-electric household items","Display and sound equipment":"TVs, screens and audio","Computer equipment / phones":"Computers and phones","Clocks / alarm clocks":"Clocks","Tools electric":"Power tools","Tools non-electric":"Hand tools","Textile":"Clothes and textiles","Toys electric":"Electric toys","Toys non-electric":"Toys"})
add('repair',"A type of item’s share of everything brought to repair cafés","People & society","type of item",it,t,"2015–2026","Mostly Dutch and British repair cafés.",[("Repair Café data, via TidyTuesday",ttu('2026-04-07'))])
lk=pd.read_csv(TT+'2026-05-12/links.csv'); ci=pd.read_csv(TT+'2026-05-12/cities.csv').set_index('id'); L=lk.join(ci[['country']],on='source').join(ci[['country']],on='target',rsuffix='_t')
uk=pd.concat([L[L.country=='United Kingdom'].country_t, L[L.country_t=='United Kingdom'].country]); uk=uk[uk!='United Kingdom']; it,t=counts(uk,ren={"United States of America":"United States"},top=14)
add('twins',"A country’s share of the twin towns of British cities","UK","country",it,t,"2026","Twinning and sister-city links of UK cities.",[("Twinned cities, via TidyTuesday",ttu('2026-05-12'))])
# --- UK and big media from the web ---
add('grocer',"A supermarket’s share of Britain’s grocery market","UK","supermarket",{"Tesco":28.1,"Sainsbury's":15.5,"Asda":11.6,"Aldi":10.6,"Lidl":8.4,"Morrisons":8.4,"Co-op":5.1,"Iceland":2.3},100.0,"12 weeks to 19 April 2026","Kantar Worldpanel take-home grocery share; other grocers make up the rest.",[("Lidl ties with Morrisons, Grocery Gazette (Kantar data)","https://www.grocerygazette.co.uk/2026/04/28/lidl-record-share-morrisons/")],partition=False,unit="%")
AP={"Heathrow":84462,"Gatwick":42769,"Manchester":32061,"Stansted":29758,"Luton":17769,"Edinburgh":16970,"Birmingham":13660,"Bristol":10833,"Glasgow":8205,"Belfast International":6677,"Liverpool John Lennon":5611,"Newcastle":5480,"Leeds Bradford":4447,"East Midlands":3956,"London City":3738}
add('airports',"An airport’s share of all UK air passengers","UK","airport",{k:float(v) for k,v in AP.items()},299351.0,"2025","CAA terminal passengers, thousands.",[("CAA airport data 2025","https://www.caa.co.uk/Documents/Download/24006/5e4b38df-f940-4834-ab26-724a2b84c6a1/17473")])
CAR={"Volkswagen":178607,"BMW":122723,"Ford":118998,"Kia":113436,"Audi":111115,"Hyundai":93124,"Toyota":90126,"Nissan":90102,"Mercedes-Benz":89267,"MG":85155}
add('cars',"A car brand’s share of all new cars sold in the UK","UK","car brand",{k:float(v) for k,v in CAR.items()},2020520.0,"2025","SMMT new car registrations.",[("SMMT 2025 registrations, Car Dealer Magazine","https://cardealermagazine.co.uk/chinese-brands-drove-growth-as-legacy-carmakers-lead-2025-new-car-market/321173")])
ST={"London Liverpool Street":98.0,"London Waterloo":70.4,"London Paddington":69.9,"Tottenham Court Road":68.1,"London Bridge":54.7,"London Victoria":53.8,"Stratford":51.5,"Farringdon":50.2,"Bond Street":42.8,"London Euston":40.2}
add('stations',"A station’s share of passengers at Britain’s ten busiest railway stations","UK","station",ST,sum(ST.values()),"April 2024 to March 2025","ORR entries and exits, millions.",[("ORR estimates of station usage 2024-25","https://www.orr.gov.uk/search-news/london-liverpool-street-takes-top-spot-third-year-running")])
SP={"Bruno Mars":129.7,"Rihanna":116.5,"The Weeknd":116.3,"Justin Bieber":112.4,"Taylor Swift":106.7,"Lady Gaga":100.4,"Drake":94.9,"Coldplay":94.3,"Ariana Grande":93.5,"Bad Bunny":92.5,"Shakira":90.6,"Katy Perry":88.2,"Michael Jackson":86.9,"David Guetta":82.7,"Maroon 5":80.5}
add('spotify',"An artist’s share of the monthly Spotify listeners of the 15 biggest artists","Music","artist",SP,sum(SP.values()),"14 October 2026","Monthly listeners, millions.",[("List of most-streamed artists on Spotify (Wikipedia)","https://en.wikipedia.org/wiki/List_of_most-streamed_artists_on_Spotify")])
YT={"MrBeast":530,"T-Series":317,"Cocomelon":203,"SET India":190,"Vlad and Niki":151,"Stokes Twins":151,"Kids Diana Show":139,"KIMPRO":135,"Like Nastya":134,"Alejo Igoa":127,"Zee Music Company":123,"WWE":114,"Goldmines":111,"PewDiePie":109,"Sony SAB":106}
add('youtube',"A channel’s share of the subscribers of the 15 biggest YouTube channels","Film & TV","YouTube channel",{k:float(v) for k,v in YT.items()},float(sum(YT.values())),"December 2026","Subscribers, millions.",[("List of most-subscribed YouTube channels (Wikipedia)","https://en.wikipedia.org/wiki/List_of_most-subscribed_YouTube_channels")])
ALIAS={"Sainsbury's":["Sainsburys"],"Co-op":["Coop","Co-operative"],"London Liverpool Street":["Liverpool Street"],"London Waterloo":["Waterloo"],"London Paddington":["Paddington"],"London Bridge":["London Bridge"],"London Victoria":["Victoria"],"London Euston":["Euston"],
 "Liverpool John Lennon":["Liverpool"],"Mercedes-Benz":["Mercedes"],"Volkswagen":["VW"],"Cocomelon":["Cocomelon - Nursery Rhymes"],"The Empire Strikes Back":["Empire Strikes Back","Episode V"],"A New Hope":["Star Wars","Episode IV"],"Return of the Jedi":["Episode VI"],"The Phantom Menace":["Episode I"],
 "Medium rare":["medium-rare"],"Medium Well":["medium-well"],"Well":["well done","well-done"],"Phone weather app":["phone app","weather app"]}
def build(bank):
    open('/home/claude/art3/data/v3_diverse_2026.json','w').write(json.dumps(Q,ensure_ascii=False,indent=1))
    qs=bank['questions']; have={q['q']:q for q in qs}; proto={k:v for k,v in qs[0].items() if k!='items'}
    for d in Q:
        tot=d['total']; items=[{"n":k,"v":v,"p":round(v/tot*100,2) if d['partition'] else v} for k,v in d['items'].items()]
        items.sort(key=lambda x:-x['p'])
        if len(items)<5: print('SKIP <5',d['q']); continue
        q=copy.deepcopy(proto); q.update({"cat":d['cat'],"q":d['q'],"theme":d['q'],"pool":d['pool'],"structure":"partition" if d['partition'] else "poll","unit":d['unit'],"total":round(tot,2),
          "asOf":d['asOf'],"method":"dataset","conf":"high","note":d['note'],"src":[{"name":n,"url":u} for n,u in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"deck":"Random","w":1,"broad":d['broad'],"items":items})
        if d['q'] in have: qs[qs.index(have[d['q']])]=q
        else: qs.append(q)
    for k,v in ALIAS.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    bank['version']='2026-12-data-6'
if __name__=='__main__':
    p='/home/claude/art3/bank.json'; b=json.load(open(p)); build(b); json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
    print('questions',len(b['questions']))
    for d in Q:
        q=[x for x in b['questions'] if x['q']==d['q']][0]; print(len(q['items']),q['cat'],'|',q['q'],'|',[(i['n'],i['p']) for i in q['items'][:4]])
