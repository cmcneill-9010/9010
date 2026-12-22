import json,re,collections,pandas as pd
from qlib import Builder
T='/tmp/tt/';B=Builder('v4_uk_batch_2026-12-21');meta={}
def add(q,cat,pool,items,asOf,note,src,diff='medium',minn=6):
    if B.add(q,cat,pool,items,asOf,note,src,deck='UK',minn=minn):meta[q]=diff
E=pd.read_csv(T+'2024-01-23_english_education.csv');ES=[("ONS: educational attainment of young people in English towns, via TidyTuesday (2024-01-23)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-01-23")]
E=E[E.rgn11nm.notna()]
add("A region’s share of England’s towns","Places & flags","region",E.rgn11nm.value_counts().to_dict(),"2011","Towns in each English region, from the ONS towns list (London’s boroughs are counted as one city, so it barely features).",ES,'medium')
add("A region’s share of England’s seaside towns","Places & flags","region",E[E.coastal=='Coastal'].rgn11nm.value_counts().to_dict(),"2011","Coastal towns in each English region, from the ONS towns list.",ES,'medium')
add("A region’s share of England’s large towns","Places & flags","region",E[E.size_flag=='Large Towns'].rgn11nm.value_counts().to_dict(),"2011","Large towns (75,000 to 150,000 people in 2011) in each English region, from the ONS towns list.",ES,'medium')
M=pd.read_csv(T+'2025-08-19_scottish_munros.csv',encoding='latin-1');M=M[M['2021']=='Munro'];MS=[("Database of British and Irish Hills: Scottish Munros, via TidyTuesday (2025-08-19)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-08-19")]
fw=M.Name.str.split().str[0].str.replace(r"[^A-Za-zà-ÿ'-]",'',regex=True).value_counts().head(12)
add("A first word’s share of Munro names","Places & flags","first word",fw.to_dict(),"2021","How often each word starts the names of Scotland’s 282 Munros, among the 12 most common (Ben, Sgùrr, Beinn, Stob and so on).",MS,'medium')
bands=pd.cut(M.Height_m,[914,950,1000,1050,1100,1150,1200,1350],labels=['914–949 m','950–999 m','1,000–1,049 m','1,050–1,099 m','1,100–1,149 m','1,150–1,199 m','1,200 m and up']).value_counts().sort_index()
add("A height band’s share of Scotland’s Munros","Places & flags","height band",bands.to_dict(),"2021","Scotland’s 282 Munros (mountains over 3,000 ft) grouped by height.",MS,'hard')
W=pd.read_csv(T+'2023-04-25_winners.csv');WS=[("London Marathon winners, via TidyTuesday (2023-04-25)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2023/2023-04-25")]
add("A country’s share of London Marathon wins","Sport","country",W.Nationality.value_counts().to_dict(),"1981–2022","Winners of every London Marathon race (men, women and wheelchair races), 1981–2022.",WS,'easy')
add("A country’s share of London Marathon men’s and women’s wins","Sport","country",W[W.Category.isin(['Men','Women'])].Nationality.value_counts().to_dict(),"1981–2022","Winners of the men’s and women’s London Marathon, 1981–2022.",WS,'easy')
S=pd.read_csv(T+'2024-07-16_ewf_standings.csv');S=S[S.tier==1];FS=[("English Women’s Football database, via TidyTuesday (2024-07-16)","https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-07-16")]
S['club']=S.team_name.str.replace(r' (Ladies|Women|LFC|Belles)$','',regex=True)
add("A club’s share of all Women’s Super League goals","Sport","club",S.groupby('club').goals_for.sum().sort_values(ascending=False).head(14).to_dict(),"2011–2024","Goals scored in the top tier of English women’s football since the WSL began in 2011, among the 14 highest-scoring clubs.",WS[:0]+FS,'medium')
add("A club’s share of all Women’s Super League points","Sport","club",S.groupby('club').points.sum().sort_values(ascending=False).head(14).to_dict(),"2011–2024","League points won in the top tier of English women’s football since 2011, among the 14 clubs with the most.",FS,'medium')
print(B.commit({},'2026-12-21s'))
b=json.load(open('/home/claude/art3/bank.json'))
for q in b['questions']:
    if q['q'] in meta:
        q.update(sub='UK',diff=meta[q['q']],style='A',sample='n/a (records or official statistics)',broad=True);q.pop('q_orig',None)
        print(' ',q['q'],len(q['items']),[(i['n'],round(i['p'])) for i in q['items'][:4]],sum(1 for i in q['items'] if 7<=i['p']<=13))
json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
