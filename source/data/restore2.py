import json,re
old={q['q']:q for q in json.load(open('bank.pre_simplify.json'))['questions']}
add=json.load(open('/tmp/restore.json'))
for n in ["Bruno Mars","Bee Gees","Britney Spears","Harry Styles"]:
    q=old.get(f"A song’s share of {n}’ US Hot 100 weeks")
    if q:add.append(q)
add=[q for q in add if q['q']!="A record company’s share of all Billboard Hot 100 number ones"]
S=[(r"^A book’s share of Goodreads ratings for (.+?)’s? books$",lambda m:f"A {m[1].replace('Arthur Conan Doyle','Conan Doyle').replace('William Shakespeare','Shakespeare')} book’s share of his Goodreads ratings"),
(r"^An author’s share of Project Gutenberg’s poetry$","An author’s share of free classic poetry e-books"),
(r"^An author’s share of Project Gutenberg’s science fiction and fantasy$","An author’s share of free classic sci-fi and fantasy e-books"),
(r"^An author’s share of Project Gutenberg’s (.+?) books$",r"An author’s share of free classic \1 e-books"),
(r"^A country’s share of Nobel laureates in (\w+)$",lambda m:f"A country’s share of Nobel {m[1].capitalize()} winners"),
(r"^A birth country’s share of the Nobel Prizes won in the (\d+s)$",r"A country’s share of Nobel Prize winners in the \1"),
(r"^A country’s share of the oldest (men|women) ever verified$",r"A country’s share of the oldest \1 ever"),
(r"^A country’s share of the refugees hosted in Europe, 2022$","A country’s share of refugees living in Europe"),
(r"^A player’s share of Open-era (.+) titles$",r"A player’s share of \1 titles since 1968"),
(r"^A country’s share of all Olympic medals in (.+)$",r"A country’s share of Olympic \1 medals"),
(r"^A country’s share of all men’s World Cup top-four finishes$","A country’s share of men’s World Cup top-four places"),
(r"^A club’s share of all ","A club’s share of "),
(r"^An athlete’s share of the top ten Olympic swimming medallists’ haul$","An athlete’s share of the top ten Olympic swimmers’ medals"),
(r"^An athlete’s share of the top ten Olympic gymnastics medallists’ haul$","An athlete’s share of the top ten Olympic gymnasts’ medals"),
(r"^An athlete’s share of the top ten Olympic athletics medallists’ haul$","An athlete’s share of the top ten Olympic track and field medallists’ medals"),
(r"^A country’s share of London Marathon (men|women) wins$",r"A country’s share of London Marathon \1’s wins"),
(r"^A sport’s share of (.+?)’s? Summer Olympic medals$",lambda m:f"A sport’s share of {m[1]}{'’' if m[1].endswith('s') else '’s'} Olympic medals"),
(r"^A country’s share of all (Summer|Winter) Olympic gold medals$",r"A country’s share of \1 Olympic gold medals"),
(r"^A food’s share of the kilos of staple foods eaten in (.+)$",r"A staple food’s share of what \1 eats"),
(r"^A food’s share of everything the average person in France eats, by weight$","A food’s share of what the French eat, by weight"),
(r"^A food’s share of everything the average person in Japan eats, by weight$","A food’s share of what the Japanese eat, by weight"),
(r"^A food’s share of the carbon footprint of the average diet in China$","A food’s share of the Chinese diet’s carbon footprint"),
(r"^A food’s share of the carbon footprint of the average diet in Japan$","A food’s share of the Japanese diet’s carbon footprint"),
(r"^A food’s share of the carbon footprint of the average diet in Mexico$","A food’s share of the Mexican diet’s carbon footprint"),
(r"^A brand’s share of instant ramen from China$","A brand’s share of rated Chinese instant noodles"),
(r"^A brand’s share of instant ramen from Thailand$","A brand’s share of rated Thai instant noodles"),
(r"^A cheese family’s share of the cheeses made in United States$","A cheese type’s share of American cheeses"),
(r"^A cheese family’s share of the cheeses made in Canada$","A cheese type’s share of Canadian cheeses"),
(r"^A gift’s share of the Valentine’s gifts Americans aged 18–24 plan to give$","A gift’s share of young Americans’ Valentine’s gifts"),
(r"household budget$","household spending"),
(r"^A country’s share of all (\w+) on (.+) flags$",r"A country’s share of the \1 on \2 flags"),
(r"^A colour’s share of all former Soviet Union’s flags put together$","A colour’s share of ex-Soviet countries’ flags"),
(r"^A colour’s share of all (NATO|ASEAN|BRICS countries|eurozone)’s? flags put together$",lambda m:f"A colour’s share of {m[1].replace(' countries','')} flags"),
(r"^A colour’s share of all (.+) flags put together$",r"A colour’s share of \1 flags"),
(r"^A country’s share of people in all the Andean countries$","A country’s share of the people in the Andean countries"),
(r"^A country’s share of people in all the OPEC countries$","A country’s share of the people in OPEC countries"),
(r"^A country’s share of people in Russian-speaking countries$","A country’s share of the Russian-speaking world’s people"),
(r"^A country’s share of people in countries the Danube flows through$","A country’s share of the people in countries on the Danube"),
(r"^A country’s share of people in countries that border only one other country$","A country’s share of the people in countries with one neighbour"),
(r"^A country’s share of people in countries that have won Eurovision$","A country’s share of the people in Eurovision-winning countries"),
(r"^A country’s share of people in countries that won independence from (France|Spain)$",lambda m:f"A country’s share of the people in former {'French' if m[1]=='France' else 'Spanish'} colonies"),
(r"^A country’s share of people in countries whose flag features a weapon$","A country’s share of the people in countries with a weapon on their flag"),
(r"^A country’s share of people in countries beginning with (\w)$",r"A country’s share of the people in countries starting with \1"),
(r"^A country’s share of people in ","A country’s share of the people in "),
(r"^A country’s share of the Middle East \(Western Asia\)’s land area$","A country’s share of the Middle East’s land"),
(r"land area$","land"),(r"South-East Asia’s GDP$","South-East Asia’s economy"),
(r"towns’ twins abroad$","towns’ twin towns"),(r"large airports$","big airports"),
(r"^A country’s share of world (fortresses|palaces)$",r"A country’s share of the world’s \1"),
(r"^A country’s share of the (\w+)’s neighbours’ population$",r"A country’s share of the people in \1’s neighbours"),
(r"^An outcome’s share of (cats|dogs) leaving a big-city shelter$",r"An outcome’s share of \1 leaving a big shelter"),
(r"^A phase of flight’s share of all bird strikes on big US airlines$","A flight stage’s share of US plane bird strikes"),
(r"^A genre’s share of the genre tags on Netflix TV shows$","A genre’s share of Netflix TV shows"),
(r"^A studio’s share of Hollywood’s (\w+) films$",r"A studio’s share of Hollywood \1 films"),
(r"^A programme’s share of the (\d+s)’ top-ten UK TV audiences$",r"A show’s share of the \1’ biggest UK TV audiences"),
(r"^A franchise’s share of the box office of the 11 biggest film franchises$","A film series’ share of the 11 biggest series’ box office"),
(r"^A film’s share of the 2000s’ top-ten Oscar nominations$","A film’s share of the 2000s’ top ten for Oscar nominations")]
NOTE={'Goodreads':'Ratings on Goodreads.','Project Gutenberg':'From Project Gutenberg, the free e-book library of out-of-copyright classics.','Summer Olympic':'Summer Olympics only.','Open-era':'Open era, since 1968.','big-city':'From a big US city animal shelter (Long Beach, California).','big US airlines':'Strikes reported by big US airlines.','birth country':'By country of birth.','2022':'End of 2022.'}
b=json.load(open('bank.json'));have={q['q'] for q in b['questions']}
out=[]
for q in add:
    o=q['q'];t=o
    for p,r in S:
        t2=re.sub(p,r,t)
        if t2!=t:t=t2
    q=dict(q);q.setdefault('q_orig',o);q['q']=t
    note=q.get('note') or ''
    for k,v in NOTE.items():
        if k.lower() in o.lower() and k.lower() not in t.lower() and v.lower() not in note.lower():note=(v+' '+note).strip()
    q['note']=note
    if t in have:print('DUP',t);continue
    have.add(t);out.append(q)
for q in out:print(q['q'])
b['questions']+=out
json.dump(b,open('bank.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),len(b['questions']))
