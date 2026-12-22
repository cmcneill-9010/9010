import json,re
b=json.load(open('bank.json'));qs=b['questions']
P='A country’s share '
def keepset(prefix,suffix_fn,keeps):
    return [q['q'] for q in qs if q['q'].startswith(prefix) and re.search(suffix_fn,q['q']) and not any(k in q['q'] for k in keeps)]
cut=set()
hot=['The Beatles’','Elvis','Madonna’','Michael Jackson','Elton John','Taylor Swift','Drake’','Rihanna','Mariah','Whitney','Stevie','Rolling Stones','Prince’','Beyoncé','Ed Sheeran','Bruno Mars','Lady Gaga','Ariana','Eminem','The Weeknd','Queen’','Adele','Billie Eilish','Bee Gees','Britney']
cut|=set(keepset('A song’s','US Hot 100 weeks',hot))
cut|=set(keepset('A food’s share of the kilos','staple',[' the UK',' the US','France','Italy','Japan','China','Mexico','Nigeria','Germany','Brazil','Australia']))
cut|=set(keepset('A food’s share','everything the average person in',['Italy','Japan']))
cut|=set(keepset('A food’s share','carbon footprint of the average diet',['~']))
cut|=set(keepset('An author’s share','Goodreads',['fantasy','young adult','classic','romance','crime and','horror','children']))
cut|=set(keepset('A book’s share','Goodreads ratings for top',['~']))
cut|=set(keepset('A book’s share','Goodreads ratings for',['Rowling','Tolkien','Austen','Stephen King','Dickens','Dahl','Christie','Shakespeare','top']))
cut|=set(keepset('An author’s share','Project Gutenberg’s',['poetry','children','crime','cookery']))
cut|=set(keepset('An energy source’s',r'’s? electricity$',['France','Germany','Spain','Sweden','Poland','the US','Canada','Brazil','China','India','Japan','Australia','Denmark','Ireland']))
cut|=set(keepset('A sport’s share','Olympic medals$',['Great Britain','United States’ Summer','United States’ Winter','China','Australia','Japan','Norway’s Winter','Canada’s Winter','Netherlands','Hungary','Cuba','Brazil','Ireland','India','New Zealand']))
cut|=set(keepset(P,'Olympic medals in ',['athletics','swimming','gymnastics','cycling','boxing','rowing','fencing','judo','sailing','tennis','football','table tennis']))
for k in ['Prevention','Medicines and kit','Long-term care','Private insurance','Out-of-pocket']:cut|={q['q'] for q in qs if q['q'].startswith(k)}
for k in ['Booze and tobacco','Jobless young','Government spending']:cut|={q['q'] for q in qs if q['q'].startswith(k) and 'European' not in q['q']}
exact=[f"of {x}" for x in ["Northern Europe’s land area","Southern Europe’s land area","South-East Europe’s land area","West Africa’s land area","East Africa’s land area","the Caribbean’s land area","the Middle East (Western Asia)’s land area","South-East Asia’s land area","Central Africa’s land area","South Asia’s land area","Northern Europe’s GDP","South-East Europe’s GDP","Southern Europe’s GDP","South-East Asia’s GDP","Central Africa’s GDP","South-East Europe’s population","Central Africa’s population",
"Asia’s oil production","the Americas’ oil production","Asia’s gas production","Europe’s coal production","Asia’s coal production","Europe’s oil use","the Americas’ oil use","Europe’s gas use","Asia’s gas use","the Americas’ gas use","Asia’s energy use","the Americas’ energy use","Europe’s electricity generation","Asia’s electricity generation","Africa’s electricity generation","the Americas’ electricity generation","Europe’s renewable energy","Asia’s renewable energy","the Americas’ renewable energy",
"world solar power","world wind power","world nuclear power","world hydro power","world coal power","Europe’s solar power","Europe’s hydro power","Europe’s coal power","Asia’s solar power","Asia’s nuclear power","Africa’s solar power","Africa’s wind power","Africa’s hydro power","the Americas’ hydro power",
"Asia’s CO₂ emissions","South America’s CO₂ emissions","the Americas’ CO₂ emissions","all CO₂ the world has ever emitted","all CO₂ Asia has ever emitted","all CO₂ Africa has ever emitted","world CO₂ from oil","world CO₂ from gas",
"all goals ever scored at men’s World Cups","all men’s World Cup matches won","Europe’s large airports","Asia’s large airports","Africa’s large airports","the Americas’ large airports","world fortresses","world castle ruins","world castles, forts and palaces","Asia’s castles, forts and palaces","Africa’s castles, forts and palaces","the languages spoken in the Americas","the languages spoken in Oceania",
"the Turkey’s neighbours’ population","the Austria’s neighbours’ population","the Iran’s neighbours’ population","the Serbia’s neighbours’ population","the Poland’s neighbours’ population","the Hungary’s neighbours’ population","people in dinar countries",
"land in countries ending in ‘-ia’","land in countries that use the euro","land in countries with a Mediterranean coast","land in countries the Danube flows through","land in French-speaking countries","land in Spanish-speaking countries","land in Arabic-speaking countries","the land area of all landlocked countries",
"people in countries beginning with G","people in countries beginning with N","people in countries beginning with P","people in countries containing J, Q, X or Z","people in Red Sea countries","people in Persian Gulf countries","people in countries the Danube flows through","people in all the Andean countries",
"French towns’ twins abroad","German towns’ twins abroad","Italian towns’ twins abroad","Polish towns’ twins abroad","Japanese towns’ twins abroad","London Marathon wheelchair men wins","London Marathon wheelchair women wins","London Marathon men’s and women’s wins","orbital rocket launches in the 1990s","orbital rocket launches in the 2000s",
"the European Union’s GDP","the G7’s combined GDP","the G20 countries’ combined GDP","the EU’s GDP, 2015","the G7’s GDP, 2015","the G20 countries’ GDP, 2015","the BRICS countries’ GDP, 2015",
"the world economy, 2000","the world economy, 2018","world population, 1990","world population, 2020","Europe’s population, 1990","Africa’s economy, 2018","Africa’s population, 2018","Latin America’s economy, 2018","Asia’s economy, 2018","Asia’s population, 2018","world oil production, 2000","world gas production, 2000","world coal production, 2000","world goat’s cheeses","world sheep’s cheeses","world women grandmasters","old Olympic art-competition golds"]]
for x in exact:cut.add(P+x)
for reg in ['Asia’s','Africa’s','Europe’s','the Americas’','Oceania’s','the world’s']:
    for col in ['white','yellow','black','orange']:cut.add(f"{P}of all {col} on {reg} flags")
    if reg in('Oceania’s','the world’s'):
        for col in ['red','blue','green']:cut.add(f"{P}of all {col} on {reg} flags")
for g in ['Southern Asia’s','Southeast Europe’s','Southern Europe’s','Eastern Africa’s','Western Europe’s','South-Eastern Asia’s','Southern Africa’s','Northern Europe’s','BRICS countries’','ASEAN’s','NATO’s','eurozone’s','the Balkans’','former Soviet Union’s','West Africa’s','South Asia’s','French-speaking countries’','world’s most-visited countries’']:
    cut.add(f"A colour’s share of all {g} flags put together")
cut|=set(keepset('A birth country’s','Nobel Prize winners in',['~']))
cut|=set(keepset('A birth country’s','Nobel Prizes won in the',['1900s','1950s','1980s','2010s']))
cut|=set(keepset('A film’s share','ten most-awarded films',['~']))
cut|={q['q'] for q in qs if q['q'] in ("A film’s share of the 1970s’ top-ten box office","A film’s share of the 2020s’ top-ten box office","A film’s share of the Oscars won by the 15 most-awarded films")}
have={q['q'] for q in qs};miss=[c for c in cut if c not in have]
print('missing',len(miss),miss[:20])
b['questions']=[q for q in qs if q['q'] not in cut]
json.dump(b,open('bank.json','w'),ensure_ascii=False,separators=(',',':'))
print('cut',len(qs)-len(b['questions']),'now',len(b['questions']))
