import glob,os,collections
from qlib import Builder
B=Builder('v3_uk_tv_cars_2026')
TOT={}
for f in sorted(glob.glob('barb/*.txt')):
    y=os.path.basename(f)[:4]; it={}
    for l in open(f):
        if '|' in l: n,v=l.strip().rsplit('|',1); it[n]=it.get(n,0)+float(v)
    for n in it: TOT[n]=TOT.get(n,0)+1
    B.add(f"A programme’s share of the viewers of the UK’s ten most-watched TV broadcasts of {y}","UK","TV programme",it,y,"Best single-broadcast audience in millions (repeat episodes of the same show are added together).",[("BARB TV since 1981",f"https://www.barb.co.uk/tv-since-1981/{y}/top10")])
B.add("A programme’s share of all the places in the UK’s yearly top-ten TV broadcasts","UK","TV programme",dict(sorted(TOT.items(),key=lambda x:-x[1])[:15]),"1981–2025","Number of years each show made BARB’s annual top 10; top 15 shown.",[("BARB TV since 1981","https://www.barb.co.uk/tv-since-1981/2025/top10")],total=sum(TOT.values()))
for f in sorted(glob.glob('cars/m*.txt')):
    y=os.path.basename(f)[1:5]; it={}
    for l in open(f):
        if '|' in l: n,v=l.strip().rsplit('|',1); it[n]=float(v)
    B.add(f"A model’s share of the sales of the UK’s ten best-selling new cars in {y}","UK","car model",it,y,"New car registrations, SMMT.",[("Best-selling-cars.com (SMMT data)","https://www.best-selling-cars.com/quick-links-to-car-sales-statistics-for-britain-uk/")])
if __name__=='__main__':
    print(len(B.Q)); print(B.commit({},'2026-12-data-14'))
