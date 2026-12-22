import json, hashlib, copy, pandas as pd, re
TT="/tmp/tt/"
def ttu(w): return f"https://github.com/rfordatascience/tidytuesday/tree/main/data/{w[:4]}/{w}"
Q=[]
def add(q,cat,pool,items,asOf,note,src,total=None,part=True,deck="Nature"):
    Q.append(dict(q=q,cat=cat,pool=pool,items={k:float(v) for k,v in items.items()},total=float(total if total else sum(items.values())),asOf=asOf,note=note,src=src,part=part,deck=deck))
# ---------- FILM & TV ----------
BOND={"Sean Connery":["Dr. No","From Russia with Love","Goldfinger","Thunderball","You Only Live Twice","Diamonds Are Forever"],"George Lazenby":["On Her Majesty's Secret Service"],
 "Roger Moore":["Live and Let Die","The Man with the Golden Gun","The Spy Who Loved Me","Moonraker","For Your Eyes Only","Octopussy","A View to a Kill"],"Timothy Dalton":["The Living Daylights","Licence to Kill"],
 "Pierce Brosnan":["GoldenEye","Tomorrow Never Dies","The World Is Not Enough","Die Another Day"],"Daniel Craig":["Casino Royale","Quantum of Solace","Skyfall","Spectre","No Time to Die"]}
G={"No Time to Die":758929771,"Spectre":879077344,"Skyfall":1110526981,"Quantum of Solace":591692078,"Casino Royale":594420216,"Die Another Day":431942139,"The World Is Not Enough":361730660,"Tomorrow Never Dies":339504276,"GoldenEye":356429933,"Licence to Kill":156167015,"The Living Daylights":191199996,"A View to a Kill":152627960,"Octopussy":187500000,"For Your Eyes Only":195300000,"Moonraker":210300000,"The Spy Who Loved Me":185400000,"The Man with the Golden Gun":97600000,"Live and Let Die":161800000,"Diamonds Are Forever":115999985,"On Her Majesty's Secret Service":82000000,"You Only Live Twice":111600000,"Thunderball":141200000,"Goldfinger":124900000,"From Russia with Love":78900000,"Dr. No":59566680}
add("A Bond actor’s share of the worldwide box office of all 25 Eon Bond films","Film & TV","Bond actor",{a:sum(G[f] for f in fs) for a,fs in BOND.items()},"The Numbers, 2026","Not adjusted for inflation.",[("Box Office History for James Bond Movies, The Numbers","https://www.the-numbers.com/movies/franchise/james-bond")],deck="Person")
TV=[("EastEnders",30.15),("EastEnders",28.00),("Coronation Street",26.65),("Live Aid",24.50),("Only Fools and Horses",24.35),("EastEnders",24.30),("Royal Variety Performance",24.20),("EastEnders",24.15),("To the Manor Born",23.95),("Miss World",23.76),("EastEnders",23.55),("EastEnders",23.18),("Panorama",22.78),("Royal Variety Performance",22.66),("This Is Your Life",22.22),("Sunday Night at the London Palladium",21.89),("The Benny Hill Show",21.67),("Dallas",21.60),("Coronation Street",21.60),("Eurovision Song Contest",21.56)]
it={};[it.__setitem__(k,it.get(k,0)+v) for k,v in TV]
add("A programme’s share of the viewers of the 20 most-watched UK TV programmes ever","Film & TV","TV programme",it,"BARB/Wikipedia, 2026","Entertainment and drama broadcasts (sport and news excluded); EastEnders has six of the 20.",[("List of most watched television broadcasts in the UK (Wikipedia)","https://en.wikipedia.org/wiki/List_of_most_watched_television_broadcasts_in_the_United_Kingdom")],deck="Object")
n=pd.read_csv(TT+'2021-04-20/netflix_titles.csv'); d=(n.release_year//10*10).astype(int).astype(str)+'s'; v=d.value_counts()
add("A decade’s share of the films and shows on Netflix (by release year)","Film & TV","decade",{k:x for k,x in v.items() if x>=40},"Netflix catalogue, 2021","Older decades make up the small remainder.",[("Netflix titles, via TidyTuesday",ttu('2021-04-20'))],total=v.sum(),deck="Object")
mg=pd.read_csv(TT+'2024-10-29/monster_movie_genres.csv'); v=mg.genres.value_counts()
add("A genre’s share of the genre tags on monster movies","Film & TV","genre",dict(v.head(12)),"IMDb monster movies, 2024","Films can carry several genres.",[("Monster movies (IMDb), via TidyTuesday",ttu('2024-10-29'))],total=v.sum(),deck="Object")
# ---------- NATURE ----------
BAR=[("The biomass distribution on Earth, Bar-On et al., PNAS 2018","https://pmc.ncbi.nlm.nih.gov/articles/6016768")]
add("A kingdom of life’s share of all living things on Earth by mass","Science & nature","life form",{"Plants":450,"Bacteria":70,"Fungi":12,"Archaea":7,"Protists":4,"Animals":2,"Viruses":0.2},"2018","Gigatonnes of carbon.",BAR)
add("An animal group’s share of the mass of all animals on Earth","Science & nature","animal group",{"Arthropods (insects, crustaceans, spiders)":1.2,"Fish":0.7,"Worms (annelids)":0.2,"Molluscs":0.2,"Livestock":0.1,"Jellyfish and corals (cnidarians)":0.1,"Humans":0.06,"Roundworms (nematodes)":0.02,"Wild mammals":0.007,"Wild birds":0.002},"2018","Gigatonnes of carbon; arthropods combine land and sea.",BAR)
BW={"House Sparrow":3.57,"Blue Tit":3.12,"Starling":2.23,"Woodpigeon":2.21,"Blackbird":1.68,"Great Tit":1.58,"Robin":1.50,"Goldfinch":1.38,"Magpie":1.32,"Long-tailed Tit":1.19,"Jackdaw":0.86,"Feral Pigeon":0.86,"Chaffinch":0.80,"Coal Tit":0.76,"Collared Dove":0.72,"Dunnock":0.71,"Carrion Crow":0.69,"Greenfinch":0.33,"Wren":0.27,"Great Spotted Woodpecker":0.11}
add("A bird’s share of the birds counted in the RSPB Big Garden Birdwatch","UK","garden bird",BW,"January 2026","Average per garden for the top 20 species.",[("RSPB Big Garden Birdwatch 2026 top 20, Vantage Point","https://vantagepointmag.co.uk/?p=84258"),("RSPB results","https://www.rspb.org.uk/whats-happening/big-garden-birdwatch/results")])
nps=pd.read_csv(TT+'2024-10-08/most_visited_nps_species_data.csv',low_memory=False); v=nps.CategoryName.value_counts()
REN={"Vascular Plant":"Flowering plants, ferns and trees","Non-vascular Plant":"Mosses and liverworts","Spider/Scorpion":"Spiders and scorpions","Slug/Snail":"Slugs and snails","Other Non-vertebrates":"Other invertebrates","Chromista":"Algae and water moulds"}
add("A type of life’s share of all the species recorded in America’s busiest national parks","Science & nature","type of life",{REN.get(k,k):x for k,x in v.head(13).items()},"US National Park Service, 2024","The 15 most-visited national parks.",[("NPSpecies, via TidyTuesday",ttu('2024-10-08'))],total=v.sum())
sp=pd.read_csv(TT+'2021-12-07/spiders.csv'); v=sp.family.value_counts()
FAM={"Salticidae":"Jumping spiders","Linyphiidae":"Money spiders","Araneidae":"Orb weavers","Gnaphosidae":"Ground spiders","Theridiidae":"Cobweb spiders","Lycosidae":"Wolf spiders","Thomisidae":"Crab spiders","Oonopidae":"Goblin spiders","Pholcidae":"Daddy long-legs spiders","Agelenidae":"Funnel weavers","Sparassidae":"Huntsman spiders","Zodariidae":"Ant spiders"}
add("A spider family’s share of all known spider species","Science & nature","spider family",{FAM[k]:v[k] for k in FAM},"World Spider Catalog, 2021","Around 50,000 species in 129 families.",[("World Spider Catalog, via TidyTuesday",ttu('2021-12-07'))],total=v.sum())
th=pd.read_csv(TT+'2020-08-18/threats.csv'); v=th[th.threatened==1].threat_type.value_counts(); v=v[v.index!='Unknown']
add("A threat’s share of what drove plant species extinct","Science & nature","threat",dict(v.head(11)),"IUCN Red List, 2020","500 extinct plant species; unknown causes count in the total.",[("Extinct plants (IUCN), via TidyTuesday",ttu('2020-08-18'))],total=th[th.threatened==1].shape[0])
tw=pd.read_csv(TT+'2024-03-05/trashwheel.csv'); c={"Cigarette butts":"CigaretteButts","Plastic bottles":"PlasticBottles","Crisp and sweet wrappers":"Wrappers","Polystyrene":"Polystyrene","Plastic bags":"PlasticBags","Glass bottles":"GlassBottles","Sports balls":"SportsBalls"}
add("A type of litter’s share of the items fished out of Baltimore harbour by its trash wheels","Science & nature","litter",{k:tw[v2].sum() for k,v2 in c.items()},"2014–2023","Counted items only (not by weight).",[("Mr. Trash Wheel, via TidyTuesday",ttu('2024-03-05'))])
# ---------- LITERATURE ----------
BS={"Harry Potter":600,"Goosebumps":400,"Perry Mason":300,"Diary of a Wimpy Kid":290,"Berenstain Bears":260,"Choose Your Own Adventure":250,"Sweet Valley High":250,"The Railway Series (Thomas the Tank Engine)":201,"Noddy":200,"Nancy Drew":200,"San-Antonio":200,"Robert Langdon":200,"Geronimo Stilton":180,"Percy Jackson":180,"The Baby-sitters Club":172,"Twilight":160,"Star Wars":160,"American Girl":160,"Little Critter":150,"Peter Rabbit":150,"Fifty Shades":150,"Chicken Soup for the Soul":130,"Clifford the Big Red Dog":129,"Frank Merriwell":125,"Dirk Pitt":120,"Musashi":120,"The Chronicles of Narnia":120,"Mr. Men":120,"SAS":120}
add("A series’ share of the sales of the 29 best-selling book series","Books","book series",BS,"Wikipedia, 2026","Approximate copies sold, millions; series over 100 million.",[("List of best-selling books (Wikipedia)","https://wikiwand.com/en/articles/List_of_book_series")],deck="Object")
BK=["UK","UK","Trinidad and Tobago","UK","UK","South Africa","UK","UK","UK","UK","UK","UK","UK","UK","Australia","South Africa","UK","New Zealand","UK","UK","Australia","UK","UK","Nigeria","Sri Lanka","UK","Ireland","UK","UK","UK","India","UK","South Africa","Canada","Australia","Canada","Australia","UK","Ireland","India","Ireland","India","UK","UK","UK","UK","New Zealand","Australia","Jamaica","United States","United States","UK","UK","Canada","UK","South Africa","Sri Lanka","Ireland","UK"]
v=pd.Series(BK).value_counts()
add("A country’s share of all Booker Prize winners","Books","country",{("United Kingdom" if k=="UK" else k):x for k,x in v.items()},"1969–2024","Joint winners each count; dual nationals counted by first-listed country.",[("Booker Prize winners, KidzSearch (from Wikipedia)","https://wiki.kidzsearch.com/wiki/Booker_Prizes_Winners")],deck="World")
h=pd.read_csv(TT+'2025-11-18/holmes.csv'); h['w']=h.text.fillna('').str.split().str.len(); v=h.groupby('book').w.sum().sort_values(ascending=False)
add("A book’s share of all the words in the Sherlock Holmes stories","Books","Sherlock Holmes book",dict(v),"Conan Doyle’s complete canon","Four novels and five story collections.",[("The Complete Sherlock Holmes, via TidyTuesday",ttu('2025-11-18'))],deck="Object")
ALIAS={"Arthropods (insects, crustaceans, spiders)":["Arthropods","Insects","Bugs","Crustaceans"],"Worms (annelids)":["Worms","Earthworms","Annelids"],"Jellyfish and corals (cnidarians)":["Jellyfish","Corals","Cnidarians"],"Roundworms (nematodes)":["Nematodes","Roundworms"],
 "Flowering plants, ferns and trees":["Plants","Trees","Vascular plants","Flowers"],"Daddy long-legs spiders":["Daddy long legs","Cellar spiders"],"Money spiders":["Sheet weavers"],"Crisp and sweet wrappers":["Wrappers","Crisp packets"],
 "The Railway Series (Thomas the Tank Engine)":["Thomas the Tank Engine","Railway Series","Thomas"],"Robert Langdon":["Da Vinci Code","Dan Brown"],"Percy Jackson":["Percy Jackson & the Olympians"],"Sean Connery":["Connery"],"Roger Moore":["Moore"],"Daniel Craig":["Craig"],"Pierce Brosnan":["Brosnan"],"Timothy Dalton":["Dalton"],"George Lazenby":["Lazenby"],"Great Spotted Woodpecker":["Woodpecker"],"Woodpigeon":["Wood pigeon","Pigeon"]}
def build(bank):
    open('/home/claude/art3/data/v3_ftv_nature_lit.json','w').write(json.dumps(Q,ensure_ascii=False,indent=1))
    qs=bank['questions']; have={q['q']:q for q in qs}; proto={k:v for k,v in qs[0].items() if k!='items'}
    for d in Q:
        tot=d['total']; items=sorted([{"n":k,"v":v,"p":round(v/tot*100,2)} for k,v in d['items'].items()],key=lambda x:-x['p'])
        assert len(items)>=5,d['q']
        q=copy.deepcopy(proto); q.update({"q":d['q'],"theme":d['q'],"cat":d['cat'],"pool":d['pool'],"structure":"partition","unit":"","total":round(tot,3),"asOf":d['asOf'],"method":"dataset","conf":"high","note":d['note'],
          "src":[{"name":a,"url":b} for a,b in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"deck":d['deck'],"w":1,"broad":True,"items":items})
        if d['q'] in have: qs[qs.index(have[d['q']])]=q
        else: qs.append(q)
    for k,v in ALIAS.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    bank['version']='2026-12-data-8'
if __name__=='__main__':
    p='/home/claude/art3/bank.json'; b=json.load(open(p)); build(b); json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':')); print('questions',len(b['questions']))
    for d in Q:
        q=[x for x in b['questions'] if x['q']==d['q']][0]; print(len(q['items']),q['cat'],'|',q['q'],'|',[(i['n'][:22],i['p']) for i in q['items'][:4]])
