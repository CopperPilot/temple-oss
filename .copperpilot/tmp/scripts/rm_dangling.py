import pcbnew, json
P="hardware/optical-wellness-pod.kicad_pcb"
d=json.load(open("/tmp/drc_now.json"))
ids={i["uuid"] for v in d["violations"] if v["type"] in ("track_dangling","via_dangling") for i in v["items"]}
b=pcbnew.LoadBoard(P); n=0
for t in list(b.GetTracks()):
    if t.m_Uuid.AsString() in ids: b.Remove(t); n+=1
b.Save(P); print("removed",n)
