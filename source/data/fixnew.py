import json,sys
def fix(names,added='2026-12-22'):
    b=json.load(open('/home/claude/art3/bank.json'))
    SUB={'Places & flags':'Geography','Science & nature':'Nature','Home & habits':'Everyday life','Money & work':'Business','History & people':'People','Books & words':'Words','TV, film & music':'Screen & music','Food & drink':'Food','Sport':'Sport','Art & culture':'Art','Animals':'Animals','Travel & transport':'Travel','Tech & brands':'Tech','Space':'Space','Body & health':'Body'}
    n=0
    for q in b['questions']:
        if q['q'] in names:
            q.update(added=added,style='A',broad=True,diff='medium',sample='n/a (records or official statistics)',sub=SUB.get(q['cat'],q['cat']),method=q.get('method') or 'dataset')
            q.pop('q_orig',None);q.pop('pq',None);n+=1
    json.dump(b,open('/home/claude/art3/bank.json','w'),ensure_ascii=False,separators=(',',':'))
    return n,len(b['questions'])
