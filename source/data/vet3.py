import json
b=json.load(open('bank.json'));qs=b['questions']
A=lambda s:s.replace("'","’")
X="""A continent's share of world land
A supermarket's share of Britain's grocery shopping
A region's share of world population, 2000
A country's share of London Marathon men wins
A country's share of London Marathon women wins
A player's share of Open-era men's French Open titles
A player's share of Open-era men's US Open titles
A player's share of Open-era women's Australian Open titles
A player's share of Open-era women's French Open titles
A player's share of Open-era women's US Open titles
A sport's share of Brazil's Summer Olympic medals
A sport's share of Canada's Winter Olympic medals
A sport's share of Cuba's Summer Olympic medals
A sport's share of Hungary's Summer Olympic medals
A sport's share of India's Summer Olympic medals
A sport's share of Netherlands' Summer Olympic medals
A sport's share of New Zealand's Summer Olympic medals
A country's share of all Olympic medals in fencing
A country's share of all Olympic medals in judo
A country's share of all Olympic medals in sailing
A country's share of all Olympic medals in table tennis
A club's share of all Copa del Rey wins
A club's share of all European Cup and Champions League final appearances
A club's share of all FA Cup final appearances
A club's share of all German Cup (DFB-Pokal) wins
A club's share of all League Cup wins
A club's share of all Scottish League Cup wins
A club's share of all UEFA Cup and Europa League wins
A club's share of the top 30 football clubs' value
A country's share of all matches won at men's World Cups
A country's share of all men's World Cup top-four finishes
A country's share of all Summer Olympic gold medals
A country's share of all Winter Olympic gold medals
A country's share of all Tour de France stage wins
A franchise's share of the box office of the 11 biggest film franchises
A franchise's share of the combined earnings of the 12 highest-grossing media franchises
A genre's share of the Christmas films made in the 1990s
A country's share of people in North Sea countries
A country's share of people in Russian-speaking countries
A country's share of people in all the OPEC countries
A country's share of people in countries beginning with A
A country's share of people in countries beginning with M
A country's share of people in countries named after a person
A country's share of people in countries named after a river
A country's share of people in countries that border only one other country
A country's share of people in countries that have won Eurovision
A country's share of people in countries that won independence from France
A country's share of people in countries that won independence from Spain
A country's share of people in countries whose flag features a weapon
A country's share of people in franc countries
A country's share of people in peso countries
A country's share of world gas use
A country's share of world gas power
A country's share of world electricity generation
A country's share of world large airports
A country's share of world reviewed craft chocolate makers
A country's share of world palaces"""
cut={A(l) for l in X.split('\n')}
have={q['q'] for q in qs};print('missing',[c for c in cut if c not in have])
b['questions']=[q for q in qs if q['q'] not in cut]
json.dump(b,open('bank.json','w'),ensure_ascii=False,separators=(',',':'))
print('now',len(b['questions']))
