import json
from qlib import Builder
W="""Alabama: 3.4%, Alaska: 14.2%, Arizona: 0.3%, Arkansas: 2.1%, California: 4.8%, Colorado: 0.4%, Connecticut: 12.6%, Delaware: 21.7%, Florida: 18.5%, Georgia: 3.2%, Hawaii: 41.2%, Idaho: 1.1%, Illinois: 4.1%, Indiana: 1.6%, Iowa: 0.7%, Kansas: 0.6%, Kentucky: 2.3%, Louisiana: 17.5%, Maine: 12.8%, Maryland: 21.8%, Massachusetts: 26.1%, Michigan: 41.5%, Minnesota: 8.4%, Mississippi: 3.1%, Missouri: 1.4%, Montana: 1.0%, Nebraska: 0.7%, Nevada: 0.7%, New Hampshire: 4.2%, New Jersey: 15.7%, New Mexico: 0.2%, New York: 13.6%, North Carolina: 9.7%, North Dakota: 2.4%, Ohio: 8.8%, Oklahoma: 1.9%, Oregon: 2.4%, Pennsylvania: 2.8%, Rhode Island: 33.1%, South Carolina: 6.1%, South Dakota: 1.7%, Tennessee: 2.2%, Texas: 2.7%, Utah: 3.2%, Vermont: 4.2%, Virginia: 7.7%, Washington: 6.8%, West Virginia: 0.8%, Wisconsin: 17.3%, Wyoming: 0.7%"""
st={a.split(':')[0].strip():float(a.split(':')[1].strip(' %')) for a in W.split(',')}
assert len(st)==50
SE="""Philippine Sea: 5695000; Coral Sea: 4791000; Arabian Sea: 3862000; South China Sea: 3500000; Weddell Sea: 2800000; Caribbean Sea: 2754000; Mediterranean Sea: 2510000; Tasman Sea: 2300000; Bay of Bengal: 2172000; Bering Sea: 2000000; Sea of Okhotsk: 1583000; Gulf of Mexico: 1550000; Barents Sea: 1400000; Norwegian Sea: 1383000; East China Sea: 1249000; Hudson Bay: 1230000; Greenland Sea: 1205000; Sea of Japan: 1050000; East Siberian Sea: 987000; Kara Sea: 926000; Scotia Sea: 900000; Labrador Sea: 841000; Andaman Sea: 797700; Laptev Sea: 662000; Arafura Sea: 650000; Ross Sea: 637000; Chukchi Sea: 620000; Timor Sea: 610000; North Sea: 575000; Beaufort Sea: 476000; Red Sea: 438000; Black Sea: 436000; Yellow Sea: 380000; Baltic Sea: 377000; Java Sea: 320000; Celtic Sea: 300000; Persian Gulf: 251000"""
sea={a.split(':')[0].strip():float(a.split(':')[1]) for a in SE.split(';')}
SSRC=[("List of seas on Earth (Wikipedia, via HandWiki), areas in km²","https://handwiki.org/wiki/Earth:List_of_seas_on_Earth")]
B=Builder('v4_seas_states_2026-12-21')
B.add("A sea’s share of all major seas","Places & flags","sea",sea,"2026","The world’s 37 biggest named seas, by surface area. Sub-seas like the Adriatic are counted within their parent sea.",SSRC,deck="World",minn=6)
eu=['Mediterranean Sea','Barents Sea','Norwegian Sea','North Sea','Black Sea','Baltic Sea','Celtic Sea','Greenland Sea']
B.add("A sea’s share of Europe’s seas","Places & flags","sea",{k:sea[k] for k in eu},"2026","Europe’s biggest seas by surface area. Sub-seas like the Adriatic count within the Mediterranean.",SSRC,deck="World",minn=6)
ar=['Barents Sea','Kara Sea','Laptev Sea','East Siberian Sea','Chukchi Sea','Beaufort Sea','Greenland Sea','Norwegian Sea']
B.add("A sea’s share of the Arctic’s seas","Places & flags","sea",{k:sea[k] for k in ar},"2026","Seas around the Arctic Ocean, by surface area.",SSRC,deck="World",minn=6)
ap=['Philippine Sea','Coral Sea','South China Sea','Tasman Sea','Sea of Okhotsk','East China Sea','Sea of Japan','Arafura Sea','Timor Sea','Yellow Sea','Java Sea','Bering Sea']
B.add("A sea’s share of the western Pacific’s seas","Places & flags","sea",{k:sea[k] for k in ap},"2026","The big seas of the western Pacific, from the Bering Sea down to the Tasman, by surface area.",SSRC,deck="World",minn=6)
USRC=[("USGS Water Science School, from US Census Bureau State Area Measurements 2010","https://www.usgs.gov/water-science-school/science/how-wet-your-state-water-area-each-state")]
B.add("Water’s share of a US state’s area","Places & flags","US state",st,"2010","Share of total area that’s lakes, rivers, coastal water and the Great Lakes.",USRC,total=100,deck="World",structure="poll",minn=6)
print(B.commit({},'2026-12-21n'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in [d['q'] for d in B.Q]:
        q.update(sub='Geography',diff='easy' if 'US state' not in q['q'] else 'medium',style='A',sample='n/a (records or official statistics)',broad=True);q.pop('q_orig',None)
        if q['structure']=='poll':
            for i in q['items']:i['p']=round(i['v'],1)
        print(q['q'],len(q['items']),[(i['n'],round(i['p'],1)) for i in q['items'][:5]])
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
