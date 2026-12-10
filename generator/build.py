import json, sys, datetime as dt
sys.path.insert(0, '.')
import d1, d2, d3, d4
from patches import P
weeks = d1.WEEKS + d2.WEEKS + d3.WEEKS + d4.WEEKS
slots = [(0,'wfh'),(2,'code'),(4,'keys'),(6,'cozy')]
start = dt.date(2027,2,1); out=[]; probs=[]
for wi, w in enumerate(weeks):
    mon = start + dt.timedelta(days=7*wi)
    for si, e in enumerate(w):
        d = mon + dt.timedelta(days=slots[si][0])
        e['date'] = d.isoformat(); e['pillar'] = e['pillar'] or slots[si][1]
        if len(e['tags']) != 4: probs.append((e['date'], 'tags', e['tags']))
        pass
        if False and any('...' in s for s in e['onscreen']) or len(e['shots'])<3: probs.append((e['date'], e['title']))
        for k,v in P.get(e['date'],{}).items(): e[k]=v.split('|')
        out.append(e)
print(len(weeks), 'weeks', len(out), 'reels', out[-1]['date'])
for p in probs: print(p)
json.dump(out, open('../plan.json','w'), ensure_ascii=False, separators=(',',':'))
