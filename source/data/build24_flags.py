import numpy as np, json, glob, os
from PIL import Image
from qlib import Builder
def fam(rgb):
    r,g,b=[x/255 for x in rgb]; mx=max(r,g,b); mn=min(r,g,b); v=mx; s=0 if mx==0 else (mx-mn)/mx
    if v<0.2: return 'Black'
    if s<0.18: return 'White' if v>0.75 else ('Black' if v<0.35 else 'Other')
    d=mx-mn; h=(((g-b)/d)%6 if mx==r else (b-r)/d+2 if mx==g else (r-g)/d+4)*60
    if h<15 or h>=340: return 'Red' if v>0.3 else 'Black'
    if h<40: return 'Orange'
    if h<70: return 'Yellow'
    if h<170: return 'Green'
    if h<260: return 'Blue'
    if h<300: return 'Purple'
    return 'Red'
F={}
for f in glob.glob('/tmp/flags2/png/*.png'):
    a=np.array(Image.open(f).convert('RGBA')).reshape(-1,4); a=a[a[:,3]>128][:,:3]
    q=(a//8).astype(np.int32); keys,cnt=np.unique(q[:,0]*1024+q[:,1]*32+q[:,2],return_counts=True); res={}
    for k,c in zip(keys,cnt):
        fm=fam(((k//1024)*8+4,((k//32)%32)*8+4,(k%32)*8+4)); res[fm]=res.get(fm,0)+int(c)
    t=sum(res.values()); F[os.path.basename(f)[:2].upper()]={k:v/t*100 for k,v in res.items()}
json.dump(F,open('/home/claude/art3/data/v3_flag_colours.json','w'),indent=0)
cm=json.load(open('/tmp/d2/countries.json')); NAME={x['cca2']:x['name']['common'] for x in cm}; C3={x['cca3']:x['cca2'] for x in cm}
REG={}
for x in cm:
    if x['cca2'] not in F: continue
    REG.setdefault(x.get('region'),[]).append(x['cca2'])
    if x.get('subregion'): REG.setdefault(x['subregion'],[]).append(x['cca2'])
import build22_bulk as b22
for gname,codes in b22.G.items():
    REG[gname]=[C3[c] for c in codes.split() if c in C3 and C3[c] in F]
REG['the Commonwealth']=[c for c in 'AG AU BS BD BB BZ BW BN CM CA CY DM SZ FJ GA GM GH GD GY IN JM KE KI LS MW MY MV MT MU MZ NA NR NZ NG PK PG RW KN LC VC WS SC SL SG SB ZA LK TZ TO TT TV UG GB VU ZM TG'.split() if c in F]
REG['the whole world']=list(F)
def lang(code): return [x['cca2'] for x in cm if x['cca2'] in F and code in (x.get('languages') or {})]
REG['landlocked countries']=[x['cca2'] for x in cm if x['cca2'] in F and x.get('landlocked')]
REG['countries that drive on the left']=[x['cca2'] for x in cm if x['cca2'] in F and (x.get('car') or {}).get('side')=='left']
REG['English-speaking countries']=lang('eng'); REG['French-speaking countries']=lang('fra'); REG['Spanish-speaking countries']=lang('spa'); REG['Portuguese-speaking countries']=lang('por'); REG['Arabic-speaking countries']=lang('ara')
REG['island nations']=[x['cca2'] for x in cm if x['cca2'] in F and not x.get('landlocked') and not x.get('borders')]
REG['the 20 most populous countries']='IN CN US ID PK NG BR BD RU ET MX JP EG PH CD VN IR TR DE TH'.split()
REG['World Cup-winning countries']='BR DE IT AR FR UY ES GB'.split()
REG['the world’s most-visited countries']='FR ES US IT TR MX GB DE GR AT TH JP CN SA AE MY PT NL'.split()
COL2=['Red','White','Blue','Green','Yellow','Black']
B=Builder('v3_flags_2026'); SRC=[("Flag artwork: hampusborgos/country-flags (public domain), colours measured pixel by pixel","https://github.com/hampusborgos/country-flags")]
COL=['Red','White','Blue','Green','Yellow','Black']
def nm(r): return {'Americas':'the Americas','Caribbean':'the Caribbean'}.get(r,r)
def pos(r): return nm(r)+('’' if nm(r).endswith('s') else '’s')
for r,codes in REG.items():
    if not r or len(codes)<7: continue
    for c in COL:
        it={NAME[k]:F[k].get(c,0) for k in codes if F[k].get(c,0)>=1}
        q=f"A country’s share of all the {c.lower()} on {pos(r)} flags" if r!='the whole world' else f"A country’s share of all the {c.lower()} on the world’s flags"
        if r=='the whole world': it=dict(sorted(it.items(),key=lambda x:-x[1])[:16]); tot=sum(F[k].get(c,0) for k in codes)
        else: tot=None
        B.add(q,"Flags","country",it,"2026","Each flag counted at the same size; a country’s slice is how much of its flag is that colour.",SRC,total=tot,deck="World")
    if r=='the whole world':
        for c in ['Orange']:
            it={NAME[k]:F[k].get(c,0) for k in codes if F[k].get(c,0)>=1}
            B.add("A country’s share of all the orange on the world’s flags","Flags","country",it,"2026","Each flag counted at the same size.",SRC,deck="World")
    agg={}
    for k in codes:
        for c,v in F[k].items(): agg[c]=agg.get(c,0)+v
    agg={k:v for k,v in agg.items() if v/len(codes)>=0.2}
    B.add(f"A colour’s share of all {pos(r)} flags put together" if r!='the whole world' else "A colour’s share of all the world’s flags put together","Flags","colour",agg,"2026","Every flag counted at the same size.",SRC,deck="World",minn=7)
if __name__=='__main__':
    import collections; print(len(B.Q))
    import json as J; b=J.load(open('/home/claude/art3/bank.json'))
    old=[q for q in b['questions'] if q['cat']=='Flags']; print('old flags',[q['q'] for q in old])
    b['questions']=[q for q in b['questions'] if q['cat']!='Flags']; J.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
    print(B.commit({},None))
    for q in B.Q[:3]+[x for x in B.Q if 'Europe’s flags' in x['q']][:2]: print(q['q'],sorted(q['items'].items(),key=lambda x:-x[1])[:5],len(q['items']))
