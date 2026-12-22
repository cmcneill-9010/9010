import json
old={q['q']:q for q in json.load(open('bank.pre_simplify.json'))['questions']}
b=json.load(open('bank.json'));cur={q['id'] for q in b['questions']}
A=lambda s:s.replace("'","’")
L="""Whitney Houston|Rihanna|Lady Gaga|Bruno Mars|Eminem|Prince|Stevie Wonder|Bee Gees|Britney Spears|Justin Bieber|Katy Perry|Coldplay|Fleetwood Mac|Billy Joel|Celine Dion|Bon Jovi|Harry Styles|Dua Lipa|One Direction"""
R=[f"A song's share of {x}{'' if x.endswith('s') else chr(39)+'s'} US Hot 100 weeks" for x in L.split('|')]
R=[r.replace("Bee Gees's","Bee Gees'").replace("Britney Spears's","Britney Spears'").replace("Harry Styles's","Harry Styles'") for r in R]
R+="""An author's share of Goodreads ratings for science fiction books
An author's share of Goodreads ratings for historical fiction books
An author's share of Goodreads ratings for non-fiction books
An author's share of Goodreads ratings for memoir and biography books
An author's share of Goodreads ratings for young adult books
An author's share of Goodreads ratings for horror books
A book's share of Goodreads ratings for Charles Dickens' books
A book's share of Goodreads ratings for William Shakespeare's books
A book's share of Goodreads ratings for C.S. Lewis' books
A book's share of Goodreads ratings for Dan Brown's books
A book's share of Goodreads ratings for Ian Fleming's books
A book's share of Goodreads ratings for Dr. Seuss' books
A book's share of Goodreads ratings for George R.R. Martin's books
A book's share of Goodreads ratings for Arthur Conan Doyle's books
An author's share of Project Gutenberg's poetry
An author's share of Project Gutenberg's plays and performing arts books
An author's share of Project Gutenberg's humour books
An author's share of Project Gutenberg's travel books
An author's share of Project Gutenberg's philosophy books
An author's share of Project Gutenberg's nature books
An author's share of Project Gutenberg's art books
An author's share of Project Gutenberg's war history books
An author's share of Project Gutenberg's science fiction and fantasy
An author's share of Project Gutenberg's crime and mystery books
An author's share of Project Gutenberg's French books
An author's share of Project Gutenberg's German books
A country's share of Nobel laureates in medicine
A country's share of Nobel laureates in chemistry
A country's share of Nobel laureates in economics
A birth country's share of the Nobel Prizes won in the 1950s
A birth country's share of the Nobel Prizes won in the 1980s
A country's share of the oldest men ever verified
A country's share of the oldest women ever verified
A country's share of World's Fair visitors
A country's share of the refugees hosted in Europe, 2022
A country's share of the languages spoken in Asia
A country's share of the languages spoken in Europe
A world region's share of world languages
A player's share of Open-era women's US Open titles
A player's share of Open-era women's French Open titles
A player's share of Open-era women's Australian Open titles
A player's share of Open-era men's French Open titles
A player's share of Open-era men's US Open titles
A country's share of all Olympic medals in judo
A country's share of all Olympic medals in fencing
A country's share of all Olympic medals in sailing
A country's share of all Olympic medals in table tennis
A country's share of all Olympic medals in water polo
A country's share of all Olympic medals in hockey
A country's share of all men's World Cup top-four finishes
A club's share of all Copa del Rey wins
A club's share of all German Cup (DFB-Pokal) wins
A club's share of all League Cup wins
A club's share of all Scottish League Cup wins
A club's share of all UEFA Cup and Europa League wins
A club's share of all FA Cup final appearances
An athlete's share of the top ten Olympic swimming medallists' haul
An athlete's share of the top ten Olympic gymnastics medallists' haul
An athlete's share of the top ten Olympic athletics medallists' haul
A country's share of London Marathon men wins
A country's share of London Marathon women wins
A sport's share of Brazil's Summer Olympic medals
A sport's share of Canada's Winter Olympic medals
A sport's share of Cuba's Summer Olympic medals
A sport's share of Hungary's Summer Olympic medals
A sport's share of India's Summer Olympic medals
A sport's share of Netherlands' Summer Olympic medals
A sport's share of New Zealand's Summer Olympic medals
A sport's share of France's Summer Olympic medals
A sport's share of Germany's Winter Olympic medals
A country's share of all Summer Olympic gold medals
A country's share of all Winter Olympic gold medals
A food's share of the kilos of staple foods eaten in France
A food's share of the kilos of staple foods eaten in Germany
A food's share of the kilos of staple foods eaten in Brazil
A food's share of the kilos of staple foods eaten in Australia
A food's share of the kilos of staple foods eaten in Spain
A food's share of the kilos of staple foods eaten in Egypt
A food's share of the kilos of staple foods eaten in Kenya
A food's share of the kilos of staple foods eaten in Iceland
A food's share of everything the average person in France eats, by weight
A food's share of everything the average person in Japan eats, by weight
A food's share of the carbon footprint of the average diet in China
A food's share of the carbon footprint of the average diet in Japan
A food's share of the carbon footprint of the average diet in Mexico
A brand's share of instant ramen from China
A brand's share of instant ramen from Thailand
A cuisine's share of the restaurants in Brooklyn
A cuisine's share of the restaurants in Queens
A drink's share of men's favourite coffee orders
A drink's share of women's favourite coffee orders
A cheese family's share of the cheeses made in United States
A cheese family's share of the cheeses made in Canada
A gift's share of the Valentine's gifts Americans aged 18–24 plan to give
Government spending's share of a country's economy
Imports' share of a country's economy
Investment's share of a country's economy
Booze and tobacco's share of a country's household budget
Jobless young people's share of a country's young workforce
Out-of-pocket payments' share of a country's health spending
Private insurance's share of a country's health spending
A car maker's share of new US car models in the 1990s
A country's share of all red on Asia's flags
A country's share of all blue on Asia's flags
A country's share of all green on Asia's flags
A country's share of all red on the Americas' flags
A country's share of all blue on the Americas' flags
A country's share of all green on the Americas' flags
A country's share of all white on Asia's flags
A country's share of all yellow on Asia's flags
A country's share of all black on Asia's flags
A country's share of all white on the Americas' flags
A country's share of all yellow on the Americas' flags
A country's share of all black on the world's flags
A country's share of all orange on the world's flags
A country's share of all white on Oceania's flags
A colour's share of all Southern Europe's flags put together
A colour's share of all Northern Europe's flags put together
A colour's share of all West Africa's flags put together
A colour's share of all the Balkans' flags put together
A colour's share of all NATO's flags put together
A colour's share of all ASEAN's flags put together
A colour's share of all eurozone's flags put together
A colour's share of all former Soviet Union's flags put together
A colour's share of all French-speaking countries' flags put together
A colour's share of all BRICS countries' flags put together
A colour's share of all South Asia's flags put together
A colour's share of all Southern Africa's flags put together
A country's share of people in countries beginning with M
A country's share of people in countries beginning with A
A country's share of people in North Sea countries
A country's share of people in Red Sea countries
A country's share of people in Persian Gulf countries
A country's share of people in all the Andean countries
A country's share of people in all the OPEC countries
A country's share of people in Russian-speaking countries
A country's share of people in countries the Danube flows through
A country's share of people in countries named after a person
A country's share of people in countries named after a river
A country's share of people in countries that border only one other country
A country's share of people in countries that have won Eurovision
A country's share of people in countries that won independence from France
A country's share of people in countries that won independence from Spain
A country's share of people in countries whose flag features a weapon
A country's share of people in franc countries
A country's share of people in peso countries
A country's share of the Caribbean's land area
A country's share of the Middle East (Western Asia)'s land area
A country's share of Northern Europe's land area
A country's share of South-East Asia's GDP
A country's share of West Africa's land area
A country's share of French towns' twins abroad
A country's share of German towns' twins abroad
A country's share of Japanese towns' twins abroad
A country's share of Europe's large airports
A country's share of Asia's large airports
A country's share of world fortresses
A country's share of world palaces
A country's share of the France's neighbours' population
A country's share of the Brazil's neighbours' population
A country's share of the Turkey's neighbours' population
A country's share of the Iran's neighbours' population
An energy source's share of Spain's electricity
An energy source's share of Sweden's electricity
An energy source's share of Canada's electricity
An energy source's share of Australia's electricity
An energy source's share of Ireland's electricity
An energy source's share of Italy's electricity
An energy source's share of Norway's electricity
An energy source's share of the Netherlands' electricity
An energy source's share of Switzerland's electricity
An energy source's share of Mexico's electricity
An energy source's share of South Korea's electricity
An energy source's share of Indonesia's electricity
An energy source's share of Morocco's electricity
A country's share of Europe's solar power
A country's share of Asia's solar power
A country's share of Africa's hydro power
A country's share of the Americas' hydro power
A country's share of Asia's CO₂ emissions
A country's share of South America's CO₂ emissions
Wild land's share of a country's land
Pasture's share of a country's land
Cropland's share of a country's land
Irrigated land's share of a country's land
An outcome's share of cats leaving a big-city shelter
An outcome's share of dogs leaving a big-city shelter
A phase of flight's share of all bird strikes on big US airlines
A film's share of 1940s Oscar wins
A film's share of 1950s Oscar wins
A film's share of 1970s Oscar wins
A film's share of 2020s Oscar wins
A film's share of the 1970s' top-ten box office
A film's share of the 2020s' top-ten box office
A record company's share of all Billboard Hot 100 number ones
A genre's share of the genre tags on Netflix TV shows
A studio's share of Hollywood's action films
A studio's share of Hollywood's drama films
A studio's share of Hollywood's adventure films
A programme's share of the 2000s' top-ten UK TV audiences
A programme's share of the 2020s' top-ten UK TV audiences
A franchise's share of the box office of the 11 biggest film franchises
A film's share of the 2000s' top-ten Oscar nominations""".split('\n')
miss=[];add=[]
for r in R:
    q=old.get(A(r))
    if not q:miss.append(r);continue
    if q['id'] in cur:continue
    add.append(q)
print('missing',len(miss),miss)
json.dump(add,open('/tmp/restore.json','w'),ensure_ascii=False)
print('restorable',len(add))
