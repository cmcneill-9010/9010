import json, hashlib, copy
YG="https://yougov.com/en-gb/articles/"
D={
 "sitcom":{"q":"A sitcom’s share of Britons’ votes for their favourite sitcom","asOf":"YouGov, September 2025","note":"Share of Britons who named a favourite; votes spread across 137 sitcoms.","pool":"sitcom",
   "src":[("What is Britain's favourite sitcom?, YouGov",YG+"53009-what-is-britains-favourite-sitcom")],
   "items":{"Friends":14,"Only Fools and Horses":12,"The Big Bang Theory":6,"Fawlty Towers":3,"Gavin & Stacey":3,"The Office (UK)":3,"Modern Family":3,"Not Going Out":3,"Dad's Army":2,"Friday Night Dinner":2,"Brooklyn Nine-Nine":2,"It's Always Sunny in Philadelphia":2,"Frasier":2,"The Office (US)":2}},
 "usfilm":{"q":"A film’s share of Americans who call it their all-time favourite","asOf":"Talker Research, February 2025","note":"2,000 US adults; people could name more than one, so shares add to more than 100%.","pool":"film","multi":True,
   "src":[("America's all-time favorite movie, Talker Research","https://talkerresearch.com/survey-says-this-is-americas-all-time-favorite-movie/")],
   "items":{"Forrest Gump":17,"The Wizard of Oz":15,"Titanic":15,"The Lion King":15,"Dirty Dancing":14,"John Wick":13,"Home Alone":13,"Fast & Furious":13,"Star Wars":12,"The Godfather":12,"Back to the Future":12,"Die Hard":12,"Jurassic Park":12,"Indiana Jones":11,"Rocky":11,"Toy Story":11,"Ghostbusters":10,"Rush Hour":10,"Top Gun":10,"Harry Potter":10}},
 "ukfilm":{"q":"A film’s share of the vote for Britain’s favourite film","asOf":"YouGov, 2015","note":"YouGov's favourite-film scores for the 15 shortlisted films, as a share of their combined score.","pool":"film",
   "src":[("The nation's favourite movies, YouGov","https://yougov.co.uk/news/2015/05/30/movies")],
   "items":{"The Shawshank Redemption":10.8,"Star Wars":9.9,"Dirty Dancing":8.1,"Forrest Gump":7.9,"The Green Mile":7.7,"The Sound of Music":6.7,"Pretty Woman":6.6,"The Great Escape":6.5,"Pulp Fiction":6.0,"The Godfather":5.3,"It's a Wonderful Life":5.2,"The Blues Brothers":5.2,"Blade Runner":3.7,"Gone with the Wind":3.6,"Some Like It Hot":2.9},"partition":True},
 "horror":{"q":"A film’s share of Britons who name it their favourite horror film","asOf":"YouGov, October 2012","note":"42% said they don't like horror films at all.","pool":"horror film",
   "src":[("Britons do not like horror films, YouGov",YG+"4668-brits-dont-horror-films")],
   "items":{"The Silence of the Lambs":13,"Saw":5,"Psycho":4,"28 Days Later":4,"The Exorcist":3}},
 "neverseen":{"q":"A film’s share of Britons who say it’s the most famous film they’ve never seen","asOf":"YouGov, February 2017","note":"Open question to more than 7,000 Britons.","pool":"film",
   "src":[("Star Wars is the most famous film Brits have never seen, YouGov",YG+"17663-star-wars-most-famous-film-brits-have-never-seen")],
   "items":{"Star Wars":9,"Titanic":8,"Gone with the Wind":7,"The Godfather":5,"La La Land":2,"Frozen":1,"Fifty Shades of Grey":1}},
}
ALIAS={"Only Fools and Horses":["Only Fools","OFAH"],"The Big Bang Theory":["Big Bang Theory","Big Bang"],"Gavin & Stacey":["Gavin and Stacey"],"The Office (UK)":["The Office","Office UK"],"The Office (US)":["Office US","US Office"],
 "Brooklyn Nine-Nine":["Brooklyn 99","B99"],"It's Always Sunny in Philadelphia":["Always Sunny","It's Always Sunny"],"The Shawshank Redemption":["Shawshank"],"The Silence of the Lambs":["Silence of the Lambs"],
 "Fifty Shades of Grey":["50 Shades of Grey","Fifty Shades"],"The Wizard of Oz":["Wizard of Oz"],"Fast & Furious":["Fast and Furious"],"Back to the Future":["BTTF"]}
def build(bank):
    open('/home/claude/art3/data/v3_media_polls.json','w').write(json.dumps(D,ensure_ascii=False,indent=1))
    qs=bank['questions']; have={q['q']:q for q in qs}
    proto={k:v for k,v in have["A film’s share of Britons’ votes for their favourite Christmas film"].items() if k!='items'}
    for k,d in D.items():
        q=copy.deepcopy(proto)
        if d.get('partition'):
            tot=sum(d['items'].values()); items=[{"n":n,"v":v,"p":round(v/tot*100,2)} for n,v in d['items'].items()]
        else:
            tot=100.0; items=[{"n":n,"v":float(v),"p":float(v)} for n,v in d['items'].items()]
        items.sort(key=lambda x:-x['p'])
        q.update({"q":d['q'],"theme":d['q'],"pool":d['pool'],"total":round(tot,1),"unit":"%" if not d.get('partition') else "","asOf":d['asOf'],"method":"poll","conf":"high","note":d['note'],
          "structure":"partition" if d.get('partition') else "poll","src":[{"name":n,"url":u} for n,u in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"broad":True,"items":items})
        if d['q'] in have: qs[qs.index(have[d['q']])]=q
        else: qs.append(q)
    for k,v in ALIAS.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    bank['version']='2026-12-data-5'
if __name__=='__main__':
    p='/home/claude/art3/bank.json'; b=json.load(open(p)); build(b); json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
    print(len(b['questions']))
    for q in b['questions']:
        if q['q'] in [d['q'] for d in D.values()]: print(q['structure'],len(q['items']),q['q'],[(i['n'],i['p']) for i in q['items'][:4]])
