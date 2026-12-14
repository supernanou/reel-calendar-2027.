import json, sys, datetime as dt
sys.path.insert(0, '.')
import re as _re
import d1, d2, d3, d4, x1, x2, x3, x4, kids1, kids2, cozy1, cozy2, mon1, mon2
MON = {**mon1.X, **mon2.X}  # WFH Routine Monday, Mar-Dec: replaces the old Monday briefs
EMO = _re.compile('[\U0001F000-\U0001FAFF\u2300-\u23FF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]')
CODE = _re.compile(r'[()\[\]{}=;<>`"]|\w\.\w')
def style(e):
    # house style: main reels are 15 s; on-screen text is lowercase with no emoji (code lines keep their case)
    if e['pillar'] != 'cozy': e['secs'] = 15
    lines = [' '.join(EMO.sub('', l).split()) for l in e['onscreen']]
    e['onscreen'] = [l if CODE.search(l) else l.lower() for l in lines if l]
from patches import P
weeks = d1.WEEKS + d2.WEEKS + d3.WEEKS + d4.WEEKS
slots = [(0,'wfh'),(2,'code'),(4,'keys'),(6,'cozy')]
xslot = {1:'cozy', 3:'wfh', 5:'kids'}  # Tue, Thu, Sat. Sundays are free
start = dt.date(2027,2,1); out=[]; probs=[]
def check(e):
    if len(e['tags']) != 4: probs.append((e['date'], 'tags', e['tags']))
    for k,v in P.get(e['date'],{}).items(): e[k]=v.split('|')
for wi, w in enumerate(weeks):
    mon = start + dt.timedelta(days=7*wi)
    for si, e in enumerate(w):
        if si == 3: continue  # Sundays are free (old Cozy Sunday briefs kept in d1-d4, not published)
        d = mon + dt.timedelta(days=slots[si][0])
        if d.isoformat() in MON:
            e = MON.pop(d.isoformat()); e['date'] = d.isoformat(); e['pillar'] = 'wfh'
            if len(e['tags']) != 4: probs.append((e['date'], 'tags', e['tags']))
            style(e); out.append(e); continue
        e['date'] = d.isoformat(); e['pillar'] = e['pillar'] or slots[si][1]
        check(e); style(e); out.append(e)
extra = {**x1.X, **x2.X, **x3.X, **x4.X, **kids1.X, **kids2.X, **cozy1.X, **cozy2.X}
d = start
while d <= dt.date(2027,12,31):
    if d.weekday() in xslot:
        k = d.isoformat()
        if k not in extra: probs.append((k, 'missing'))
        else:
            e = extra.pop(k); e['date'] = k; e['pillar'] = e['pillar'] or xslot[d.weekday()]
            check(e); style(e); out.append(e)
    d += dt.timedelta(days=1)
for k in MON: probs.append((k, 'not a Monday'))
for k in extra: probs.append((k, 'not a Tue/Thu/Sat'))
out.sort(key=lambda e: e['date'])
titles = [e['title'].lower() for e in out]
for t in set(titles):
    if titles.count(t) > 1: probs.append(('dup title', t))
print(len(weeks), 'weeks', len(out), 'reels', out[-1]['date'])
for p in probs: print('PROBLEM', p)
import glob
from camera import POS
cam = {}
for f in sorted(glob.glob('cam/*.json')): cam.update(json.load(open(f)))
for e in out:
    c = cam.get(e['date'])
    if not c: probs.append((e['date'], 'no camera')); continue
    if len(c) != len(e['shots']): probs.append((e['date'], 'camera count', len(c), len(e['shots'])))
    for x in c:
        if x.split(':')[0] not in POS: probs.append((e['date'], 'bad camera code', x))
    e['cam'] = c
print(len(cam), 'camera entries')
import os
json.dump(out, open('../plan.tmp','w'), ensure_ascii=False, separators=(',',':')); os.replace('../plan.tmp','../plan.json')

# embed the plan in the page so page and data always match
import re
h = open('../index.html').read()
data = json.dumps(out, ensure_ascii=False, separators=(',',':')).replace('</', '<\\/')
h = re.sub(r'/\*PLAN\*/.*?/\*ENDPLAN\*/', lambda m: '/*PLAN*/' + data + '/*ENDPLAN*/', h, flags=re.S)
open('../index.html','w').write(h)
print('embedded in index.html')
