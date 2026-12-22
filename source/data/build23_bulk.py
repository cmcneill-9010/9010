import pandas as pd, numpy as np, re, json
from qlib import Builder, ttu
import build22_bulk as b22
B=Builder('v3_bulk_2026b'); D='/tmp/d2/'; TT='/tmp/tt/'; ALIAS={}
# Goodreads
gb=pd.read_csv(D+'goodbooks.csv'); gb['a1']=gb.authors.str.split(',').str[0].str.strip()
gb['t']=gb.title.astype(str).str.replace(r'\s*\([^)]*#[^)]*\)\s*$','',regex=True).str.strip()
gb=gb[~gb.title.str.contains(r'Box|Boxed|Collection|Complete|Set\b|Omnibus|Trilogy|Books \d|#\d+-\d+',regex=True)]
GBS=[("goodbooks-10k (Goodreads ratings), Zygmunt Zając","https://github.com/zygmuntz/goodbooks-10k")]
AU=['J.K. Rowling','J.R.R. Tolkien','Jane Austen','Charles Dickens','Stephen King','Agatha Christie','George Orwell','Roald Dahl','Terry Pratchett','George R.R. Martin','Dan Brown','Neil Gaiman','Margaret Atwood','William Shakespeare','C.S. Lewis','Ernest Hemingway','F. Scott Fitzgerald','John Steinbeck','Mark Twain','Kurt Vonnegut','Ian McEwan','Kazuo Ishiguro','Paulo Coelho','Haruki Murakami','John Grisham','James Patterson','Nicholas Sparks','Jodi Picoult','Lee Child','Dr. Seuss','Rick Riordan','Suzanne Collins','Stephenie Meyer','Cassandra Clare','John Green','Michael Crichton','Douglas Adams','Philip Pullman','Ken Follett','Bill Bryson','Sophie Kinsella','Nick Hornby','Thomas Hardy','Oscar Wilde','Virginia Woolf','Leo Tolstoy','Fyodor Dostoyevsky','Arthur Conan Doyle','Lewis Carroll','Jules Verne','H.G. Wells','Aldous Huxley','Ray Bradbury','Isaac Asimov','Frank Herbert','Gillian Flynn','Khaled Hosseini','Malcolm Gladwell','David Sedaris','Anne Rice','Diana Gabaldon','Brandon Sanderson','Robert Jordan','Jim Butcher','Lemony Snicket','Ann M. Martin','Enid Blyton','Jacqueline Wilson','Anthony Horowitz','Philippa Gregory','Hilary Mantel','Zadie Smith','Toni Morrison','Gabriel García Márquez','Victor Hugo','Alexandre Dumas','Charlotte Brontë','Daphne du Maurier','Ian Fleming','John le Carré','Sally Rooney','Colleen Hoover','Sarah J. Maas']
for a in AU:
    g=gb[gb.a1==a].sort_values('ratings_count',ascending=False).drop_duplicates('t').head(12)
    B.add(f"A book’s share of the Goodreads ratings for {a}’s 12 most-rated books" if len(g)>=12 else f"A book’s share of the Goodreads ratings for {a}’s most-rated books","Books","book",dict(zip(g.t,g.ratings_count)),"2017","Goodreads ratings counts from the 10,000 most-rated books.",GBS)
B.add("An author’s share of Goodreads’ 10,000 most-rated books","Books","author",dict(gb.a1.value_counts().head(16)),"2017","Top 16 authors by number of books.",GBS,total=len(gb))
gb['dec']=(gb.original_publication_year//10*10)
dd=gb[gb.dec>=1900].dec.value_counts(); B.add("A decade’s share of Goodreads’ 10,000 most-rated books","Books","decade",{f"{int(k)}s":v for k,v in dd.items()},"2017","Books first published since 1900.",GBS,total=len(gb))
top=gb.sort_values('ratings_count',ascending=False).head(15)
B.add("A book’s share of the ratings for Goodreads’ 15 most-rated books","Books","book",dict(zip(top.t,top.ratings_count)),"2017","Goodreads ratings counts.",GBS)
# NYT
ny=pd.read_csv(D+'nyt.tsv',sep='\t'); NYS=[("NYT Hardcover Fiction bestsellers (Post45 Data Collective) via TidyTuesday",ttu('2022-05-10'))]
for y,g in ny.groupby('year'):
    if y<1950 or y>2019: continue
    c=g.groupby('author').total_weeks.sum().sort_values().tail(12)
    B.add(f"An author’s share of the weeks on the New York Times bestseller list for novels first listed in {y}","Books","author",dict(c),str(y),"Hardcover fiction; top 12 authors.",NYS,total=g.total_weeks.sum())
ny['dec']=ny.year//10*10
for dcd,g in ny.groupby('dec'):
    if dcd<1940 or dcd>2010: continue
    c=g.groupby('author').total_weeks.sum().sort_values().tail(14)
    B.add(f"An author’s share of the weeks on the New York Times fiction bestseller list in the {dcd}s","Books","author",dict(c),f"{dcd}s","Top 14 authors.",NYS,total=g.total_weeks.sum())
t=ny.sort_values('total_weeks').tail(15); B.add("A novel’s share of the weeks spent on the NYT bestseller list by the 15 longest-running novels","Books","novel",{r.title.strip('"').title():r.total_weeks for r in t.itertuples()},"1931–2020","Hardcover fiction.",NYS)
# Oscars
os_=pd.read_csv(D+'oscars.csv',sep='\t'); os_['W']=os_.Winner.astype(str).str.lower().isin(['true','1','yes'])
OSC=[("Academy Awards database (DLu/oscar_data)","https://github.com/DLu/oscar_data")]
w=os_[os_.W&os_.Film.notna()]; w['yr']=w.Year.astype(str).str[:4].astype(int)
B.add("A film’s share of the Oscars won by the 15 most-awarded films","Film & TV","film",dict(w.Film.value_counts().head(15)),"1929–2025","Competitive Oscars.",OSC)
for dcd in range(1930,2030,10):
    g=w[(w.yr>=dcd)&(w.yr<dcd+10)]
    B.add(f"A film’s share of the Oscars won by the {dcd}s’ ten most-awarded films","Film & TV","film",dict(g.Film.value_counts().head(10)),f"{dcd}s","Competitive Oscars, by ceremony year.",OSC)
intl=os_[os_.W&os_.CanonicalCategory.str.contains('INTERNATIONAL FEATURE',na=False)]
B.add("A country’s share of Oscars for Best International Feature","Film & TV","country",dict(intl.Name.value_counts()),"1957–2025","Formerly Best Foreign Language Film.",OSC)
act=os_[os_.W&os_.Class.eq('Acting')]
B.add("An actor’s share of the acting Oscars won by the 16 most-awarded actors","Film & TV","actor",dict(act.Name.value_counts().head(16)),"1929–2025","Lead and supporting.",OSC)
nom=os_[os_.Class.eq('Acting')]; B.add("An actor’s share of the acting nominations of the 15 most-nominated actors","Film & TV","actor",dict(nom.Name.value_counts().head(15)),"1929–2025","Lead and supporting.",OSC)
dirw=os_[os_.W&os_.CanonicalCategory.eq('DIRECTING')]; B.add("A director’s share of Best Director Oscars won by the most-awarded directors","Film & TV","director",dict(dirw.Name.value_counts().head(14)),"1929–2025","Directors with the most wins.",OSC,minn=7)
# Netflix engagement
for kind,f in [('show','nfx_shows.csv'),('film','nfx_movies.csv')]:
    nx=pd.read_csv(D+f)
    for rep,g in nx.groupby('report'):
        g=g.dropna(subset=['views']).sort_values('views').tail(10)
        lab=rep.replace('Jan-Jun',' (Jan–Jun)').replace('Jul-Dec',' (Jul–Dec)')
        B.add(f"A {kind}’s share of the views of Netflix’s ten most-watched {kind}s in {lab}","Film & TV",kind,{re.sub(r': (Limited )?Series$| // .*','',t):v for t,v in zip(g.title,g.views)},lab,"Netflix engagement report views.",[("Netflix ‘What We Watched’ reports via TidyTuesday",ttu('2025-07-29'))])
nt=pd.read_csv(TT+'2021-04-20/netflix_titles.csv'); NTS=[("Netflix titles (Kaggle) via TidyTuesday",ttu('2021-04-20'))]
B.add("A country’s share of the films and shows on Netflix","Film & TV","country",dict(nt.country.dropna().str.split(', ').explode().value_counts().head(14)),"2021","Co-productions count for each country.",NTS)
B.add("A genre’s share of the genre tags on Netflix films","Film & TV","genre",dict(nt[nt.type=='Movie'].listed_in.str.split(', ').explode().value_counts().head(14)),"2021","Titles carry up to three tags.",NTS)
B.add("A genre’s share of the genre tags on Netflix TV shows","Film & TV","genre",dict(nt[nt.type=='TV Show'].listed_in.str.split(', ').explode().value_counts().head(14)),"2021","Titles carry up to three tags.",NTS)
# Billboard artists
bb=b22.bb; BBS=b22.BBS; tl=lambda t: t.title() if t.isupper() else t
ART=['The Beatles','Elvis Presley','Madonna','Michael Jackson','Elton John','Taylor Swift','Drake','Rihanna','Mariah Carey','Whitney Houston','Stevie Wonder','The Rolling Stones','Prince','Janet Jackson','Beyonce','Justin Bieber','Ed Sheeran','Bruno Mars','Katy Perry','Lady Gaga','Ariana Grande','Eminem','Kanye West','The Weeknd','Post Malone','Bon Jovi','Queen','Phil Collins','Bee Gees','Billy Joel','Aretha Franklin','The Beach Boys','Britney Spears','Usher','Chris Brown','Maroon 5','Coldplay','P!nk','Kelly Clarkson','Bruce Springsteen','George Michael','Celine Dion','Lionel Richie','Daryl Hall John Oates','Fleetwood Mac','Duran Duran','Miley Cyrus','Shania Twain','Backstreet Boys','One Direction','Rod Stewart','Paul McCartney','Neil Diamond','Barbra Streisand','Cher','Tina Turner','Bob Seger','Aerosmith','Linkin Park','Imagine Dragons','Nickelback','Green Day','Destiny\'s Child','TLC','Boyz II Men','Jennifer Lopez','Christina Aguilera','Justin Timberlake','Nelly','50 Cent','Lil Wayne','Nicki Minaj','Dua Lipa','Harry Styles','Shawn Mendes','Selena Gomez','Demi Lovato','Sam Smith','Adele','Lizzo','Billie Eilish','Doja Cat','Bad Bunny','Glee Cast']
for a in ART:
    g=bb[bb.performer==a].groupby('song').size().sort_values().tail(12)
    nm={'Beyonce':'Beyoncé','Daryl Hall John Oates':'Hall & Oates','P!nk':'Pink'}.get(a,a)
    pos=nm+("’" if nm.endswith('s') else "’s")
    B.add(f"A song’s share of the weeks {pos} {len(g)} biggest hits spent on the US Hot 100","Music","song",{tl(k):v for k,v in g.items()},"1958–2021","Solo-credited chart runs only.",BBS)
t10=bb[bb.week_position<=10]
for y,g in t10.groupby('y'):
    if y<1961 or y>2019 or y%2==0: continue
    c=g.groupby('performer').size().sort_values().tail(12)
    B.add(f"An artist’s share of all US Top 10 chart places in {y}","Music","artist",dict(c),str(y),"Billboard Hot 100 top 10, one place per song per week; top 12 acts shown.",BBS,total=len(g))
# CO2
co=pd.read_csv(D+'co2.csv'); COS=[("Our World in Data CO₂ dataset (Global Carbon Project)","https://github.com/owid/co2-data")]
cc=co[co.iso_code.notna()&(co.iso_code.str.len()==3)&~co.iso_code.str.startswith('OWID')]
for y,cat in [(1900,'History & politics'),(1950,'History & politics'),(1990,'Science & nature'),(2024,'Science & nature')]:
    g=cc[cc.year==y].set_index('country').co2.dropna().sort_values().tail(14); tot=co[(co.country=='World')&(co.year==y)].co2.iloc[0]
    B.add(f"A country’s share of the world’s CO₂ emissions in {y}" if y<2024 else "A country’s share of the world’s CO₂ emissions","" or cat,"country",dict(g),str(y),"Fossil fuels and industry; top 14.",COS,total=tot,deck="World")
g=cc.groupby('country').co2.sum().sort_values().tail(14); tot=co[co.country=='World'].co2.sum()
B.add("A country’s share of all the CO₂ ever emitted","Science & nature","country",dict(g),"1750–2024","Cumulative fossil and industry CO₂; top 14.",COS,total=tot,deck="World")
for cont in ['Europe','Asia','Africa','South America','North America','Oceania']:
    mem=set(co[(co.country==cont)].index)  # placeholder
cm=json.load(open(D+'countries.json')); REG={x['cca3']:(x.get('region'),x.get('subregion')) for x in cm}
for cont in ['Europe','Asia','Africa','Americas']:
    codes=[k for k,v in REG.items() if v[0]==cont]
    g=cc[(cc.year==2024)&cc.iso_code.isin(codes)].set_index('country').co2.dropna().sort_values()
    B.add(f"A country’s share of {cont}’s CO₂ emissions" if cont!='Americas' else "A country’s share of the Americas’ CO₂ emissions","Science & nature","country",dict(g.tail(14)),"2024","Fossil fuels and industry.",COS,total=g.sum(),deck="World")
# Maddison
md=pd.read_csv(D+'maddison.csv'); MDS=[("Maddison Project Database 2020 via Our World in Data","https://github.com/owid/owid-datasets")]
EXC=re.compile('World|Europe|Asia|Africa|America|Former|Offshoots|Latin|Eastern|Western|Oceania|Middle|Sub-|USSR|Yugoslavia|Czechoslovakia')
for y in [1820,1870,1913,1950]:
    g=md[(md.Year==y)&~md.Entity.str.contains(EXC)].dropna(subset=['GDP']).set_index('Entity').GDP.sort_values()
    wt=md[(md.Year==y)&(md.Entity=='World')].GDP
    B.add(f"A country’s share of the world economy in {y}","History & politics","country",dict(g.tail(14)),str(y),"Maddison GDP estimates (2011 dollars); top 14.",MDS,total=wt.iloc[0] if len(wt) and wt.notna().iloc[0] else g.sum(),deck="World")
    g=md[(md.Year==y)&~md.Entity.str.contains(EXC)].dropna(subset=['Population']).set_index('Entity').Population.sort_values()
    wt=md[(md.Year==y)&(md.Entity=='World')].Population
    B.add(f"A country’s share of the world’s population in {y}","History & politics","country",dict(g.tail(14)),str(y),"Maddison estimates; top 14.",MDS,total=wt.iloc[0] if len(wt) and wt.notna().iloc[0] else g.sum(),deck="World")
EU=['United Kingdom','France','Germany','Italy','Spain','Netherlands','Belgium','Switzerland','Austria','Sweden','Denmark','Norway','Portugal','Ireland','Finland','Greece','Poland','Hungary','Romania','Bulgaria']
for y in [1870,1913,1950,1973]:
    g=md[(md.Year==y)&md.Entity.isin(EU)].dropna(subset=['GDP']).set_index('Entity').GDP
    B.add(f"A country’s share of Europe’s economy in {y} (20 countries)","History & politics","country",dict(g),str(y),"Maddison GDP estimates for 20 European countries.",MDS,deck="World")
# Refugees
rf=pd.read_csv(D+'refugees.csv'); RFS=[("UNHCR Refugee Data Finder via TidyTuesday",ttu('2023-08-22'))]
for y,g in rf.groupby('year'):
    o=g.groupby('coo_name').refugees.sum().sort_values().tail(14); a=g.groupby('coa_name').refugees.sum().sort_values().tail(14)
    B.add(f"A country’s share of the world’s refugees by country of origin in {y}","People & society","country of origin",dict(o),str(y),"Refugees under UNHCR’s mandate; top 14.",RFS,total=g.refugees.sum(),deck="World")
    B.add(f"A country’s share of the world’s refugees by host country in {y}","People & society","host country",dict(a),str(y),"Refugees under UNHCR’s mandate; top 14.",RFS,total=g.refugees.sum(),deck="World")
pw=pd.read_csv(D+'passwords.csv').dropna(subset=['category'])
B.add("A type of password’s share of the 500 most common passwords","People & society","password type",dict(pw.category.value_counts()),"2019","Information is Beautiful.",[("Information is Beautiful via TidyTuesday",ttu('2020-01-14'))])
er=pd.read_csv(TT+'2022-03-08/erasmus.csv'); ES=[("EU Erasmus+ mobility data via TidyTuesday",ttu('2022-03-08'))]
EN={'DE':'Germany','FR':'France','ES':'Spain','IT':'Italy','PL':'Poland','UK':'United Kingdom','NL':'Netherlands','BE':'Belgium','PT':'Portugal','TR':'Turkey','RO':'Romania','CZ':'Czechia','AT':'Austria','HU':'Hungary','SE':'Sweden','FI':'Finland','DK':'Denmark','IE':'Ireland','EL':'Greece','LT':'Lithuania','LV':'Latvia','SK':'Slovakia','SI':'Slovenia','HR':'Croatia','BG':'Bulgaria','EE':'Estonia','NO':'Norway','MK':'North Macedonia','RS':'Serbia','IS':'Iceland','LU':'Luxembourg','CY':'Cyprus','MT':'Malta','LI':'Liechtenstein'}
for col,lab in [('sending_country_code','sent abroad'),('receiving_country_code','welcomed')]:
    s=er.groupby(col).participants.sum().sort_values().tail(14)
    B.add(f"A country’s share of the Erasmus+ participants it {lab}" if False else f"A country’s share of all Erasmus+ trips, by country {'sending' if 'send' in col else 'hosting'}","People & society","country",{EN.get(k,k):v for k,v in s.items()},"2014–2020","Erasmus+ mobility; top 14.",ES,total=er.participants.sum(),deck="World")
# Airports
ap=pd.read_csv(D+'airports.csv',keep_default_na=False); APS=[("OurAirports via datasets/airport-codes","https://github.com/datasets/airport-codes")]
c2={x['cca2']:x['name']['common'] for x in cm}; r2={x['cca2']:x.get('region') for x in cm}
lg=ap[ap.type=='large_airport']
for cont in ['Europe','Asia','Africa','Americas','Oceania']:
    g=lg[lg.iso_country.map(r2)==cont].iso_country.value_counts()
    B.add(f"A country’s share of {cont if cont!='Americas' else 'the Americas'}’s large airports","Geography","country",{c2.get(k,k):v for k,v in g.head(14).items()},"2025","OurAirports ‘large airport’ class.",APS,total=g.sum(),deck="World")
for ty,lab in [('medium_airport','medium-sized airports'),('heliport','heliports'),('seaplane_base','seaplane bases')]:
    g=ap[ap.type==ty].iso_country.value_counts()
    B.add(f"A country’s share of the world’s {lab}","Geography","country",{c2.get(k,k):v for k,v in g.head(14).items()},"2025","OurAirports.",APS,total=g.sum(),deck="World")
# More GDP years, UK electricity years, more diets, energy production
gdp=b22.gdp; pop=b22.pop
for gname,codes in b22.G.items():
    codes=codes.split()
    for y in [1970,1990,2010]:
        it=b22.series(gdp,codes,y)
        if len(it)<0.9*len(codes): continue
        B.add(f"A country’s share of the GDP of {gname} in {y}","Money & business","country",it,str(y),"Current US dollars.",b22.WBG,deck="World")
    if gname in b22.POLIT:
        for y in [1975,2005]:
            it=b22.series(pop,codes,y)
            if len(it)>=0.9*len(codes): B.add(f"A country’s share of the population of {gname} in {y}","People & society","country",it,str(y),"Today’s members, counted back in time.",b22.WB,deck="World")
for y in [1960,1980,2000]:
    g=pop[(pop.Year==y)&(pop['Country Code'].isin(set(cc.iso_code)))].sort_values('Value').tail(15); w=pop[(pop.Year==y)&(pop['Country Name']=='World')].Value.iloc[0]
    B.add(f"A country’s share of the world’s population in {y}","People & society","country",{b22.NM.get(a,a):v for a,v in zip(g['Country Name'],g.Value)},str(y),"World Bank; top 15.",b22.WB,total=w,deck="World")
e=b22.e
for y in range(1985,2026):
    if y in (1990,2000,2010,2015,2020): continue
    g=e[(e.country=='United Kingdom')&(e.year==y)]
    if len(g): B.add(f"An energy source’s share of the UK’s electricity in {y}","UK","energy source",b22.mix(g.iloc[0]),str(y),"Share of electricity generated.",b22.ES,total=100)
ecc=e[e.iso_code.notna()&(e.iso_code.str.len()==3)]
for fuel in ['oil','gas','coal']:
    for y in [2000,2024]:
        g=ecc[ecc.year==y].set_index('country')[fuel+'_production'].dropna().sort_values(); tot=e[(e.country=='World')&(e.year==y)][fuel+'_production'].iloc[0]
        B.add(f"A country’s share of the world’s {fuel} production in {y}" if y==2000 else f"A country’s share of the world’s {fuel} production","Science & nature","country",dict(g.tail(14)),str(y),"Energy terms (TWh); top 14.",b22.ES,total=tot,deck="World")
fc=pd.read_csv(TT+'2020-02-18/food_consumption.csv'); done={q['q'] for q in b22.B.Q}
for c in fc.country.unique():
    nm={'USA':'the US','United Kingdom':'the UK','Netherlands':'the Netherlands','Philippines':'the Philippines','United Arab Emirates':'the UAE','Czech Republic':'Czechia'}.get(c,c)
    q=f"A food’s share of the kilos of staple foods eaten in {nm}"
    if q in done: continue
    if pop[(pop.Year==2018)&(pop['Country Name'].str.contains(c.split()[0]))].Value.max()<4e6: continue
    g=fc[fc.country==c]
    B.add(q,"Food & drink","food",{b22.FN.get(a,a):v for a,v in zip(g.food_category,g.consumption)},"2018","11 staples (meat, fish, eggs, dairy, wheat, rice, soy, nuts), kg per person.",b22.FCS,deck="World")
if __name__=='__main__':
    import collections; print(len(B.Q), collections.Counter(q['cat'] for q in B.Q))
    print(B.commit(ALIAS,'2026-12-data-10'))
