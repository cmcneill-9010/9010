import json, hashlib, copy
YG="https://yougov.com/en-gb/articles/"
Q=[
 dict(q="A takeaway’s share of Britons’ votes for their favourite takeaway",cat="Food & drink",pool="takeaway",part=False,asOf="YouGov, February 2021",note="13% said they don’t eat takeaways.",
  src=[("What is Britain's favourite takeaway?, YouGov",YG+"34032-what-britains-favourite-takeaway")],items={"Chinese":25,"Indian":17,"Fish and chips":16,"Pizza":12,"Thai":3,"Kebab":3,"Fried chicken":2,"Burgers":2}),
 dict(q="A colour’s share of all new cars sold in the UK",cat="UK",pool="car colour",part=True,total=2020520,asOf="2025",note="SMMT new car registrations by colour.",
  src=[("Most popular new car colours, carwow (SMMT data)","https://www.carwow.co.uk/news/10129/most-popular-new-car-colours-smmt-data")],items={"Grey":558050,"Black":464369,"Blue":306349,"White":265462,"Silver":127383,"Red":116576,"Green":99793,"Yellow":10725}),
 dict(q="A cocktail’s share of UK Google searches for the ten most-searched cocktails",cat="Food & drink",pool="cocktail",part=True,asOf="c. 2024",note="Average monthly UK Google searches.",
  src=[("The most popular cocktails in the UK, according to Google, Larder","https://lardermag.co.uk/?p=543433")],items={"Margarita":83750,"Pornstar Martini":80600,"Mojito":71290,"Espresso Martini":56690,"Piña Colada":51710,"Old Fashioned":44590,"Cosmopolitan":40410,"Negroni":28260,"Aperol Spritz":27590,"Mulled wine":26510}),
 dict(q="An activity’s share of Britons who use it to exercise",cat="People & society",pool="activity",part=False,asOf="YouGov, 2025",note="People could pick several, so shares add up to more than 100%.",
  src=[("How active are Brits?, YouGov",YG+"53650-how-active-are-brits-a-look-at-the-nations-exercise-habits")],items={"Walking":76,"Gym workouts":20,"Weight training":19,"Running":17,"Yoga or Pilates":14,"Swimming":13,"Cycling":12}),
 dict(q="A meat’s share of Britons’ votes for the ideal Sunday roast",cat="Food & drink",pool="roast",part=False,asOf="YouGov, September 2018",note="",
  src=[("Revealed: Britain's ideal Sunday roast, YouGov",YG+"21456-revealed-britains-ideal-sunday-roast")],items={"Beef":33,"Chicken":27,"Lamb":20,"Vegetarian option":8,"Pork":6}),
 dict(q="A flavour’s share of Britons’ votes for their favourite ice cream",cat="Food & drink",pool="ice cream flavour",part=False,asOf="YouGov, July 2026",note="Among people who eat ice cream; over 80 flavours named.",
  src=[("What is Britain's favourite ice cream flavour?, YouGov",YG+"55287-what-is-britains-favourite-ice-cream-flavour")],items={"Vanilla":18,"Mint choc chip":14,"Chocolate":13,"Strawberry":6,"Salted caramel":5,"Rum and raisin":5,"Pistachio":4,"Coffee":3,"Raspberry ripple":3}),
 dict(q="A meat’s share of what Britons actually eat as their Christmas dinner centrepiece",cat="Food & drink",pool="meat",part=False,asOf="YouGov, December 2020",note="",
  src=[("What do Britons have for their Christmas dinner?, YouGov",YG+"33465-what-do-britons-have-their-christmas-dinner")],items={"Turkey":54,"Chicken":10,"Beef":7,"Lamb":3,"Pork":3,"Goose":2,"Duck":1}),
 dict(q="A Quality Street’s share of Britons who count it among their favourites",cat="Food & drink",pool="Quality Street",part=False,asOf="YouGov, 2017",note="People could name several favourites.",
  src=[("Ranked: the best Christmas chocolates, YouGov",YG+"19814-ranked-best-christmas-chocolates"),("Stylist summary","https://stylist.co.uk/life/recipes/the-best-selection-chocolate-boxes-uk-food-christmas/179331")],
  items={"The Purple One":37,"Green Triangle":27,"Caramel Swirl":26,"Strawberry Delight":22,"Orange Creme":21,"Milk Choc Block":20,"Fudge":19,"Toffee Finger":19,"Honeycomb Crunch":17,"Orange Crunch":17,"Coconut Eclair":13}),
 dict(q="A Cadbury Heroes chocolate’s share of Britons’ votes for their favourite",cat="Food & drink",pool="Heroes chocolate",part=False,asOf="YouGov for Mondelēz, December 2019",note="",
  src=[("British public rank their favourite Cadbury Heroes, Confectionery Production","https://www.confectioneryproduction.com/news/28140/british-public-rank-their-favourite-cadbury-heroes/")],
  items={"Crunchie":13,"Twirl":13,"Caramel":12,"Dairy Milk":11,"Wispa":10,"Fudge":9,"Creme Egg Twisted":8,"Dinky Decker":8,"Eclair":6}),
 dict(q="A Cadbury Roses chocolate’s share of Britons’ votes for their favourite",cat="Food & drink",pool="Roses chocolate",part=False,asOf="YouGov for Mondelēz, December 2019",note="",
  src=[("British public rank their favourite Cadbury Heroes and Roses, Confectionery Production","https://www.confectioneryproduction.com/news/28140/british-public-rank-their-favourite-cadbury-heroes/")],
  items={"Hazel Whirl":14,"Strawberry Dream":12,"Hazel in Caramel":12,"Dairy Milk Chunk":11,"Golden Barrel":7,"Tangy Orange Creme":7,"Country Fudge":6,"Signature Truffle":5,"Caramel Bite":3}),
]
ALIAS={"Fish and chips":["Fish & chips","Chippy","Fish 'n' chips"],"Kebab":["Kebabs","Turkish"],"Fried chicken":["Chicken","KFC"],"Burgers":["Burger"],"Piña Colada":["Pina Colada"],"Pornstar Martini":["Passion fruit martini","Passionfruit martini"],
 "Mint choc chip":["Mint chocolate chip"],"Rum and raisin":["Rum & raisin"],"The Purple One":["Purple One","Purple"],"Green Triangle":["The Green Triangle","Green"],"Vegetarian option":["Vegetarian","Nut roast","Veggie"],"Gym workouts":["Gym"],"Weight training":["Weights","Weightlifting"],"Yoga or Pilates":["Yoga","Pilates"],"Running":["Jogging"],"Grey":["Gray"],"Orange Creme":["Orange Crème"]}
def build(bank):
    open('/home/claude/art3/data/v3_favourites_polls.json','w').write(json.dumps(Q,ensure_ascii=False,indent=1))
    qs=bank['questions']; have={q['q']:q for q in qs}; proto={k:v for k,v in have["A film’s share of Britons’ votes for their favourite Christmas film"].items() if k!='items'}
    for d in Q:
        if d['part']: tot=float(d.get('total') or sum(d['items'].values())); items=[{"n":k,"v":float(v),"p":round(v/tot*100,2)} for k,v in d['items'].items()]
        else: tot=100.0; items=[{"n":k,"v":float(v),"p":float(v)} for k,v in d['items'].items()]
        items.sort(key=lambda x:-x['p'])
        q=copy.deepcopy(proto); q.update({"q":d['q'],"theme":d['q'],"cat":d['cat'],"pool":d['pool'],"structure":"partition" if d['part'] else "poll","unit":"" if d['part'] else "%","total":round(tot,2),"asOf":d['asOf'],
          "method":"poll","conf":"high","note":d['note'],"src":[{"name":n,"url":u} for n,u in d['src']],"id":"d"+hashlib.md5(d['q'].encode()).hexdigest()[:8],"deck":"Object","w":1,"broad":True,"items":items})
        if d['q'] in have: qs[qs.index(have[d['q']])]=q
        else: qs.append(q)
    bank['todo']=[t for t in bank['todo'] if t['q'] not in ("A colour’s share of new cars registered in the UK","A car colour’s share of all new cars sold in the UK")]
    for k,v in ALIAS.items():
        cur=bank['aliases'].get(k,[]); bank['aliases'][k]=cur+[a for a in v if a not in cur]
    bank['version']='2026-12-data-7'
if __name__=='__main__':
    p='/home/claude/art3/bank.json'; b=json.load(open(p)); build(b); json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':')); print('questions',len(b['questions']))
