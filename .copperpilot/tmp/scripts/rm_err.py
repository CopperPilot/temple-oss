import pcbnew, json, sys
P="hardware/optical-wellness-pod.kicad_pcb"
d=json.load(open("/tmp/drc_now.json"))
types=set(sys.argv[1].split(",")) if len(sys.argv)>1 else None
ids=set()
for v in d["violations"]:
    if v["severity"]!="error" and v["type"] not in ("track_dangling","via_dangling","hole_to_hole","holes_co_located"): continue
    if types and v["type"] not in types: continue
    for i in v["items"]:
        if i["description"].startswith(("Track","Via")): ids.add(i["uuid"])
b=pcbnew.LoadBoard(P); n=0
for t in list(b.GetTracks()):
    if t.m_Uuid.AsString() in ids: b.Remove(t); n+=1
b.Save(P); print("removed",n)
