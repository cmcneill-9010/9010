import sys,json,pandas as pd,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/data');from qlib import Builder,ttu
D='/tmp/ttd/dl/';B=Builder('v4_tt_2026-12-22b')
def top(s,n=15,drop=()):
    s=s[~s.index.isin(drop)];return {str(k):float(v) for k,v in s.sort_values(ascending=False).head(n).items()},float(s.sum())
ST={'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming','DC':'Washington DC'}
def add(q,cat,pool,it,tot,asOf,note,src,deck='Object',minn=7):
    B.add(q,cat,pool,it,asOf,note,src,total=tot,deck=deck,minn=minn)
# squirrels
d=pd.read_csv(D+'2019-10-29/nyc_squirrels.csv')
M={'foraging':'Foraging','indifferent':'Ignoring people','eating':'Eating','running':'Running','runs_from':'Running away from people','climbing':'Climbing','tail_twitches':'Tail twitching','chasing':'Chasing','approaches':'Approaching people','tail_flags':'Tail flagging','kuks':'Making “kuk” calls','quaas':'Making “quaa” calls'}
it={M[c]:float(d[c].sum()) for c in M};add("A behaviour’s share of what Central Park’s squirrels were seen doing",'Animals','behaviour',it,sum(it.values()),'October 2018',"The 2018 Central Park Squirrel Census logged about 3,000 squirrels; each could be doing several things at once, so this counts every behaviour noted.",[("NYC Squirrel Census via TidyTuesday",ttu('2019-10-29'))],minn=7)
# bigfoot
d=pd.read_csv(D+'2022-09-13/bigfoot.csv');it,t=top(d.state.value_counts());add("A state’s share of US Bigfoot sightings",'Places & flags','state',it,t,'to 2021',"Reports logged by the Bigfoot Field Researchers Organization, which covers the US and Canada; these are the US states.",[("BFRO via TidyTuesday",ttu('2022-09-13'))])
# carbon majors
d=pd.read_csv(D+'2024-05-21/emissions.csv');it,t=top(d.groupby('parent_entity').total_emissions_MtCO2e.sum(),14)
add("A producer’s share of all fossil-fuel CO₂ from the 122 biggest producers",'Science & nature','producer',it,t,'1854–2022',"Carbon Majors database: emissions from the oil, gas, coal and cement each producer dug up, since 1854. China (Coal) and the Former Soviet Union count as single producers.",[("Carbon Majors (InfluenceMap) via TidyTuesday",ttu('2024-05-21'))])
C={'Oil & NGL':'Oil','Natural Gas':'Natural gas','Bituminous Coal':'Bituminous coal','Metallurgical Coal':'Steel-making coal','Sub-Bituminous Coal':'Sub-bituminous coal','Anthracite Coal':'Anthracite coal','Thermal Coal':'Thermal coal','Lignite Coal':'Lignite (brown coal)','Cement':'Cement'}
s=d.groupby('commodity').total_emissions_MtCO2e.sum();add("A fuel’s share of the biggest producers’ CO₂ emissions",'Science & nature','fuel',{C[k]:float(v) for k,v in s.items()},float(s.sum()),'1854–2022',"Carbon Majors database, 122 biggest producers. Coal is split by type; together coal is about 43%.",[("Carbon Majors (InfluenceMap) via TidyTuesday",ttu('2024-05-21'))])
# plastics
d=pd.read_csv(D+'2021-01-26/plastics.csv');d.parent_company=d.parent_company.replace({'Nestle':'Nestlé','Pepsico':'PepsiCo','Procter & Gamble':'Procter & Gamble'})
s=d[~d.parent_company.isin(['Grand Total','Unbranded','null','NULL','Assorted'])].groupby('parent_company').grand_total.sum()
it,t=top(s,14);it={k.replace('The Coca-Cola Company','Coca-Cola').replace("Tamil Nadu Co-operative Milk Producers' Federation Ltd",'Aavin (Tamil Nadu dairy)'):v for k,v in it.items()}
add("A company’s share of branded plastic litter picked up worldwide",'Money & work','company',it,t,'2019–2020',"Break Free From Plastic brand audits: volunteers in about 50 countries counted litter by brand. Share of all branded pieces.",[("Break Free From Plastic via TidyTuesday",ttu('2021-01-26'))])
# Tate
d=pd.read_csv(D+'2021-01-12/artwork.csv',usecols=['artist','medium'])
def nm(a):
    a=a.split(',');return (a[1].strip()+' '+a[0].strip()) if len(a)>1 else a[0]
s=d.artist.value_counts();s=s[~s.index.str.contains('School')];it,t=top(s,14);it={nm(k).replace('Joseph Mallord William Turner','J.M.W. Turner').replace('Henry Moore','Henry Moore').replace('Sir Eduardo Paolozzi','Eduardo Paolozzi').replace('Esq Tom Phillips','Tom Phillips'):v for k,v in it.items()}
it={k.replace(' OM CH',''):v for k,v in it.items()}
add("An artist’s share of the works in the Tate’s collection",'Art & culture','artist',it,float(d.shape[0]),'2014',"About 69,000 works in Britain’s Tate galleries. Turner left the nation his whole studio, including tens of thousands of sketches.",[("Tate collection metadata via TidyTuesday",ttu('2021-01-12'))])
m=d.medium.dropna();g=m.str.lower()
cat=pd.Series('Other',index=m.index)
for k,v in [('graphite','Pencil (graphite)'),('oil paint','Oil paint'),('screenprint','Screenprint'),('lithograph','Lithograph'),('watercolour','Watercolour'),('etching','Etching'),('ink','Ink'),('photograph','Photograph'),('intaglio','Intaglio print'),('bronze','Bronze'),('chalk','Chalk'),('gouache','Gouache'),('acrylic','Acrylic paint')][::-1]:
    cat[g.str.contains(k)]=v
s=cat.value_counts();t=float(s.sum());s=s.drop('Other');add("A medium’s share of the works in the Tate’s collection",'Art & culture','medium',{k:float(v) for k,v in s.items()},t,'2014',"Main medium of each work, where recorded. A work using several counts under the first match (pencil-and-watercolour sketches count as pencil).",[("Tate collection metadata via TidyTuesday",ttu('2021-01-12'))])
# NHL
d=pd.read_csv(D+'2024-01-09/nhl_player_births.csv')
CC={'CAN':'Canada','USA':'United States','SWE':'Sweden','RUS':'Russia','CZE':'Czechia','FIN':'Finland','SVK':'Slovakia','GBR':'United Kingdom','DEU':'Germany','CHE':'Switzerland','LVA':'Latvia','DNK':'Denmark','UKR':'Ukraine','FRA':'France','NOR':'Norway','AUT':'Austria','BLR':'Belarus','SVN':'Slovenia','POL':'Poland','KAZ':'Kazakhstan'}
it,t=top(d.birth_country.value_counts(),14);add("A birth country’s share of NHL ice hockey players",'Sport','country',{CC.get(k,k):v for k,v in it.items()},t,'1917–2023',"Every player in NHL history, by country of birth.",[("NHL API via TidyTuesday",ttu('2024-01-09'))])
MN=['January','February','March','April','May','June','July','August','September','October','November','December']
s=d.birth_month.value_counts();add("A birth month’s share of NHL ice hockey players",'Sport','month',{MN[int(k)-1]:float(v) for k,v in s.items()},float(s.sum()),'1917–2023',"Every player in NHL history, by birth month. Early-year births are over-represented: they’re the oldest in their junior age group.",[("NHL API via TidyTuesday",ttu('2024-01-09'))])
# holidays
d=pd.read_csv(D+'2024-12-24/global_holidays.csv');d=d[d.Type=='Public holiday'];d['m']=pd.to_datetime(d.Date).dt.month;s=d.m.value_counts()
add("A month’s share of the world’s public holidays",'Home & habits','month',{MN[int(k)-1]:float(v) for k,v in s.items()},float(s.sum()),'2010–2019',"Every national public holiday in about 200 countries and territories, 2010–2019, counted by month.",[("Global Holidays dataset via TidyTuesday",ttu('2024-12-24'))])
# UFO states
d=pd.read_csv(D+'2019-06-25/ufo_sightings.csv',usecols=['state','country']);d=d[d.country=='us'];s=d.state.str.upper().map(ST).value_counts();it,t=top(s)
add("A state’s share of US UFO sightings",'Places & flags','state',it,t,'1910–2014',"Sightings reported to the National UFO Reporting Center.",[("NUFORC via TidyTuesday",ttu('2019-06-25'))])
# alt fuel
d=pd.read_csv(D+'2022-03-01/stations.csv',usecols=['FUEL_TYPE_CODE','STATE']);F={'ELEC':'Electric charging','E85':'Ethanol (E85)','LPG':'Propane (LPG)','CNG':'Compressed natural gas','BD':'Biodiesel','LNG':'Liquefied natural gas','HY':'Hydrogen'}
s=d.FUEL_TYPE_CODE.value_counts();add("A fuel’s share of America’s alternative-fuel stations",'Travel & transport','fuel',{F[k]:float(v) for k,v in s.items()},float(s.sum()),'2022',"US Department of Energy station locator.",[("US DOE Alternative Fuels Data Center via TidyTuesday",ttu('2022-03-01'))])
s=d[d.FUEL_TYPE_CODE=='ELEC'].STATE.map(ST).value_counts();it,t=top(s);add("A state’s share of America’s electric car charging stations",'Travel & transport','state',it,t,'2022',"US Department of Energy station locator, early 2022.",[("US DOE Alternative Fuels Data Center via TidyTuesday",ttu('2022-03-01'))])
# ferris wheels
d=pd.read_csv(D+'2022-08-09/wheels.csv');s=d.country.replace({'USA':'United States','UK':'United Kingdom','Tailand':'Thailand','UAE':'United Arab Emirates'}).value_counts();add("A country’s share of the world’s giant Ferris wheels",'Travel & transport','country',{k:float(v) for k,v in s.items()},float(s.sum()),'2022',"73 of the world’s tallest Ferris wheels, built or planned.",[("ferriswheels R package via TidyTuesday",ttu('2022-08-09'))],minn=7)
# pumpkins
d=pd.read_csv(D+'2021-10-19/pumpkins.csv');d=d[d.id.str.endswith('P')];it,t=top(d.country.replace({'The Netherlands':'Netherlands'}).value_counts());add("A country’s share of entries in giant pumpkin weigh-offs",'Food & drink','country',it,t,'2013–2021',"Great Pumpkin Commonwealth weigh-offs.",[("Great Pumpkin Commonwealth via TidyTuesday",ttu('2021-10-19'))])
# rugby women
d=pd.read_csv(D+'2022-05-24/fifteens.csv');it,t=top(d.winner.value_counts(),14);add("A country’s share of women’s rugby Test wins",'Sport','country',it,t,'1982–2022',"Every women’s international fifteens Test win, 1982–2022 (draws left out).",[("ScrumQueens via TidyTuesday",ttu('2022-05-24'))])
# wwc
CC2={'USA':'United States','GER':'Germany','NOR':'Norway','SWE':'Sweden','BRA':'Brazil','CHN':'China','ENG':'England','JPN':'Japan','FRA':'France','CAN':'Canada','AUS':'Australia','NED':'Netherlands','ITA':'Italy','NGA':'Nigeria','DEN':'Denmark','KOR':'South Korea','PRK':'North Korea','RUS':'Russia'}
d=pd.read_csv(D+'2019-07-09/wwc_outcomes.csv');it,t=top(d[d.win_status=='Won'].team.value_counts(),14);add("A country’s share of Women’s World Cup match wins",'Sport','country',{CC2.get(k,k):v for k,v in it.items()},t,'1991–2019',"Every match won at the FIFA Women’s World Cup, 1991–2019.",[("data.world via TidyTuesday",ttu('2019-07-09'))])
# wrecks
d=pd.read_csv(D+'2026-06-30/wreck_inventory.csv');s=d.classification.value_counts();t=float(s.sum()-s.get('Unknown',0));s=s.drop('Unknown')
it,_=top(s,14);add("A vessel type’s share of Ireland’s known shipwrecks",'History & people','vessel type',it,t,'to 2020',"Wreck Inventory of Ireland: about 18,000 recorded wrecks; those of unknown type left out.",[("Wreck Inventory of Ireland via TidyTuesday",ttu('2026-06-30'))])
# UFC
d=pd.read_csv(D+'2026-07-07/ufc_athletes.csv');c=d.place_of_birth.astype(str).str.split(',').str[-1].str.strip().replace({'England':'United Kingdom','Scotland':'United Kingdom','Wales':'United Kingdom','Northern Ireland':'United Kingdom'})
it,t=top(c[c!='nan'].value_counts(),14);add("A birth country’s share of UFC fighters",'Sport','country',it,t,'2026',"UFC athletes whose birthplace is listed.",[("UFC Stats via TidyTuesday",ttu('2026-07-07'))])
s=d.weight_class.value_counts();add("A weight class’s share of UFC fighters",'Sport','weight class',{k:float(v) for k,v in s.items()},float(s.sum()),'2026',"Each fighter’s listed division.",[("UFC Stats via TidyTuesday",ttu('2026-07-07'))])
# miracles
d=pd.read_csv(D+'2026-12-01/catholic_miracles.csv');it,t=top(d.country.value_counts(),14);add("A country’s share of documented Catholic miracles",'History & people','country',it,t,'to 2025',"About 2,000 reported apparitions, healings and other miracles catalogued from Church and historical sources.",[("Documented Catholic Miracles via TidyTuesday",ttu('2026-12-01'))])
s=d.category.value_counts();add("A type’s share of documented Catholic miracles",'History & people','type',{k.replace('Marian Apparition','Sighting of the Virgin Mary'):float(v) for k,v in s.items()},float(s.sum()),'to 2025',"About 2,000 catalogued miracles.",[("Documented Catholic Miracles via TidyTuesday",ttu('2026-12-01'))],minn=6)
# filming locations
d=pd.read_csv(D+'2026-11-24/locations.csv');it,t=top(d.groupby('country').n_productions.sum().rename({'Czech Republic':'Czechia'}),14);add("A country’s share of film and TV filming locations",'Art & culture','country',it,t,'2026',"Filming locations recorded on Wikidata, weighted by the number of productions shot at each.",[("Wikidata via TidyTuesday",ttu('2026-11-24'))])
# adoptable dogs
d=pd.read_csv(D+'2019-12-17/dog_descriptions.csv',usecols=['breed_primary','color_primary'])
it,t=top(d.breed_primary.value_counts(),14,drop=('Mixed Breed',));add("A breed’s share of dogs up for adoption in the US",'Animals','breed',{k.replace('Australian Cattle Dog / Blue Heeler','Australian Cattle Dog'):v for k,v in it.items()},float(d.shape[0]),'2019',"About 58,000 dogs listed on Petfinder in 2019, by main breed.",[("Petfinder via The Pudding / TidyTuesday",ttu('2019-12-17'))])
s=d.color_primary.value_counts();t=float(s.sum());add("A coat colour’s share of dogs up for adoption in the US",'Animals','colour',{k.replace(' / ','/'):float(v) for k,v in s.head(12).items()},t,'2019',"Petfinder listings with a colour given.",[("Petfinder via The Pudding / TidyTuesday",ttu('2019-12-17'))])
# coffee
d=pd.read_csv(D+'2020-07-07/coffee_ratings.csv');it,t=top(d.country_of_origin.replace({'United States (Hawaii)':'Hawaii (US)','Tanzania, United Republic Of':'Tanzania'}).value_counts(),14);add("A country’s share of professionally rated coffees",'Food & drink','country',it,t,'2010–2018',"Coffees graded by the Coffee Quality Institute.",[("Coffee Quality Institute via TidyTuesday",ttu('2020-07-07'))])
# transit
d=pd.read_csv(D+'2021-01-05/transit_cost.csv');I={'CN':'China','IN':'India','TR':'Turkey','FR':'France','ES':'Spain','JP':'Japan','US':'United States','DE':'Germany','TW':'Taiwan','IT':'Italy','CA':'Canada','SA':'Saudi Arabia','TH':'Thailand','EG':'Egypt','UK':'United Kingdom','KR':'South Korea','RU':'Russia','IR':'Iran','PH':'Philippines','VN':'Vietnam','AU':'Australia','BR':'Brazil'}
it,t=top(d.country.value_counts(),14);add("A country’s share of the world’s metro and rail tunnel projects",'Travel & transport','country',{I.get(k,k):v for k,v in it.items()},t,'1980s–2020s',"Urban rail projects tracked by the Transit Costs Project, mostly since 2000.",[("Transit Costs Project via TidyTuesday",ttu('2021-01-05'))])
# wind
d=pd.read_csv(D+'2018-11-06/us_wind.csv',usecols=['t_state','t_manu']);it,t=top(d.t_state.map(ST).value_counts());add("A state’s share of America’s wind turbines",'Science & nature','state',it,t,'2018',"US Wind Turbine Database.",[("USGS US Wind Turbine Database via TidyTuesday",ttu('2018-11-06'))])
s=d.t_manu.value_counts();t=float(s.sum()-s.get('missing',0));it,_=top(s,12,drop=('missing',));add("A maker’s share of America’s wind turbines",'Science & nature','maker',it,t,'2018',"US Wind Turbine Database, where the maker is known.",[("USGS US Wind Turbine Database via TidyTuesday",ttu('2018-11-06'))])
# rap poll
d=pd.read_csv(D+'2020-04-14/polls.csv');it,t=top(d.artist.value_counts(),14);add("An artist’s share of critics’ votes for the greatest hip-hop songs",'TV, film & music','artist',it,t,'2019',"BBC Music poll: 108 critics each named their top five hip-hop songs.",[("BBC Music via TidyTuesday",ttu('2020-04-14'))])
# flights
d=pd.read_csv(D+'2022-07-12/flights.csv');it,t=top(d.groupby('APT_NAME').FLT_TOT_1.sum().rename({'Amsterdam - Schiphol':'Amsterdam Schiphol','Paris-Charles-de-Gaulle':'Paris Charles de Gaulle','London - Heathrow':'London Heathrow','Madrid - Barajas':'Madrid Barajas','Rome - Fiumicino':'Rome Fiumicino','London - Gatwick':'London Gatwick','Copenhagen - Kastrup':'Copenhagen','Oslo - Gardermoen':'Oslo'}),14)
add("An airport’s share of flights at Europe’s 330 biggest airports",'Travel & transport','airport',it,t,'2016–2022',"Eurocontrol counts of take-offs and landings.",[("Eurocontrol via TidyTuesday",ttu('2022-07-12'))])
it,t=top(d.groupby('STATE_NAME').FLT_TOT_1.sum(),14);add("A country’s share of flights at Europe’s big airports",'Travel & transport','country',it,t,'2016–2022',"Eurocontrol counts of take-offs and landings at 330 airports.",[("Eurocontrol via TidyTuesday",ttu('2022-07-12'))])
# artists
d=pd.read_csv(D+'2022-09-27/artists.csv');s=d.groupby('type').artists_n.sum();add("A job’s share of America’s professional artists",'Art & culture','job',{k.replace(' And ',' and ').replace('Writers and Authors','Writers and authors'):float(v) for k,v in s.items()},float(s.sum()),'2015–2019',"US Census survey of working artists.",[("Arts Endowment / ACS via TidyTuesday",ttu('2022-09-27'))])
# markers
d=pd.read_csv(D+'2023-07-04/historical_markers.csv',usecols=['state_or_prov']);it,t=top(d.state_or_prov.value_counts());add("A state’s share of America’s historical markers",'History & people','state',it,t,'2023',"Roadside plaques logged by the Historical Marker Database.",[("HMdb via TidyTuesday",ttu('2023-07-04'))])
# art textbooks
d=pd.read_csv(D+'2023-01-17/artists.csv');d=d.drop_duplicates('artist_unique_id');it,t=top(d.artist_nationality.value_counts(),14);add("A nationality’s share of the artists in classic art history textbooks",'Art & culture','nationality',it,t,'1926–2020',"Artists featured across editions of Gardner’s and Janson’s art history textbooks.",[("arthistory R package via TidyTuesday",ttu('2023-01-17'))])
json.dump(B.Q,open('/tmp/b47.json','w'),ensure_ascii=False)
for q in B.Q:
    m=max(q['items'].values())/q['total']*100;print(round(m,1),len(q['items']),q['q'])
