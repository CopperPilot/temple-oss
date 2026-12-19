#!/bin/bash
/usr/bin/python3 - 2>&1 <<'PY' | grep -v assert
import pcbnew
P="/home/aditya/.t3/worktrees/temple-oss/t3-b8c33ed4/hardware/optical-wellness-pod.kicad_pcb"; b=pcbnew.LoadBoard(P); mm=pcbnew.FromMM
n=0
for t in b.GetTracks():
    if t.Type()==pcbnew.PCB_TRACE_T and t.GetWidth()<mm(0.09): t.SetWidth(mm(0.09)); n+=1
if n: b.Save(P)
print("widened",n)
PY
/home/aditya/.t3/worktrees/temple-oss/t3-b8c33ed4/.copperpilot/tmp/scripts/drc.sh | head -2
/tmp/rea/venv/bin/python3 - <<'PY'
import json; d=json.load(open('/tmp/drc_now.json'))
for v in d['violations']:
    if v['severity']=='error' or 'dangling' in v['type'] or v['type']=='hole_to_hole': print(v['type'],v['description'][40:80],[(i['description'][:55],round(i['pos']['x'],3),round(i['pos']['y'],3)) for i in v['items']])
for u in d['unconnected_items']: print('U',[(i['description'][:50],round(i['pos']['x'],2),round(i['pos']['y'],2)) for i in u['items']])
PY
