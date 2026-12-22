import pandas as pd, glob, numpy as np, re
from qlib import Builder, ttu
B=Builder('v3_bulk_2026a'); TT='/tmp/tt/'
FDS=[("Football-data.co.uk via datasets/football-datasets","https://github.com/datasets/football-datasets")]
LN={'premier-league':'Premier League','la-liga':'La Liga','serie-a':'Serie A','bundesliga':'Bundesliga','ligue-1':'Ligue 1'}
TM={'Man City':'Manchester City','Man United':'Manchester United',"Nott'm Forest":'Nottingham Forest','Sheffield Weds':'Sheffield Wednesday','Wolves':'Wolverhampton Wanderers','Tottenham':'Tottenham Hotspur','West Brom':'West Bromwich Albion','Newcastle':'Newcastle United','West Ham':'West Ham United','Leeds':'Leeds United','Blackburn':'Blackburn Rovers','Leicester':'Leicester City','Norwich':'Norwich City','Ipswich':'Ipswich Town','Bolton':'Bolton Wanderers','Coventry':'Coventry City','Derby':'Derby County','Charlton':'Charlton Athletic','Birmingham':'Birmingham City','Stoke':'Stoke City','Wigan':'Wigan Athletic','Hull':'Hull City','Swansea':'Swansea City','Cardiff':'Cardiff City','Brighton':'Brighton & Hove Albion','QPR':'Queens Park Rangers','Huddersfield':'Huddersfield Town','Luton':'Luton Town','Bradford':'Bradford City','Oldham':'Oldham Athletic','Swindon':'Swindon Town',
 'Ath Bilbao':'Athletic Bilbao','Ath Madrid':'Atlético Madrid','Betis':'Real Betis','Celta':'Celta Vigo','Espanol':'Espanyol','La Coruna':'Deportivo La Coruña','Sociedad':'Real Sociedad','Sp Gijon':'Sporting Gijón','Villareal':'Villarreal','Vallecano':'Rayo Vallecano','Santander':'Racing Santander','Malaga':'Málaga','Alaves':'Alavés','Almeria':'Almería','Leganes':'Leganés','Cadiz':'Cádiz',
 'Inter':'Inter Milan','Milan':'AC Milan','Roma':'AS Roma','Verona':'Hellas Verona','Chievo':'Chievo Verona',
 'Bayern Munich':'Bayern Munich','Dortmund':'Borussia Dortmund','Leverkusen':'Bayer Leverkusen',"M'Gladbach":'Borussia Mönchengladbach',"M'gladbach":'Borussia Mönchengladbach','Ein Frankfurt':'Eintracht Frankfurt','FC Koln':'Cologne','Schalke 04':'Schalke','Hamburg':'Hamburg','Hertha':'Hertha Berlin','Leipzig':'RB Leipzig','Nurnberg':'Nuremberg','Werder Bremen':'Werder Bremen','Stuttgart':'VfB Stuttgart','Fortuna Dusseldorf':'Fortuna Düsseldorf','Dusseldorf':'Fortuna Düsseldorf','Hannover':'Hannover 96',
 'Paris SG':'Paris Saint-Germain','St Etienne':'Saint-Étienne','Lyon':'Lyon','Marseille':'Marseille','Monaco':'Monaco','Lille':'Lille','Bordeaux':'Bordeaux','Nantes':'Nantes','Rennes':'Rennes','Nice':'Nice','Lens':'Lens','Auxerre':'Auxerre'}
ALIAS={}
for L,ln in LN.items():
    for f in sorted(glob.glob(f'/tmp/fb/{L}/*.csv')):
        s=f.split('/')[-1][:4]; y1=int(s[:2]); y1=1900+y1 if y1>90 else 2000+y1; lab=f"{y1}–{str(y1+1)[2:]}"
        d=pd.read_csv(f,usecols=['HomeTeam','AwayTeam','FTHG','FTAG']).dropna()
        if len(d)<200: continue
        pts={}
        for h,a,hg,ag in d.itertuples(index=False):
            ph,pa=(3,0) if hg>ag else (0,3) if hg<ag else (1,1)
            pts[h]=pts.get(h,0)+ph; pts[a]=pts.get(a,0)+pa
        top=sorted(pts.items(),key=lambda x:-x[1])[:8]
        B.add(f"A club’s share of the points won by the top eight in the {lab} {ln}","Football","club",{TM.get(k,k):v for k,v in top},lab,"Points recounted from every result at 3 for a win (even in seasons that used 2).",FDS)
for k,v in TM.items():
    if k!=v: ALIAS.setdefault(v,[]).append(k)
# World Cup
ta=pd.read_csv('/tmp/wc/team_appearances.csv'); WCS=[("Fjelstul World Cup Database (CC BY-SA 4.0)","https://github.com/jfjelstul/worldcup")]
for t,g in ta.groupby('tournament_name'):
    yr=t[:4]; men='Men' in t; gs=g.groupby('team_name').goals_for.sum()
    B.add(f"A team’s share of all the goals scored at the {yr} {'' if men else 'Women’s '}World Cup","Football","team",dict(gs),yr,"Shoot-out penalties not counted.",WCS)
men=ta[ta.tournament_name.str.contains('Men')]
B.add("A country’s share of all the goals ever scored at men’s World Cups","Football","country",dict(men.groupby('team_name').goals_for.sum().sort_values().tail(20)),"1930–2022","Top 20 teams; everyone else counts in the total.",WCS,total=men.goals_for.sum())
B.add("A country’s share of all men’s World Cup matches won","Football","country",dict(men.groupby('team_name').win.sum().sort_values().tail(20)),"1930–2022","Top 20 teams; shoot-out wins count as draws.",WCS,total=men.win.sum())
# Billboard
bb=pd.read_csv(TT+'2021-09-14/billboard.csv'); bb['d']=pd.to_datetime(bb.week_id,format='%m/%d/%Y'); bb['y']=bb.d.dt.year
BBS=[("Billboard Hot 100 via data.world/Sean Miller (TidyTuesday)",ttu('2021-09-14'))]
one=bb[bb.week_position==1]
def songlab(r): return f"{r.song} ({r.performer})"
for y,g in one.groupby('y'):
    if y<1959 or y>2020: continue
    c=g.groupby(['song','performer']).size(); tl=lambda t: t.title() if t.isupper() else t
    dup={s for (s,p) in c.index if sum(1 for (s2,_) in c.index if s2==s)>1}
    it={(f"{tl(s)} ({p})" if s in dup else tl(s)):n for (s,p),n in c.items()}
    B.add(f"A song’s share of the weeks at No. 1 in the US in {y}","Music","No. 1 song",it,str(y),"Billboard Hot 100.",BBS)
one=one.assign(dec=(one.y//10*10))
for dcd,g in one.groupby('dec'):
    if dcd<1960 or dcd>2010: continue
    c=g.groupby('performer').size().sort_values().tail(15)
    B.add(f"An artist’s share of the weeks at No. 1 in the US in the {dcd}s","Music","artist",dict(c),f"{dcd}s","Billboard Hot 100; top 15 acts, the rest count in the total.",BBS,total=len(g))
t10=bb[bb.week_position<=10]
for y,g in t10.groupby('y'):
    if y<1960 or y>2020 or y%2: continue
    c=g.groupby('performer').size().sort_values().tail(12)
    B.add(f"An artist’s share of all US Top 10 chart places in {y}","Music","artist",dict(c),str(y),"Billboard Hot 100 top 10, one place per song per week; top 12 acts shown.",BBS,total=len(g))
sp=pd.read_csv(TT+'2020-01-21/spotify_songs.csv')
B.add("A subgenre’s share of the songs on Spotify’s genre playlists","Music","subgenre",dict(sp.playlist_subgenre.value_counts().head(14)),"2020","Sampled from Spotify playlists.",[("spotifyr via TidyTuesday",ttu('2020-01-21'))],total=len(sp))
# F1
R='/tmp/tt/2021-09-07/'; ra=pd.read_csv(R+'races.csv'); ds=pd.read_csv(R+'driver_standings.csv'); dr=pd.read_csv(R+'drivers.csv'); cs=pd.read_csv(R+'constructor_standings.csv'); co=pd.read_csv(R+'constructors.csv')
F1S=[("Ergast F1 database via TidyTuesday",ttu('2021-09-07'))]
last=ra.sort_values('round').groupby('year').tail(1)[['raceId','year']]
x=ds.merge(last,on='raceId').merge(dr,on='driverId'); x['nm']=x.forename+' '+x.surname
for y,g in x.groupby('year'):
    if y>2020: continue
    g=g.sort_values('points',ascending=False).head(10)
    B.add(f"A driver’s share of the points scored by the top ten in the {y} F1 season","Sport","F1 driver",dict(zip(g.nm,g.points)),str(y),"Final championship standings.",F1S)
xc=cs.merge(last,on='raceId').merge(co,on='constructorId')
for y,g in xc.groupby('year'):
    if y%5 or y>2020: continue
    g=g.sort_values('points',ascending=False).head(10)
    B.add(f"A team’s share of the constructors’ points in the {y} F1 season","Sport","F1 team",dict(zip(g.name,g.points)),str(y),"Final constructors’ standings.",F1S)
# Tennis
gsl=pd.read_csv(TT+'2019-04-09/grand_slams.csv'); TS=[("Grand Slam champions (Wikipedia) via TidyTuesday",ttu('2019-04-09'))]
SL={'australian_open':'Australian Open','french_open':'French Open','wimbledon':'Wimbledon','us_open':'US Open'}
for gd,gl in [('Male','men’s'),('Female','women’s')]:
    g=gsl[(gsl.gender==gd)&(gsl.year>=1968)]
    B.add(f"A player’s share of all {gl} Grand Slam singles titles in the Open era (1968–2019)","Sport","tennis player",dict(g.name.value_counts().head(16)),"1968–2019","Through the 2019 US Open.",TS,total=len(g))
    for k,v in SL.items():
        h=g[g.grand_slam==k]
        B.add(f"A player’s share of the {gl} singles titles at {v} in the Open era (1968–2019)","Sport","tennis player",dict(h.name.value_counts().head(12)),"1968–2019","Through 2019.",TS,total=len(h))
tdf=pd.read_csv(TT+'2020-04-07/tdf_winners.csv')
B.add("A country’s share of all Tour de France wins","Sport","country",dict(tdf.nationality.str.strip().value_counts()),"1903–2019","Through 2019; Armstrong’s stripped titles are listed as no winner.",[("Tour de France winners via TidyTuesday",ttu('2020-04-07'))])
lm=pd.read_csv(TT+'2023-04-25/winners.csv',encoding='latin-1')
B.add("A country’s share of all London Marathon wins","Sport","country",dict(lm.Nationality.value_counts()),"1981–2022","All four races (men, women, wheelchair men and women).",[("London Marathon winners (Wikipedia) via TidyTuesday",ttu('2023-04-25'))])
# Olympics by sport
ol=pd.read_csv(TT+'2024-08-06/olympics.csv'); ol=ol[ol.medal.notna()]
OS=[("Olympic history (Kaggle/Sports Reference) via TidyTuesday",ttu('2024-08-06'))]
m=ol.drop_duplicates(['games','event','medal','noc'])
CN={'GBR':'Great Britain','USA':'United States','URS':'Soviet Union','GER':'Germany','FRA':'France','ITA':'Italy','CHN':'China','AUS':'Australia','HUN':'Hungary','SWE':'Sweden','JPN':'Japan','RUS':'Russia','FIN':'Finland','CAN':'Canada','NED':'Netherlands','ROU':'Romania','KOR':'South Korea','POL':'Poland','CUB':'Cuba','NOR':'Norway','DEN':'Denmark','BRA':'Brazil','ESP':'Spain','SUI':'Switzerland','BEL':'Belgium','NZL':'New Zealand','KEN':'Kenya','JAM':'Jamaica','GRE':'Greece','TUR':'Turkey','IRL':'Ireland','RSA':'South Africa','AUT':'Austria','CZE':'Czechia','BUL':'Bulgaria','UKR':'Ukraine','ETH':'Ethiopia','IND':'India','ARG':'Argentina','MEX':'Mexico','IRI':'Iran','GDR':'East Germany'}
for noc,nm in CN.items():
    for season in ['Summer','Winter']:
        g=m[(m.noc==noc)&(m.season==season)]
        if season=='Winter' and len(g)<60: continue
        B.add(f"A sport’s share of {nm}’s {season} Olympic medals","Olympics","sport",dict(g.sport.value_counts().head(14)),"1896–2016","All medals to Rio 2016 / PyeongChang 2018 excluded; team medals count once.",OS,total=len(g))
# Energy
e=pd.read_csv('/tmp/ow/energy.csv'); ES=[("Our World in Data energy dataset (Ember, Energy Institute)","https://github.com/owid/energy-data")]
SRC={'Coal':'coal','Gas':'gas','Oil':'oil','Nuclear':'nuclear','Hydro':'hydro','Wind':'wind','Solar':'solar','Bioenergy':'biofuel','Other renewables':'other_renewables'}
def mix(row):
    m={k:row.get(v+'_share_elec',0) for k,v in SRC.items() if pd.notna(row.get(v+'_share_elec',np.nan))}
    if 'Other renewables' in m and 'Bioenergy' in m: m['Other renewables']=max(0,m['Other renewables']-m['Bioenergy'])
    return m
C=['United Kingdom','France','Germany','Spain','Italy','Portugal','Ireland','Netherlands','Belgium','Denmark','Norway','Sweden','Finland','Poland','Austria','Switzerland','Greece','Czechia','Hungary','Romania','Ukraine','Russia','Turkey','United States','Canada','Mexico','Brazil','Argentina','Chile','Colombia','China','India','Japan','South Korea','Indonesia','Vietnam','Thailand','Philippines','Pakistan','Bangladesh','Australia','New Zealand','South Africa','Egypt','Morocco','Nigeria','Kenya','Saudi Arabia','Iran','Israel','United Arab Emirates','Iceland','Scotland']
for c in C:
    g=e[(e.country==c)&e.coal_share_elec.notna()]
    if not len(g): continue
    r=g.sort_values('year').iloc[-1]
    B.add(f"An energy source’s share of {c}’s electricity","Science & nature","energy source",mix(r),str(int(r.year)),"Share of electricity generated.",ES,total=100,deck="World")
for c,cat in [('World','Science & nature'),('Europe','Science & nature'),('United Kingdom','UK')]:
    for y in [1990,2000,2010,2015,2020]:
        g=e[(e.country==c)&(e.year==y)]
        if len(g): B.add(f"An energy source’s share of {'the world' if c=='World' else c}’s electricity in {y}","UK" if cat=='UK' else cat,"energy source",mix(g.iloc[0]),str(y),"Share of electricity generated.",ES,total=100,deck="World")
cc=e[e.iso_code.notna()&(e.iso_code.str.len()==3)]
yr=2024
for k,v in [('solar','solar'),('wind','wind'),('nuclear','nuclear'),('hydro','hydro'),('coal','coal'),('gas','gas')]:
    g=cc[cc.year==yr].set_index('country')[v+'_electricity'].dropna().sort_values()
    tot=e[(e.country=='World')&(e.year==yr)][v+'_electricity'].iloc[0]
    B.add(f"A country’s share of the world’s {k} power","Science & nature","country",dict(g.tail(14)),str(yr),"Electricity generated (TWh); top 14 shown.",ES,total=tot,deck="World")
# Population & GDP by groups
pop=pd.read_csv('/tmp/ow/pop.csv'); gdp=pd.read_csv('/tmp/ow/gdp.csv')
NM={'Korea, Rep.':'South Korea','Egypt, Arab Rep.':'Egypt','Iran, Islamic Rep.':'Iran','Russian Federation':'Russia','Turkiye':'Türkiye','Viet Nam':'Vietnam','Venezuela, RB':'Venezuela','Yemen, Rep.':'Yemen','Congo, Dem. Rep.':'DR Congo','Congo, Rep.':'Republic of the Congo','Slovak Republic':'Slovakia','Kyrgyz Republic':'Kyrgyzstan','Lao PDR':'Laos','Syrian Arab Republic':'Syria','Gambia, The':'Gambia','Bahamas, The':'Bahamas','Micronesia, Fed. Sts.':'Micronesia',"Cote d'Ivoire":"Côte d’Ivoire","Korea, Dem. People's Rep.":'North Korea','Brunei Darussalam':'Brunei','Cabo Verde':'Cape Verde'}
G={
'the EU':'AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE','the G7':'CAN FRA DEU ITA JPN GBR USA','the G20 countries':'ARG AUS BRA CAN CHN FRA DEU IND IDN ITA JPN KOR MEX RUS SAU ZAF TUR GBR USA',
'the BRICS countries':'BRA RUS IND CHN ZAF EGY ETH IRN ARE IDN','ASEAN':'BRN KHM IDN LAO MYS MMR PHL SGP THA VNM','NATO':'ALB BEL BGR CAN HRV CZE DNK EST FIN FRA DEU GRC HUN ISL ITA LVA LTU LUX MNE NLD MKD NOR POL PRT ROU SVK SVN ESP SWE TUR GBR USA','OPEC':'DZA COG GNQ GAB IRN IRQ KWT LBY NGA SAU ARE VEN',
'the Arab League':'DZA BHR COM DJI EGY IRQ JOR KWT LBN LBY MRT MAR OMN QAT SAU SOM SDN SYR TUN ARE YEM PSE','the eurozone':'AUT BEL HRV CYP EST FIN FRA DEU GRC IRL ITA LVA LTU LUX MLT NLD PRT SVK SVN ESP BGR',
'South America':'ARG BOL BRA CHL COL ECU GUY PRY PER SUR URY VEN','Central America and Mexico':'MEX GTM BLZ HND SLV NIC CRI PAN','the Nordic and Baltic countries':'DNK FIN ISL NOR SWE EST LVA LTU','Western Europe':'FRA DEU GBR IRL NLD BEL LUX CHE AUT','the Balkans':'ALB BIH BGR HRV GRC XKX MNE MKD ROU SRB SVN',
'the former Soviet Union':'ARM AZE BLR EST GEO KAZ KGZ LVA LTU MDA RUS TJK TKM UKR UZB','the former Yugoslavia':'SVN HRV BIH SRB MNE MKD XKX','West Africa':'BEN BFA CPV CIV GMB GHA GIN GNB LBR MLI MRT NER NGA SEN SLE TGO','East Africa':'KEN TZA UGA RWA BDI SSD ETH SOM','Southern Africa':'ZAF NAM BWA ZWE ZMB MOZ MWI AGO LSO SWZ MDG',
'the Middle East':'BHR CYP EGY IRN IRQ ISR JOR KWT LBN OMN QAT SAU SYR TUR ARE YEM','South Asia':'AFG BGD BTN IND MDV NPL PAK LKA','Oceania':'AUS NZL PNG FJI SLB VUT WSM KIR TON FSM','the Caribbean':'CUB DOM HTI JAM TTO BHS BRB LCA GRD VCT ATG DMA KNA','Eastern Europe':'POL CZE SVK HUN ROU BGR UKR BLR MDA RUS'}
POLIT={'the EU','the G7','the G20 countries','the BRICS countries','ASEAN','NATO','OPEC','the Arab League','the eurozone'}
WB=[("World Bank via datasets/population","https://github.com/datasets/population"),]; WBG=[("World Bank via datasets/gdp","https://github.com/datasets/gdp")]
def series(df,codes,y):
    g=df[(df.Year==y)&df['Country Code'].isin(codes)]; return {NM.get(a,a):v for a,v in zip(g['Country Name'],g.Value)}
for gname,codes in G.items():
    codes=codes.split()
    for y in [1960,1990,2024]:
        it=series(pop,codes,y)
        if len(it)<0.9*len(codes): continue
        B.add(f"A country’s share of the population of {gname} in {y}" if y!=2024 else f"A country’s share of the population of {gname}","People & society" if gname in POLIT else "Geography","country",it,str(y),"Today’s members, counted back in time." if y<2024 else "World Bank estimate.",WB,deck="World")
    for y in [1980,2000,2024]:
        it=series(gdp,codes,y)
        if len(it)<0.9*len(codes): continue
        B.add(f"A country’s share of the GDP of {gname} in {y}" if y!=2024 else f"A country’s share of the GDP of {gname}","Money & business","country",it,str(y),"Current US dollars.",WBG,deck="World")
REG={'East Asia & Pacific':'East Asia and Pacific','Europe & Central Asia':'Europe and Central Asia','Latin America & Caribbean':'Latin America and Caribbean','Middle East, North Africa, Afghanistan & Pakistan':'Middle East, North Africa and Pakistan','North America':'North America','South Asia':'South Asia','Sub-Saharan Africa':'Sub-Saharan Africa'}
for y in [1960,1980,2000,2024]:
    g=pop[(pop.Year==y)&pop['Country Name'].isin(REG)]
    B.add(f"A region’s share of the world’s population in {y}","Geography","world region",{REG[a]:v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank regions.",WB,deck="World")
for y in [1970,1990,2010,2024]:
    g=gdp[(gdp.Year==y)&gdp['Country Name'].isin(REG)]
    B.add(f"A region’s share of the world’s GDP in {y}","Money & business","world region",{REG[a]:v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank regions, current US dollars.",WBG,deck="World")
for y in [1960,1980,2000]:
    g=gdp[(gdp.Year==y)&(gdp['Country Code'].str.len()==3)]
    allc=set(pop[pop.Year==2020]['Country Code']); 
    w=gdp[(gdp.Year==y)&(gdp['Country Name']=='World')].Value.iloc[0]
    g=g[~g['Country Name'].str.contains('income|IDA|IBRD|World|Euro|Asia|Africa|America|Arab|OECD|dividend|states|Europe|Union|members|Fragile|Heavily|Least|Middle East|Pacific|Caribbean|Sub-Saharan|Central|small|total|blend|only',regex=True)]
    g=g.sort_values('Value').tail(15)
    B.add(f"A country’s share of the world’s GDP in {y}","Money & business","country",{NM.get(a,a):v for a,v in zip(g['Country Name'],g.Value)},str(y),"Top 15 economies; the rest count in the total.",WBG,total=w,deck="World")
# Diets
fc=pd.read_csv(TT+'2020-02-18/food_consumption.csv'); FCS=[("nu3 Food Carbon Footprint Index (FAO data) via TidyTuesday",ttu('2020-02-18'))]
FN={'Milk - inc. cheese':'Milk and cheese','Wheat and Wheat Products':'Wheat','Nuts inc. Peanut Butter':'Nuts','Lamb & Goat':'Lamb and goat'}
for c in ['United Kingdom','USA','France','Germany','Italy','Spain','Ireland','Netherlands','Sweden','Finland','Norway','Denmark','Poland','Greece','Portugal','Switzerland','Russia','Turkey','Japan','China','India','South Korea','Thailand','Vietnam','Indonesia','Philippines','Australia','New Zealand','Canada','Mexico','Brazil','Argentina','Chile','Peru','Colombia','Egypt','Nigeria','Kenya','South Africa','Ethiopia','Morocco','Iran','Saudi Arabia','Israel','Pakistan','Bangladesh','Iceland','Hungary','Austria','Belgium']:
    g=fc[fc.country==c]
    if not len(g): continue
    nm={'USA':'the US','United Kingdom':'the UK','Netherlands':'the Netherlands','Philippines':'the Philippines'}.get(c,c)
    B.add(f"A food’s share of the kilos of staple foods eaten in {nm}","Food & drink","food",{FN.get(a,a):v for a,v in zip(g.food_category,g.consumption)},"2018","11 staples (meat, fish, eggs, dairy, wheat, rice, soy, nuts), kg per person.",FCS,deck="World")
# Movies per year (The Numbers via 538)
mp=pd.read_csv(TT+'2018-10-23/movie_profit.csv'); mp['y']=pd.to_datetime(mp.release_date,format='%m/%d/%Y',errors='coerce').dt.year
MPS=[("The Numbers via FiveThirtyEight (TidyTuesday)",ttu('2018-10-23'))]
for y,g in mp.groupby('y'):
    if y<1980 or y>2017: continue
    g=g.sort_values('worldwide_gross').tail(10)
    B.add(f"A film’s share of the worldwide takings of {int(y)}’s ten biggest films","Film & TV","film",dict(zip(g.movie,g.worldwide_gross)),str(int(y)),"Among films with a known budget; not inflation-adjusted.",MPS)
B.add("A studio’s share of the films in The Numbers’ big-budget list","Film & TV","studio",dict(mp.distributor.value_counts().head(12)),"1936–2017","3,400 films with known budgets.",MPS,total=len(mp))
for gnr,g in mp.groupby('genre'):
    B.add(f"A studio’s share of Hollywood’s {gnr.lower()} films","Film & TV","studio",dict(g.distributor.value_counts().head(10)),"1936–2017","Films with a known budget.",MPS,total=len(g))
# Global batch
B.add("A country’s share of the world’s nuclear warheads","History & politics","country",{"Russia":5420,"United States":5042,"China":620,"France":370,"United Kingdom":225,"India":190,"Pakistan":170,"Israel":90,"North Korea":60},"2026","Total inventory, estimates.",[("Status of World Nuclear Forces 2026, FAS","https://fas.org/issues/nuclear-weapons/status-world-nuclear-forces/embed/")],total=12187,deck="World")
B.add("A country’s share of the military spending of the world’s 15 biggest spenders","History & politics","country",{"United States":954,"China":336,"Russia":190,"Germany":114,"India":92.1,"United Kingdom":89.0,"Ukraine":84.1,"Saudi Arabia":83.2,"France":68.0,"Japan":62.2,"Israel":48.3,"Italy":48.1,"South Korea":47.8,"Poland":46.8,"Spain":40.2},"2025","US$ billions, SIPRI.",[("SIPRI Trends in World Military Expenditure 2025","https://www.sipri.org/sites/default/files/2026-04/2604_milex_2025.pdf"),("Top 15 table, Migflug","https://migflug.com/afterburner/wp-content/uploads/sites/4/2026/08/military-spending-top-15-2025-sipri.html")],deck="World")
B.add("Which worries people most around the world (share naming it in their top three)","People & society","worry",{"Crime and violence":32,"Inflation":32,"Unemployment":29,"Poverty and inequality":29,"Corruption":28,"Rise of extremism":10,"Coronavirus":2},"June 2026","Ipsos What Worries the World, 30-country average; people pick three, so shares add up to more than 100%.",[("Ipsos What Worries the World, June 2026","https://www.ipsos.com/sites/default/files/ct/news/documents/2026-07/What%20Worries%20the%20World%20June%2026.pdf")],total=100,structure="poll",deck="World")
# History & misc TT
em=pd.read_csv(TT+'2019-08-13/emperors.csv',encoding='latin-1'); ES2=[("Roman emperors (Wikipedia) via TidyTuesday",ttu('2019-08-13'))]
B.add("A cause of death’s share of all Roman emperors","History & politics","cause of death",dict(em.cause.value_counts()),"26 BC–AD 395","Principate and Dominate emperors, 68 in all.",ES2,minn=5)
B.add("A Roman dynasty’s share of all Roman emperors","History & politics","dynasty",dict(em.dynasty.value_counts()),"26 BC–AD 395","68 emperors.",ES2)
B.add("A birth province’s share of all Roman emperors","History & politics","province",dict(em.birth_prv.value_counts()),"26 BC–AD 395","Where known.",ES2)
la=pd.read_csv(TT+'2019-01-15/launches.csv'); SC={'SU':'Soviet Union','US':'United States','RU':'Russia','CN':'China','F':'France (Europe)','J':'Japan','IN':'India','I-ESA':'Europe (ESA)','IL':'Israel','UK':'United Kingdom','I':'Italy','IR':'Iran','KP':'North Korea','KR':'South Korea','BR':'Brazil','CYM':'Sea Launch'}
B.add("A country’s share of all orbital rocket launches","History & politics","country",{SC.get(k,k):v for k,v in la.state_code.value_counts().items()},"1957–2018","Including failures.",[("JSR Launch Vehicle Database via TidyTuesday",ttu('2019-01-15'))])
er=pd.read_csv(TT+'2020-05-12/eruptions.csv'); er=er[(er.start_year>=1900)&(er.eruption_category=='Confirmed Eruption')]
B.add("A volcano’s share of all confirmed eruptions since 1900","Science & nature","volcano",dict(er.volcano_name.value_counts().head(15)),"1900–2020","Smithsonian Global Volcanism Program; top 15.",[("Smithsonian GVP via TidyTuesday",ttu('2020-05-12'))],total=len(er))
pl=pd.read_csv(TT+'2021-01-26/plastics.csv'); pl=pl[~pl.parent_company.isin(['Grand Total','Unbranded','null','NULL'])]
B.add("A company’s share of the branded plastic picked up in global litter clean-ups","Science & nature","company",dict(pl.groupby('parent_company').grand_total.sum().sort_values().tail(12)),"2019–2020","Break Free From Plastic brand audit; top 12.",[("Break Free From Plastic via TidyTuesday",ttu('2021-01-26'))],total=pl.grand_total.sum())
uf=pd.read_csv(TT+'2019-06-25/ufo_sightings.csv')
B.add("A shape’s share of all reported UFO sightings","People & society","UFO shape",dict(uf.ufo_shape.value_counts().head(14)),"1910–2014","NUFORC reports.",[("NUFORC via TidyTuesday",ttu('2019-06-25'))],total=len(uf))
hp=pd.read_csv(TT+'2023-10-10/haunted_places.csv')
B.add("A state’s share of America’s haunted places","Geography","US state",dict(hp.state.value_counts().head(15)),"2023","Shadowlands Haunted Places Index; top 15.",[("Shadowlands index via TidyTuesday",ttu('2023-10-10'))],total=len(hp))
ch=pd.read_csv(TT+'2022-01-18/chocolate.csv'); CS2=[("Flavors of Cacao via TidyTuesday",ttu('2022-01-18'))]
B.add("A country’s share of the cocoa beans in reviewed craft chocolate bars","Food & drink","bean origin",dict(ch.country_of_bean_origin.value_counts().head(14)),"2006–2021","2,500 bars.",CS2,total=len(ch))
B.add("A country’s share of the world’s reviewed craft chocolate makers","Food & drink","country",dict(ch.company_location.value_counts().head(14)),"2006–2021","Bars by maker location.",CS2,total=len(ch))
yt=pd.read_csv(TT+'2021-03-02/youtube.csv')
B.add("A brand’s share of the best-known Super Bowl ads","Money & business","brand",dict(yt.brand.value_counts()),"2000–2020","Ten big advertisers tracked by FiveThirtyEight.",[("FiveThirtyEight via TidyTuesday",ttu('2021-03-02'))])
hm=pd.read_csv(TT+'2022-11-01/horror_movies.csv'); LG={'en':'English','es':'Spanish','ja':'Japanese','fr':'French','pt':'Portuguese','de':'German','it':'Italian','ko':'Korean','tl':'Tagalog','ru':'Russian','zh':'Chinese','th':'Thai','tr':'Turkish','id':'Indonesian','hi':'Hindi','cn':'Cantonese'}
B.add("A language’s share of horror films","Film & TV","language",{LG.get(k,k):v for k,v in hm.original_language.value_counts().head(14).items()},"1950–2022","TMDB horror films.",[("TMDB via TidyTuesday",ttu('2022-11-01'))],total=len(hm))
hm['dec']=pd.to_datetime(hm.release_date,errors='coerce').dt.year//10*10
B.add("A decade’s share of all horror films ever made","Film & TV","decade",{f"{int(k)}s":v for k,v in hm.dec.value_counts().items()},"1950–2022","TMDB horror films.",[("TMDB via TidyTuesday",ttu('2022-11-01'))])
dw=pd.read_csv(TT+'2023-11-28/drwho_writers.csv')
B.add("A writer’s share of modern Doctor Who episodes","Film & TV","writer",dict(dw.writer.value_counts().head(12)),"2005–2022","Episodes can have more than one writer.",[("Doctor Who episodes via TidyTuesday",ttu('2023-11-28'))],total=len(dw))
br=pd.read_csv(TT+'2023-02-21/bob_ross.csv'); cols=[c for c in br.columns if c[0].isupper()]
B.add("Which paints Bob Ross used (share of his paintings using each)","Film & TV","paint colour",{c.replace('_',' '):br[c].sum()/len(br)*100 for c in cols},"1983–1994","403 paintings; most use many colours.",[("Bob Ross paintings via TidyTuesday",ttu('2023-02-21'))],total=100,structure="poll")
sl=pd.read_csv(TT+'2025-02-04/simpsons_script_lines.csv',low_memory=False); sl=sl[sl.speaking_line.astype(str).str.lower()=='true']
B.add("A character’s share of the spoken lines in The Simpsons","Film & TV","character",dict(sl.raw_character_text.value_counts().head(14)),"Seasons 21–27","Lines spoken in the episodes in the dataset.",[("The Simpsons scripts (Kaggle) via TidyTuesday",ttu('2025-02-04'))],total=len(sl))
gm=pd.read_csv(TT+'2025-06-03/gutenberg_metadata.csv'); GS=[("Project Gutenberg via gutenbergr (TidyTuesday)",ttu('2025-06-03'))]
LG2={'en':'English','fr':'French','fi':'Finnish','de':'German','nl':'Dutch','it':'Italian','es':'Spanish','pt':'Portuguese','zh':'Chinese','el':'Greek','la':'Latin','eo':'Esperanto','sv':'Swedish','hu':'Hungarian','da':'Danish','tl':'Tagalog'}
B.add("A language’s share of the free books on Project Gutenberg","Books","language",{LG2.get(k,k):v for k,v in gm.language.value_counts().head(14).items()},"2025","Every catalogued text.",GS,total=len(gm))
au=gm[gm.has_text==True].author.value_counts().drop(['Various','Anonymous','Unknown'],errors='ignore').head(14)
B.add("An author’s share of the books by the 14 most-published authors on Project Gutenberg","Books","author",dict(au),"2025","Counted by catalogue entry.",GS)
ALIAS.update({"United States":["USA","America","US"],"United Kingdom":["UK","Britain","Great Britain"],"Russia":["Russian Federation"],"Milk and cheese":["Milk","Dairy","Cheese"]})
if __name__=='__main__':
    print(len(B.Q)); import collections; print(collections.Counter(q['cat'] for q in B.Q))
    print(B.commit(ALIAS,'2026-12-data-9'))
