import json, hashlib, copy, re, collections
TOP100="""1|Avatar|2923710708|2009
2|Avengers: Endgame|2799439100|2019
3|Avatar: The Way of Water|2334484620|2022
4|Titanic|2264812968|1997
5|Ne Zha 2|2259822417|2025
6|Star Wars: The Force Awakens|2071310218|2015
7|Avengers: Infinity War|2052415039|2018
8|Spider-Man: No Way Home|1921426073|2021
9|Zootopia 2|1804398962|2025
10|Inside Out 2|1698863816|2024
11|Jurassic World|1671537444|2015
12|The Lion King (2019)|1662020819|2019
13|The Avengers|1520538536|2012
14|Furious 7|1515342457|2015
15|Top Gun: Maverick|1495696292|2022
16|Frozen II|1453683476|2019
17|Barbie|1447138421|2023
18|Avatar: Fire and Ash|1440905854|2025
19|Avengers: Age of Ultron|1405018048|2015
20|The Super Mario Bros. Movie|1360879735|2023
21|Black Panther|1349926083|2018
22|Harry Potter and the Deathly Hallows: Part 2|1342942050|2011
23|Deadpool & Wolverine|1338073645|2024
24|Star Wars: The Last Jedi|1334407706|2017
25|Jurassic World: Fallen Kingdom|1308566455|2018
26|Frozen|1286513286|2013
27|Beauty and the Beast|1266115964|2017
28|Incredibles 2|1243225667|2018
29|The Fate of the Furious|1236009236|2017
30|Iron Man 3|1215577205|2013
31|Minions|1159457503|2015
32|Captain America: Civil War|1155046416|2016
33|Aquaman|1152028393|2018
34|The Lord of the Rings: The Return of the King|1148812312|2003
35|Spider-Man: Far from Home|1132723226|2019
36|Captain Marvel|1131416446|2019
37|Transformers: Dark of the Moon|1123794079|2011
38|Skyfall|1108594137|2012
39|Transformers: Age of Extinction|1105261713|2014
40|Jurassic Park|1103110411|1993
41|The Dark Knight Rises|1085429532|2012
42|Joker|1078958629|2019
43|Star Wars: The Rise of Skywalker|1077022372|2019
44|Toy Story 4|1073841394|2019
45|Toy Story 3|1067316101|2010
46|Pirates of the Caribbean: Dead Man's Chest|1066179747|2006
47|Moana 2|1059242164|2024
48|Rogue One: A Star Wars Story|1058684742|2016
49|Aladdin (2019)|1054304000|2019
50|Pirates of the Caribbean: On Stranger Tides|1046721266|2011
51|Star Wars: The Phantom Menace|1046515409|1999
52|Lilo & Stitch (2025)|1038027526|2025
53|Despicable Me 3|1034800131|2017
54|Harry Potter and the Philosopher's Stone|1029374615|2001
55|Finding Dory|1029266989|2016
56|Zootopia|1025521689|2016
57|Alice in Wonderland|1025468216|2010
58|The Hobbit: An Unexpected Journey|1017453991|2012
59|The Dark Knight|1008477382|2008
60|Jurassic World: Dominion|1001978080|2022
61|The Lion King (1994)|979161632|1994
62|Oppenheimer|975811333|2023
63|Despicable Me 4|972021410|2024
64|Despicable Me 2|970766005|2013
65|The Jungle Book|967724775|2016
66|The Hobbit: The Battle of the Five Armies|962749443|2014
67|Jumanji: Welcome to the Jungle|962544585|2017
68|Pirates of the Caribbean: At World's End|961691209|2007
69|A Minecraft Movie|961187780|2025
70|Harry Potter and the Deathly Hallows: Part 1|960858478|2010
71|The Hobbit: The Desolation of Smaug|959079095|2013
72|Doctor Strange in the Multiverse of Madness|955775804|2022
73|The Lord of the Rings: The Two Towers|944673358|2002
74|Harry Potter and the Order of the Phoenix|942872838|2007
75|Finding Nemo|941637960|2003
76|Harry Potter and the Half-Blood Prince|941056063|2009
77|Minions: The Rise of Gru|940482695|2022
78|Shrek 2|932536239|2004
79|Bohemian Rhapsody|910813521|2018
80|Star Wars: Revenge of the Sith|905595947|2005
81|The Battle at Lake Changjin|902548476|2021
82|Harry Potter and the Goblet of Fire|900435886|2005
83|The Lord of the Rings: The Fellowship of the Ring|896931290|2001
84|Spider-Man 3|887404761|2007
85|Ice Age: Dawn of the Dinosaurs|886686817|2009
86|Harry Potter and the Chamber of Secrets|883386103|2002
87|Spider-Man: Homecoming|880978185|2017
88|Spectre|880707597|2015
89|Ice Age: Continental Drift|877244782|2012
90|The Secret Life of Pets|875698161|2016
91|Batman v Superman: Dawn of Justice|874362803|2016
92|Wolf Warrior 2|870325439|2017
93|Jurassic World Rebirth|869146189|2025
94|The Twilight Saga: Breaking Dawn – Part 2|868590075|2012
95|The Hunger Games: Catching Fire|865011746|2013
96|Guardians of the Galaxy Vol. 2|863764214|2017
97|Black Panther: Wakanda Forever|859208836|2022
98|Inside Out|859076254|2015
99|Venom|856085161|2018
100|Thor: Ragnarok|855301806|2017"""
films=[(r.split('|')[1],int(r.split('|')[2]),int(r.split('|')[3])) for r in TOP100.splitlines()]
dec=collections.Counter(f"{y//10*10}s" for _,_,y in films)
FR=[("Marvel Cinematic Universe",r"Avengers|Black Panther|Iron Man|Captain America|Captain Marvel|Doctor Strange|Deadpool|Guardians|Thor|Spider-Man: (No Way|Far|Homecoming)"),
 ("Star Wars",r"Star Wars|Rogue One"),("Harry Potter",r"Harry Potter"),("Jurassic Park",r"Jurassic"),("Avatar",r"^Avatar"),("Despicable Me and Minions",r"Despicable|Minions"),
 ("Lord of the Rings and The Hobbit",r"Lord of the Rings|Hobbit"),("Pirates of the Caribbean",r"Pirates"),("Toy Story",r"Toy Story"),("Frozen",r"^Frozen"),("Fast & Furious",r"Furious"),
 ("Transformers",r"Transformers"),("Ice Age",r"Ice Age"),("Batman",r"Dark Knight|Batman"),("Zootopia",r"Zootopia"),("Inside Out",r"Inside Out")]
fr=collections.Counter()
for t,_,_ in films:
    for n,rx in FR:
        if re.search(rx,t): fr[n]+=1; break
BOND=[("No Time to Die",758929771),("Spectre",879077344),("Skyfall",1110526981),("Quantum of Solace",591692078),("Casino Royale",594420216),("Die Another Day",431942139),
 ("The World Is Not Enough",361730660),("Tomorrow Never Dies",339504276),("GoldenEye",356429933),("Licence to Kill",156167015),("The Living Daylights",191199996),("A View to a Kill",152627960),
 ("Octopussy",187500000),("For Your Eyes Only",195300000),("Moonraker",210300000),("The Spy Who Loved Me",185400000),("The Man with the Golden Gun",97600000),("Live and Let Die",161800000),
 ("Diamonds Are Forever",115999985),("On Her Majesty's Secret Service",82000000),("You Only Live Twice",111600000),("Thunderball",141200000),("Goldfinger",124900000),("From Russia with Love",78900000),("Dr. No",59566680)]
FRAN={"Marvel Cinematic Universe":32.48,"Star Wars":10.51,"Wizarding World (Harry Potter)":9.56,"Spider-Man":9.0,"James Bond":7.88,"Fast & Furious":7.32,"DC Extended Universe":7.2,"Jurassic Park":6.89,"Avatar":round((2923710708+2334484620+1440905854)/1e9,2),"X-Men":6.08,"The Lord of the Rings":5.89}
DIST={"Walt Disney":1965890585,"Warner Bros.":1891341005,"Universal":1571343617,"Paramount":563517149,"Sony Pictures":556796407,"20th Century Studios":452223943,"Lionsgate":331288139,"A24":231026707,"Focus Features":217958718,"Angel Studios":167944327,"Amazon MGM Studios":123549330,"Neon":104352652,"Searchlight Pictures":73377390,"Fathom Entertainment":52321724,"Sony Pictures Classics":49945605}
DIST_TOTAL=1965890585/0.2255
BOM=("Box Office Mojo, all-time worldwide","https://boxofficemojo.com/alltime/world/")
D={
 "top10":{"q":"A film’s share of the box office of the ten highest-grossing films ever","asOf":"Box Office Mojo, December 2026","unit":"$","note":"Worldwide gross, not adjusted for inflation.","src":[BOM],"items":{t:g for t,g,_ in films[:10]}},
 "frtop":{"q":"A franchise’s share of the 100 highest-grossing films ever","asOf":"Box Office Mojo, December 2026","note":"Films counted per franchise; 'everything else' covers one-offs and smaller series.","src":[BOM],"items":dict(fr),"total":100},
 "fran":{"q":"A franchise’s share of the box office of the 11 biggest film franchises","asOf":"2026","unit":"$bn","note":"Worldwide totals. Ten from Business Insider (Box Office Mojo/The Numbers, June 2026); Avatar added from Box Office Mojo film totals.","src":[("10 most successful movie franchises, Business Insider via AOL","https://www.aol.com/10-most-successful-movie-franchises-131302642.html"),BOM],"items":FRAN},
 "bond":{"q":"A film’s share of the worldwide box office of all 25 Eon James Bond films","asOf":"The Numbers, 2026","unit":"$","note":"Official Eon films, Dr. No to No Time to Die; not inflation-adjusted.","src":[("Box Office History for James Bond Movies, The Numbers","https://www.the-numbers.com/movies/franchise/james-bond")],"items":dict(BOND)},
 "dist":{"q":"A film studio’s share of the 2025 US and Canada box office","asOf":"2025 calendar year","unit":"$","note":"The Numbers market share by distributor; remainder is smaller distributors.","src":[("Market share for each distributor in 2025, The Numbers","https://www.the-numbers.com/market/2025/distributors")],"items":DIST,"total":DIST_TOTAL},
}
ALIAS={"Marvel Cinematic Universe":["MCU","Marvel","Avengers"],"Wizarding World (Harry Potter)":["Harry Potter","Wizarding World"],"Harry Potter":["Wizarding World"],"Fast & Furious":["Fast and Furious","Fast and the Furious","The Fast and the Furious"],
 "Lord of the Rings and The Hobbit":["Lord of the Rings","Hobbit","Middle-earth","LOTR"],"The Lord of the Rings":["Lord of the Rings","LOTR"],"Despicable Me and Minions":["Despicable Me","Minions"],
 "DC Extended Universe":["DCEU","DC"],"Star Wars: The Force Awakens":["The Force Awakens","Force Awakens"],"Avengers: Endgame":["Endgame"],"Avengers: Infinity War":["Infinity War"],
 "Spider-Man: No Way Home":["No Way Home"],"Avatar: The Way of Water":["The Way of Water","Avatar 2"],"Inside Out 2":[],"Jurassic Park":["Jurassic World","Jurassic"],"Pirates of the Caribbean":["Pirates"],
 "Walt Disney":["Disney"],"Warner Bros.":["Warner Brothers","Warner","WB"],"Universal":["Universal Pictures"],"Paramount":["Paramount Pictures"],"Sony Pictures":["Sony","Columbia"],"20th Century Studios":["20th Century Fox","Fox"],
 "Amazon MGM Studios":["Amazon","MGM"],"On Her Majesty's Secret Service":["OHMSS"],"GoldenEye":["Goldeneye"],"Dr. No":["Doctor No"],"Batman":["Dark Knight"]}
for lo in (2000,2010,2020):
    top=[(t,g) for t,g,y in films if lo<=y<lo+10][:10]
    D[f"d{lo}"]={"q":f"A film’s share of the worldwide box office of the ten biggest films of the {lo}s","asOf":"Box Office Mojo, December 2026" if lo==2020 else f"{lo}s","unit":"$","note":"Worldwide gross, not adjusted for inflation."+(" Decade still running." if lo==2020 else ""),"src":[BOM],"items":dict(top)}
def build(bank):
    open('/home/claude/art3/data/v3_boxoffice_2026.json','w').write(json.dumps(D,ensure_ascii=False,indent=1))
    qs=bank['questions']; have={q['q']:q for q in qs}
    proto={k:v for k,v in have["A film’s share of the worldwide box office of the eight Harry Potter films"].items() if k!='items'}
    for k,d in D.items():
        tot=d.get('total') or sum(d['items'].values())
        q=copy.deepcopy(proto); q.update({"q":d['q'],"theme":d['q'],"total":round(tot,2),"unit":d.get('unit',""),"asOf":d['asOf'],"method":"compiled","conf":"high","note":d['note'],
          "src":[{"name":n,"url":u} for n,u in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"broad":True,
          "pool":{"decade":"decade","frtop":"franchise","fran":"franchise","dist":"studio"}.get(k,"film"),
          "items":[{"n":n,"v":float(v),"p":round(v/tot*100,2)} for n,v in sorted(d['items'].items(),key=lambda x:-x[1])]})
        if d['q'] in have: qs[qs.index(have[d['q']])]=q
        else: qs.append(q)
    for k,v in ALIAS.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    bank['version']='2026-12-data-4'
if __name__=='__main__':
    p='/home/claude/art3/bank.json'; b=json.load(open(p)); build(b); json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
    print('questions',len(b['questions']))
    for q in b['questions']:
        if q['q'] in [d['q'] for d in D.values()]: print(len(q['items']),q['q'],'|',[(i['n'],i['p']) for i in q['items']][:6])
