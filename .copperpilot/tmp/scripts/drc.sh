#!/bin/bash
cd /home/aditya/.t3/worktrees/temple-oss/t3-b8c33ed4/hardware
kicad-cli pcb drc --schematic-parity --refill-zones --format json -o /tmp/drc_now.json optical-wellness-pod.kicad_pcb >/dev/null 2>&1
/tmp/rea/venv/bin/python3 - <<'PY'
import json; d=json.load(open('/tmp/drc_now.json'))
from collections import Counter
print("violations",Counter((v['type'],v['severity']) for v in d['violations']))
print("unconnected",len(d.get('unconnected_items',[])),"parity",len(d.get('schematic_parity',[])))
for v in d['violations'][:int(__import__('os').environ.get('N','12'))]: print(' ',v['type'],v['description'][:60],[i['description'][:60] for i in v['items']])
for v in d.get('schematic_parity',[])[:15]: print(' P',v['type'],v['description'][:80],[i['description'][:60] for i in v['items']])
PY
