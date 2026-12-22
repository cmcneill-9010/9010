import json,re
b=json.load(open('bank.json'));qs=b['questions']
A=lambda s:s.replace("'","’")
cut=set()
# region-variant rate families: keep the plain 'a country's' version (flags also keep European)
reg=re.compile(r"^(\S.*?)’s? share of (a European country’s|an African country’s|an Asian country’s|an Oceanian country’s|a flag in the Americas|a country’s (.+) in the Americas)")
for q in qs:
    t=q['q']
    if reg.match(t) and not t.startswith(('A ','An ')):
        if 'flag' in t and 'European' in t: continue
        cut.add(t)
for p in ['Admin’s','Foreign aid’s','Irrigated land’s','Investment’s','Wild land’s','Cropland’s','Money sent home’s']:
    cut|={q['q'] for q in qs if q['q'].startswith(p)}
for k in ["Canoeing","Equestrian","Fencing","Shooting","Taekwondo","Tennis","Weightlifting","Wrestling"]:
    cut|={q['q'] for q in qs if q['q'].startswith(k) and 'Olympic medals' in q['q']}
X="""A player's share of men's French Open titles in the Open Era
A driver's share of F1 pole positions
A driver's share of F1 race wins
A driver's share of F1 race wins in the 2000s
A driver's share of F1 race wins in the 2010s
A driver's share of Lotus' Formula 1 race wins
A driver's share of McLaren's Formula 1 race wins
A driver's share of Williams' Formula 1 race wins
A driver's share of all F1 race wins by the 15 winningest drivers
A driver's share of all Formula 1 race wins by British drivers
A driver's share of the Formula 1 race wins from 1995 to 2010
A team's share of F1 race wins in the 2000s
A team's share of all F1 pole positions
A team's share of all F1 race wins
A team's share of all Formula 1 race wins by British drivers
A nationality's share of Formula 1 race wins in the 2000s and 2010s
A sport's share of the events at the 2016 Summer Olympics
A country's share of the gold medals at Rio 2016
A team's share of all goals scored at the 2018 World Cup
A team's share of all goals scored at the 2022 World Cup
An athlete's share of the USA's top ten Olympians' medals
An athlete's share of the top ten Olympic athletics medallists' haul
An athlete's share of the top ten Olympic gymnastics medallists' haul
An athlete's share of the top ten Olympic swimming medallists' haul
A Games' share of France's Summer Olympic gold medals
A Games' share of Italy's Summer Olympic gold medals
A Games' share of Sweden's Summer Olympic gold medals
A Games' share of the Netherlands' Summer Olympic gold medals
A club's share of all Women's Super League points
A song's share of Bee Gees' US Hot 100 weeks
A song's share of Britney Spears' US Hot 100 weeks
A song's share of Bruno Mars' US Hot 100 weeks
A song's share of Eminem's US Hot 100 weeks
A song's share of Lady Gaga's US Hot 100 weeks
A song's share of Prince's US Hot 100 weeks
A song's share of Rihanna's US Hot 100 weeks
A song's share of Stevie Wonder's US Hot 100 weeks
A song's share of The Weeknd's US Hot 100 weeks
A song's share of Whitney Houston's US Hot 100 weeks
An actor's share of the acting nominations of the 15 most-nominated actors
An actor's share of the acting nominations of the 2010s' most-nominated actors
An artist's share of the albums on Rolling Stone's 500 Greatest Albums (2020)
An artist's share of weeks at US number one
A record company's share of all Billboard Hot 100 number ones
A record company's share of the 1960s Billboard Hot 100 number ones
A record company's share of the 1970s Billboard Hot 100 number ones
A film's share of 1940s Oscar wins
A film's share of 1950s Oscar wins
A film's share of 1970s Oscar wins
A film's share of 2020s Oscar wins
A film's share of the 2000s' top-ten Oscar nominations
A film's share of the 2020s' top-ten Oscar nominations
A genre's share of the genre tags on monster movies
A genre's share of the genre tags on Netflix TV shows
A genre's share of the genre tags across Netflix's catalogue
A studio's share of Hollywood's action films
A studio's share of Hollywood's adventure films
A studio's share of Hollywood's drama films
A studio's share of the films in The Numbers' big-budget list
A programme's share of all places in the UK's yearly top-ten TV broadcasts
A programme's share of the 2000s' top-ten UK TV audiences
A programme's share of the 2020s' top-ten UK TV audiences
A director's share of Netflix films by its ten most prolific directors
A film's share of Netflix's top-ten film views, Jul–Dec 2024
A brand's share of all Super Bowl adverts from the ten biggest advertisers
A source's share of Australia's electricity
A source's share of Belarus' electricity
An energy source's share of world electricity, 2020
An energy source's share of the UK's electricity, 2015
An energy source's share of the UK's electricity, 2020
An energy source's share of all energy the UK used, 1995
A fuel's share of the UK's energy use, 2017
An energy source's share of Europe's electricity, 2000
An energy source's share of Spain's electricity
An energy source's share of Sweden's electricity
An energy source's share of Canada's electricity
An energy source's share of Australia's electricity
An energy source's share of Ireland's electricity
A country's share of all CO₂ Europe has ever emitted
An outcome's share of cats leaving a big-city shelter
An outcome's share of dogs leaving a big-city shelter
A phase of flight's share of all bird strikes on big US airlines
A brand's share of instant ramen from China
A brand's share of instant ramen from Malaysia
A brand's share of instant ramen from Taiwan
A brand's share of instant ramen from Thailand
A brand's share of instant ramen from Vietnam
A cheese family's share of the cheeses made in Australia
A cheese family's share of the cheeses made in Canada
A cheese family's share of the cheeses made in United States
A cuisine's share of the restaurants in Brooklyn
A cuisine's share of the restaurants in Queens
A cuisine's share of the restaurants in Staten Island
A cuisine's share of the restaurants in the Bronx
A dairy or milk's share of what coffee lovers add
A flavour style's share of coffee lovers' favourites
A sweetener's share of what coffee lovers sweeten coffee with
A drink's share of favourite coffee orders among 18-24-year-olds
A drink's share of men's favourite coffee orders
A drink's share of women's favourite coffee orders
A food's share of the kilos of staple foods eaten in Australia
A food's share of the kilos of staple foods eaten in Brazil
A food's share of the kilos of staple foods eaten in France
A food's share of the kilos of staple foods eaten in Germany
A food's share of everything the average person in Italy eats, by weight
A food's share of everything the average person in Japan eats, by weight
A pie's share of Thanksgiving pies in the US New England region
A pie's share of Thanksgiving pies in the US Pacific region
A side dish's share of Thanksgiving sides in the US New England region
A drink type's share of all drinks in TheCocktailDB
A gift's share of the Valentine's gifts Americans aged 18–24 plan to give
A gift's share of the Valentine's gifts Americans aged 35–44 plan to give
A gift's share of the Valentine's gifts Americans aged 65+ plan to give
A country's share of Nobel laureates in chemistry
A country's share of Nobel laureates in economics
A country's share of Nobel laureates in medicine
A birth country's share of the Nobel Prizes won in the 1950s
A birth country's share of the Nobel Prizes won in the 1980s
A university's share of the Nobel Prizes won by the 15 most-decorated institutions
A country's share of the oldest men ever verified
A country's share of the oldest women ever verified
A former ruler's share of all independence days countries celebrate
A country's share of all Erasmus+ trips, by country hosting
A country's share of all Erasmus+ trips, by country sending
A country's share of World's Fair visitors
A country's share of UK towns' twins abroad
A country's share of the refugees hosted in Europe, 2022
A country's share of the languages spoken in Asia
A country's share of the languages spoken in Europe
A world region's share of world languages
A country's share of the military spending of the world's 15 biggest spenders
A subject's share of the museums in England
A subject's share of the museums in South East
A subject's share of the museums in South West
A subject's share of the museums in Wales
A subject's share of the museums in the East of England
A subject area's share of recent US college graduates who are men
A subject area's share of recent US college graduates who are women
A state's share of the US Midwest's population
A state's share of the US Northeast's population
A state's share of the US West's population
A car brand's share of new cars sold in the UK in 2025
A car maker's share of new US car models in the 1990s
A car body type's share of new US car models, 2020
A category's share of a Northern Irish household's weekly spending
A country's share of the Brazil's neighbours' population
A country's share of the France's neighbours' population
A country's share of land in English-speaking countries
An airport's share of passengers at the UK's 13 busiest airports
A park's share of visits to the ten most-visited US national parks
A region's share of England's large towns
A region's share of England's towns
A country's share of all red on Asia's flags
A country's share of all blue on Asia's flags
A country's share of all green on Asia's flags
A country's share of all red on the Americas' flags
A country's share of all blue on the Americas' flags
A country's share of all green on the Americas' flags
An author's share of Goodreads ratings for horror books
An author's share of Goodreads ratings for young adult books
A book's share of Goodreads ratings for Charles Dickens' books
A book's share of Goodreads ratings for William Shakespeare's books
An author's share of Project Gutenberg's poetry
An author's share of Project Gutenberg's crime and mystery books
A language's share of Project Gutenberg's books that aren't in English
An author's share of all New York Times number-one fiction best sellers
A letter's share of the first letters of English words
A letter's share of all the letters in an English dictionary
A character's share of every ‘love' spoken in Romeo and Juliet"""
for l in X.split('\n'):cut.add(A(l))
have={q['q'] for q in qs};print('missing',[c for c in cut if c not in have])
b['questions']=[q for q in qs if q['q'] not in cut]
json.dump(b,open('bank.json','w'),ensure_ascii=False,separators=(',',':'))
print('cut',len(qs)-len(b['questions']),'now',len(b['questions']))
import collections;print(collections.Counter(q['cat'] for q in b['questions']))
