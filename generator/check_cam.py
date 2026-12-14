# usage: python3 check_cam.py cam/FILE.json START END [--thursdays-only|--skip-thursdays]
import json, sys, datetime as dt
from camera import POS
f, a, b = sys.argv[1:4]; mode = sys.argv[4] if len(sys.argv) > 4 else ''
plan = {e['date']: e for e in json.load(open('../plan.json'))}
cam = json.load(open(f)); bad = []
want = [d for d in plan if a <= d <= b and (mode != '--thursdays-only' or dt.date.fromisoformat(d).weekday() == 3)
        and (mode != '--skip-thursdays' or dt.date.fromisoformat(d).weekday() != 3)]
for d in want:
    if d not in cam: bad.append((d, 'missing')); continue
    if len(cam[d]) != len(plan[d]['shots']): bad.append((d, 'count', len(cam[d]), len(plan[d]['shots'])))
    for x in cam[d]:
        if x.split(':')[0] not in POS: bad.append((d, 'code', x))
for d in cam:
    if d not in want: bad.append((d, 'unexpected date'))
print(len(want), 'expected,', len(cam), 'written'); [print('PROBLEM', p) for p in bad]
