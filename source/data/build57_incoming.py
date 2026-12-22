import json,sys
sys.path.insert(0,'/home/claude/data')
from qlib import Builder
from fixnew import fix
D={q['id']:q for q in json.load(open('/home/claude/incoming/batch.json'))['questions']}
B=Builder('build57_incoming')
def items(k,ren=None):
    out={}
    for a in D[k]['answers']:
        n=(ren or {}).get(a['answer'],a['answer'])
        if a['pct'] and a['pct']>0: out[n]=out.get(n,0)+a['pct']
    return out
def src(k): q=D[k]; return [(q['source'],q['source_link'])]
def note(k,extra=''):
    q=D[k]; t=q.get('context') or ''
    return (extra+' '+t).strip()
P={}
P['EN14']=("Low-carbon power’s share of a country’s electricity","Science & nature","country","poll","2024","Renewables plus nuclear, as a share of all electricity generated.")
P['EN17']=("A country’s share of the EU’s electricity","Science & nature","country","partition","2024","Share of all electricity generated in the 27 EU countries.")
P['CO03']=("A decade’s share of all the CO₂ ever emitted","Science & nature","decade","partition","1750–2025","Fossil and industry CO₂ since 1750. Everything before 1900 is grouped as one answer; the 2020s count so far.")
P['CO07']=("Coal’s share of a country’s CO₂ emissions","Science & nature","country","poll","2024","Share of each country’s fossil CO₂ that comes from burning coal.")
P['PO01']=("A continent’s share of the world’s people","Places & flags","continent","partition","2023","North America includes Central America and the Caribbean.")
P['PO07']=("A continent’s share of the world’s people in 1950","Places & flags","continent","partition","1950","North America includes Central America and the Caribbean. Europe held 22% then; Africa has since doubled its share.")
P['AR02']=("A country’s share of the EU’s land","Places & flags","country","partition","current","Share of the 27 EU countries’ total area.")
P['AR06']=("A continent’s share of the world’s countries","Places & flags","continent","partition","current","The 193 UN member states, by UN region. North America includes Central America and the Caribbean.")
P['AR07']=("A country’s share of Europe’s land, not counting Russia","Places & flags","country","partition","current","Europe’s total area with Russia left out.")
P['GD01']=("A country’s share of the EU economy","Money & work","country","partition","2025","Share of the 27 EU countries’ combined GDP.")
P['RN03']=("An hour’s share of UFO sightings","Science & nature","hour","partition","1910–2014","Reports to the US National UFO Reporting Center, by the hour the sighting started.")
P['NA04']=("A continent’s share of the world’s extinct plants","Science & nature","continent","partition","2020","Plant species the IUCN lists as extinct. Madagascar pushes Africa to the top.")
P['TN04']=("A country’s share of women’s Grand Slam titles since 2000","Sport","country","partition","2000–2026","Singles titles at the four majors from 2000, by the champion’s country. Wimbledon 2020 was cancelled.")
REN={'North & Central America, Caribbean':'North America','2020s (so far)':'2020s'}
def hr(s):
    h=int(s[:2]); return 'Midnight' if h==0 else ('Noon' if h==12 else (f'{h}am' if h<12 else f'{h-12}pm'))
AL={'North America':['Central America','the Caribbean','N America'],'2020s':['the 2020s','twenty twenties'],'Midnight':['12am','12 am','00:00','midnight hour'],'Noon':['12pm','12 pm','midday']}
for k,(q,cat,pool,st,asof,nt) in P.items():
    ren=dict(REN)
    if k=='RN03':
        for a in D[k]['answers']: ren[a['answer']]=hr(a['answer'])
        for h in range(1,24):
            if h==12: continue
            n=f'{h}am' if h<12 else f'{h-12}pm'; AL[n]=[f"{h if h<=12 else h-12} {'am' if h<12 else 'pm'}",f"{h:02d}:00",f"{h}:00"]
    if k=='CO03':
        for a in D[k]['answers']:
            if a['answer'].endswith('s') and a['answer'][:4].isdigit(): AL.setdefault(a['answer'],[]).append('the '+a['answer'])
    it=items(k,ren)
    ok=B.add(q,cat,pool,it,asof,note(k,nt),src(k),total=100 if st=='poll' else None,deck='World',structure=st,minn=6)
    print(k,ok,len(it))
n=B.commit(AL,version='2026-12-22e');print(n)
print(fix([v[0] for v in P.values()]))
