# Big-club football questions + 2025-26 refresh. Data saved first to v3_football_2026.json, then merged into bank.json.
import json, hashlib, copy
W='https://en.wikipedia.org/wiki/'
D = {
 "italy": {"q":"A club’s share of all Italian league titles","asOf":"1898 to 2025–26","note":"Includes pre-Serie A championships; Juventus’ revoked 2005 title excluded.",
   "src":[("List of Italian football champions (Wikipedia)",W+"Italian_football_champion"),("Inter 21st Scudetto, Lega Serie A","https://en.legaseriea.it/serie-a/news/the-nerazzurri-s-march-towards-their-21st-title")],
   "items":{"Juventus":36,"Inter Milan":21,"AC Milan":19,"Genoa":9,"Torino":7,"Bologna":7,"Pro Vercelli":7,"Napoli":4,"Roma":3,"Fiorentina":2,"Lazio":2,"Casale":1,"Novese":1,"Cagliari":1,"Hellas Verona":1,"Sampdoria":1}},
 "france": {"q":"A club’s share of all French league titles since 1932","asOf":"1932–33 to 2025–26","note":"Professional era; Marseille’s stripped 1993 title excluded.",
   "src":[("List of French football champions (Wikipedia)",W+"List_of_French_football_champions")],
   "items":{"Paris Saint-Germain":14,"Saint-Étienne":10,"Marseille":9,"Monaco":8,"Nantes":8,"Lyon":7,"Bordeaux":6,"Reims":6,"Lille":5,"Nice":4,"Sochaux":2,"Sète":2,"Lens":1,"RC Paris":1,"Strasbourg":1,"Roubaix-Tourcoing":1,"Auxerre":1,"Montpellier":1}},
 "uefacup": {"q":"A club’s share of all UEFA Cup and Europa League wins","asOf":"1972 to 2026","note":"55 finals; Aston Villa won 2026.",
   "src":[("List of UEFA Cup and Europa League finals (Wikipedia)",W+"List_of_UEFA_Cup_and_Europa_League_finals")],
   "items":{"Sevilla":7,"Inter Milan":3,"Tottenham Hotspur":3,"Liverpool":3,"Juventus":3,"Atlético Madrid":3,"Borussia Mönchengladbach":2,"Feyenoord":2,"Eintracht Frankfurt":2,"IFK Göteborg":2,"Real Madrid":2,"Parma":2,"Porto":2,"Chelsea":2,"Manchester United":1,"Anderlecht":1,"Bayer Leverkusen":1,"Ajax":1,"PSV Eindhoven":1,"Ipswich Town":1,"Napoli":1,"Bayern Munich":1,"Schalke 04":1,"Galatasaray":1,"Valencia":1,"CSKA Moscow":1,"Zenit Saint Petersburg":1,"Shakhtar Donetsk":1,"Villarreal":1,"Atalanta":1,"Aston Villa":1}},
 "ballon": {"q":"A club’s share of all men’s Ballon d’Or wins","asOf":"1956 to 2026","note":"Club the winner played for when the award was made; no award in 2020. Harry Kane (Bayern) won 2026.",
   "src":[("Ballon d’Or winners by club, Sports Mole","https://www.sportsmole.co.uk/football/real-madrid/ballon-dor/feature/ballon-dor-winners-by-club_607801.html")],
   "items":{"Real Madrid":12,"Barcelona":12,"Juventus":8,"AC Milan":8,"Bayern Munich":6,"Manchester United":4,"Dynamo Kyiv":2,"Hamburger SV":2,"Inter Milan":2,"Paris Saint-Germain":2,"Ajax":1,"Benfica":1,"Blackpool":1,"Borussia Dortmund":1,"Borussia Mönchengladbach":1,"Dukla Prague":1,"Dynamo Moscow":1,"Ferencváros":1,"Inter Miami":1,"Liverpool":1,"Manchester City":1,"Marseille":1}},
 "money": {"q":"A club’s share of the revenue of the world’s 20 richest football clubs","asOf":"2024–25 season (Deloitte Money League 2026)","unit":"€m","note":"Deloitte Football Money League 2026, revenue in € millions.",
   "src":[("Deloitte Football Money League 2026, via GOAL","https://www.goal.com/en/news/deloitte-football-money-league-2026/bltedf9c4b411ec7212"),("Deloitte press release","https://www.deloitte.com/uk/en/about/press-room/real-madrid-tops-deloitte-football-money-league")],
   "items":{"Real Madrid":1161,"Barcelona":974.8,"Bayern Munich":860.6,"Paris Saint-Germain":837,"Liverpool":836.1,"Manchester City":829.3,"Arsenal":821.7,"Manchester United":793.1,"Tottenham Hotspur":672.6,"Chelsea":584.1,"Inter Milan":537.5,"Borussia Dortmund":531.3,"Atlético Madrid":454.5,"Aston Villa":450.2,"AC Milan":410.4,"Juventus":401.7,"Newcastle United":398.4,"VfB Stuttgart":296.3,"Benfica":283.4,"West Ham United":276}},
 "copa": {"q":"A club’s share of all Copa del Rey wins","asOf":"1903 to 2026","note":"Wikipedia results-by-team table; 124 recognised wins. Real Sociedad won 2026.",
   "src":[("List of Copa del Rey finals (Wikipedia)",W+"List_of_Copa_del_Rey_finals")],
   "items":{"Barcelona":32,"Athletic Bilbao":24,"Real Madrid":20,"Atlético Madrid":10,"Valencia":8,"Real Zaragoza":6,"Sevilla":5,"Espanyol":4,"Real Sociedad":3,"Real Betis":3,"Real Unión":3,"Deportivo La Coruña":2,"Arenas":1,"Mallorca":1,"Club Ciclista de San Sebastián":1,"Racing de Irún":1}},
 "pokal": {"q":"A club’s share of all German Cup (DFB-Pokal) wins","asOf":"1935 to 2026","note":"Includes the 1935–43 Tschammerpokal. Bayern won 2026.",
   "src":[("List of DFB-Pokal finals (Wikipedia)",W+"List_of_DFB-Pokal_finals"),("DFB: all winners","https://www.dfb.de/maenner/wettbewerbe/dfb-pokal/statistik/bisherige-sieger")],
   "items":{"Bayern Munich":21,"Werder Bremen":6,"Schalke 04":5,"Borussia Dortmund":5,"Eintracht Frankfurt":5,"1. FC Köln":4,"VfB Stuttgart":4,"1. FC Nürnberg":4,"Hamburger SV":3,"Borussia Mönchengladbach":3,"1. FC Kaiserslautern":2,"Fortuna Düsseldorf":2,"Bayer Leverkusen":2,"Karlsruher SC":2,"RB Leipzig":2,"Dresdner SC":2,"1860 Munich":2,"Rot-Weiss Essen":1,"VfL Wolfsburg":1,"Schwarz-Weiß Essen":1,"Hannover 96":1,"VfB Leipzig":1,"Kickers Offenbach":1,"Bayer Uerdingen":1,"First Vienna":1,"Rapid Wien":1}},
 "clfinals": {"q":"A club’s share of all European Cup and Champions League final appearances","asOf":"1956 to 2026","note":"71 finals, so 142 places.",
   "src":[("List of European Cup and UEFA Champions League finals (Wikipedia)",W+"List_of_European_Cup_and_UEFA_Champions_League_finals")],
   "items":{"Real Madrid":18,"AC Milan":11,"Bayern Munich":11,"Liverpool":10,"Juventus":9,"Barcelona":8,"Inter Milan":7,"Benfica":7,"Ajax":6,"Manchester United":5,"Chelsea":3,"Paris Saint-Germain":3,"Borussia Dortmund":3,"Atlético Madrid":3,"Nottingham Forest":2,"Porto":2,"Celtic":2,"Hamburger SV":2,"Steaua București":2,"Marseille":2,"Manchester City":2,"Reims":2,"Valencia":2,"Arsenal":2,"Feyenoord":1,"Aston Villa":1,"PSV Eindhoven":1,"Red Star Belgrade":1,"Fiorentina":1,"Eintracht Frankfurt":1,"Partizan":1,"Panathinaikos":1,"Leeds United":1,"Saint-Étienne":1,"Borussia Mönchengladbach":1,"Club Brugge":1,"Malmö FF":1,"Roma":1,"Sampdoria":1,"Bayer Leverkusen":1,"Monaco":1,"Tottenham Hotspur":1}},
}
# 2025-26 refresh of existing questions: {question: (changes, asOf, src_extra)}
UPD = {
 "A club’s share of all European Cup and Champions League wins": ({"Bayern Munich":6,"Paris Saint-Germain":2},"1956 to 2026"),
 "A club’s share of all FA Cup wins": ({"Chelsea":8,"Manchester City":8},"1872 to 2026"),
 "A club’s share of all Premier League titles": ({"Arsenal":4},"1992–93 to 2025–26"),
 "A club’s share of all English top-flight league titles": ({"Arsenal":14},"1888–89 to 2025–26"),
 "A club’s share of all La Liga titles": ({"Barcelona":29},"1929 to 2025–26"),
 "A club’s share of all Bundesliga titles": ({"Bayern Munich":34},"1963–64 to 2025–26"),
 "A club’s share of all Scottish top-flight league titles": ({"Celtic":56},"1890–91 to 2025–26"),
}

D.update({
 "pl2526": {"q":"A club’s share of all the points won in the 2025–26 Premier League","asOf":"2025–26 final table","note":"Arsenal champions on 85.",
   "src":[("Premier League 2025-26 table, Sports Mole","https://www.sportsmole.co.uk/football/Premier-League/2025-26/table.html")],
   "items":{"Arsenal":85,"Manchester City":78,"Manchester United":71,"Aston Villa":65,"Liverpool":60,"Bournemouth":57,"Sunderland":54,"Brighton & Hove Albion":53,"Brentford":53,"Chelsea":52,"Fulham":52,"Newcastle United":49,"Everton":49,"Leeds United":47,"Crystal Palace":45,"Nottingham Forest":44,"Tottenham Hotspur":41,"West Ham United":39,"Burnley":22,"Wolverhampton Wanderers":20}},
 "scup": {"q":"A club’s share of all Scottish Cup wins","asOf":"1874 to 2026","note":"Celtic beat Dunfermline in the 2026 final for their 43rd.",
   "src":[("Scottish Cup by club (Wikipedia)","https://www.wikiwand.com/simple/articles/Scottish_Cup"),("Celtic win 43rd Scottish Cup, RTÉ","https://www.rte.ie/sport/soccer/2026/0523/1574877-celtic-clinch-double-glory-with-scottish-cup-win/")],
   "items":{"Celtic":43,"Rangers":34,"Queen's Park":10,"Aberdeen":8,"Heart of Midlothian":8,"Hibernian":3,"Kilmarnock":3,"Vale of Leven":3,"St Mirren":3,"Clyde":3,"Dundee United":2,"Motherwell":2,"Third Lanark":2,"Falkirk":2,"Dunfermline Athletic":2,"Renton":2,"St Johnstone":2,"Dumbarton":1,"Dundee":1,"Airdrieonians":1,"East Fife":1,"Greenock Morton":1,"Partick Thistle":1,"Inverness Caledonian Thistle":1,"St Bernard's":1}},
 "slc": {"q":"A club’s share of all Scottish League Cup wins","asOf":"1947 to December 2026","note":"Rangers won the December 2026 final.",
   "src":[("List of Scottish League Cup finals (Wikipedia)","https://en.wikipedia.org/wiki/List_of_Scottish_League_Cup_finals")],
   "items":{"Rangers":29,"Celtic":22,"Aberdeen":6,"Heart of Midlothian":4,"Hibernian":3,"Dundee":3,"East Fife":3,"Dundee United":2,"St Mirren":2,"Kilmarnock":1,"Motherwell":1,"Partick Thistle":1,"St Johnstone":1,"Raith Rovers":1,"Livingston":1,"Ross County":1}},
 "efl": {"q":"A club’s share of all League Cup wins","asOf":"1961 to 2026","note":"Manchester City beat Arsenal in 2026.",
   "src":[("List of EFL Cup finals (Wikipedia)","https://en.wikipedia.org/wiki/List_of_EFL_Cup_finals")],
   "items":{"Liverpool":10,"Manchester City":9,"Manchester United":6,"Chelsea":5,"Aston Villa":5,"Tottenham Hotspur":4,"Nottingham Forest":4,"Leicester City":3,"Arsenal":2,"Norwich City":2,"Birmingham City":2,"Wolverhampton Wanderers":2,"West Bromwich Albion":1,"Middlesbrough":1,"Newcastle United":1,"Queens Park Rangers":1,"Leeds United":1,"Stoke City":1,"Luton Town":1,"Sheffield Wednesday":1,"Swindon Town":1,"Oxford United":1,"Blackburn Rovers":1,"Swansea City":1}},
 "forbes": {"q":"A club’s share of the combined value of the world’s 30 most valuable football clubs","asOf":"Forbes, May 2026","unit":"$bn","note":"Forbes 2026 valuations in US$ billions.",
   "src":[("The world’s most valuable soccer teams 2026, Forbes","https://www.forbes.com.au/news/sport/ranking-worlds-most-valuable-soccer-teams-2026/")],
   "items":{"Real Madrid":9.5,"Barcelona":7.5,"Manchester United":7.2,"Liverpool":6.2,"Paris Saint-Germain":5.8,"Bayern Munich":5.7,"Manchester City":5.5,"Arsenal":5.4,"Chelsea":4.2,"Tottenham Hotspur":3.0,"Atlético Madrid":2.95,"Juventus":2.4,"Borussia Dortmund":2.2,"AC Milan":1.85,"Inter Milan":1.8,"Aston Villa":1.4,"Inter Miami":1.35,"LAFC":1.32,"Newcastle United":1.25,"LA Galaxy":1.08,"New York City FC":1.02,"Atlanta United":1.0,"Benfica":0.96,"Roma":0.94,"Everton":0.93,"Fulham":0.92,"Brighton & Hove Albion":0.91,"VfB Stuttgart":0.88,"Seattle Sounders":0.86,"Austin FC":0.855}},
})
ALIAS_EXTRA={"Heart of Midlothian":["Hearts"],"Brighton & Hove Albion":["Brighton"],"Wolverhampton Wanderers":["Wolves"],"Queens Park Rangers":["QPR"],"Inverness Caledonian Thistle":["Inverness","Caley Thistle"],"Dunfermline Athletic":["Dunfermline"],"Nottingham Forest":["Forest"],"Sheffield Wednesday":["Wednesday"],"LAFC":["Los Angeles FC"]}
BROAD = list(UPD) + [D[k]["q"] for k in D]
ALIAS = {"Juventus":["Juve"],"Inter Milan":["Inter","Internazionale"],"AC Milan":["Milan"],"Paris Saint-Germain":["PSG","Paris"],"Atlético Madrid":["Atletico","Atleti","Atletico Madrid"],
 "Borussia Dortmund":["Dortmund","BVB"],"Borussia Mönchengladbach":["Gladbach","Monchengladbach","Mönchengladbach"],"Saint-Étienne":["Saint-Etienne","St Etienne"],"Marseille":["OM","Olympique Marseille","Olympique de Marseille"],
 "Lyon":["Olympique Lyonnais","OL"],"Athletic Bilbao":["Athletic Club","Bilbao"],"Real Zaragoza":["Zaragoza"],"Hamburger SV":["Hamburg","HSV"],"1. FC Köln":["Koln","Köln","Cologne","FC Koln"],
 "1. FC Nürnberg":["Nurnberg","Nürnberg","Nuremberg"],"1. FC Kaiserslautern":["Kaiserslautern"],"VfB Stuttgart":["Stuttgart"],"Eintracht Frankfurt":["Frankfurt"],"Schalke 04":["Schalke"],
 "Werder Bremen":["Bremen","Werder"],"Steaua București":["Steaua Bucharest","FCSB","Steaua"],"PSV Eindhoven":["PSV"],"Red Star Belgrade":["Crvena Zvezda","Red Star"],"Ferencváros":["Ferencvaros"],
 "Zenit Saint Petersburg":["Zenit"],"Shakhtar Donetsk":["Shakhtar"],"Dynamo Kyiv":["Dynamo Kiev"],"Newcastle United":["Newcastle"],"West Ham United":["West Ham"],"Aston Villa":["Villa"],"Napoli":["SSC Napoli"],"Hellas Verona":["Verona"]}

def build(bank):
    out=json.dumps({"data":D,"updates":{k:[v[0],v[1]] for k,v in UPD.items()}},ensure_ascii=False,indent=1)
    open('/home/claude/art3/data/v3_football_2026.json','w').write(out)
    qs=bank['questions']; have={q['q']:q for q in qs}
    # refresh existing
    for name,(chg,asof) in UPD.items():
        q=have[name]; items={i['n']:i['v'] for i in q['items']}
        for k,v in chg.items(): items[k]=float(v)
        tot=sum(items.values()); q['items']=[{"n":n,"v":v,"p":round(v/tot*100,2)} for n,v in sorted(items.items(),key=lambda x:-x[1])]
        q['total']=tot; q['asOf']=asof; q['note']=(q.get('note','').split(' Updated')[0]+f" Updated Dec 2026 for 2025–26 results; total {int(tot)}.").strip()
    # add new
    proto={k:v for k,v in have["A club’s share of all La Liga titles"].items() if k not in('items',)}
    added=0
    for k,d in D.items():
        tot=sum(d['items'].values())
        q=copy.deepcopy(proto); q.update({"q":d['q'],"theme":d['q'],"total":round(tot,1),"unit":d.get('unit',""),"asOf":d['asOf'],"method":"compiled","conf":"high",
          "note":d['note'],"src":[{"name":n,"url":u} for n,u in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"deck":"Action","w":2,
          "items":[{"n":n,"v":float(v),"p":round(v/tot*100,2)} for n,v in sorted(d['items'].items(),key=lambda x:-x[1])]})
        if d['q'] in have: qs[qs.index(have[d['q']])]=q
        else: qs.append(q); added+=1
    for q in qs:
        if q['q'] in BROAD: q['broad']=True
    bank['todo']=[t for t in bank['todo'] if t['q'] not in("A club’s share of all Serie A titles","A club’s share of all Ligue 1 titles")]
    for k,v in ALIAS.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    for k,v in ALIAS_EXTRA.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    bank['version']='2026-12-data-3'
    return added
if __name__=='__main__':
    import sys
    p='/home/claude/art3/bank.json'; b=json.load(open(p)); n=build(b)
    json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
    print('added',n,'questions now',len(b['questions']),'todo',len(b['todo']))
    for q in b['questions']:
        if q['q'] in BROAD: print(f"{len(q['items']):>3} items  total {q['total']:<7} {q['q']}  | top: {q['items'][0]['n']} {q['items'][0]['p']}%  near10: {[i['n'] for i in q['items'] if abs(i['p']-10)<=3][:3]}")
