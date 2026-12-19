import sys, json, pcbnew
P=sys.argv[1]; spec=json.loads(sys.argv[2]); b=pcbnew.LoadBoard(P); mm=pcbnew.FromMM
for s in spec:
    net=b.FindNet(s["net"])
    if s["t"]=="via":
        v=pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(mm(s["x"]),mm(s["y"]))); v.SetWidth(mm(0.25)); v.SetDrill(mm(0.15)); v.SetNet(net); b.Add(v)
    else:
        pts=s["pts"]
        for (x,y),(x2,y2) in zip(pts,pts[1:]):
            t=pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(mm(x),mm(y))); t.SetEnd(pcbnew.VECTOR2I(mm(x2),mm(y2))); t.SetWidth(mm(s.get("w",0.09))); t.SetLayer(b.GetLayerID(s["l"])); t.SetNet(net); b.Add(t)
b.Save(P)
