import pcbnew, sys, json
b = pcbnew.LoadBoard(sys.argv[1]); mm=pcbnew.ToMM
D={"fps":[],"tracks":[],"vias":[],"edge":[]}
for d in b.GetDrawings():
    if d.GetLayer()==pcbnew.Edge_Cuts:
        if d.GetShape()==pcbnew.SHAPE_T_ARC:
            c=d.GetCenter(); D["edge"].append(["arc",mm(c.x),mm(c.y),mm(d.GetRadius()),d.GetArcAngleStart().AsDegrees(),d.GetArcAngle().AsDegrees()])
        else: D["edge"].append(["seg",mm(d.GetStart().x),mm(d.GetStart().y),mm(d.GetEnd().x),mm(d.GetEnd().y)])
for f in b.GetFootprints():
    fl=f.IsFlipped(); cy=f.GetCourtyard(pcbnew.B_CrtYd if fl else pcbnew.F_CrtYd)
    bb=cy.BBox() if cy.OutlineCount() else None
    pads=[]
    for p in f.Pads():
        q=p.GetBoundingBox(); pads.append([mm(q.GetLeft()),mm(q.GetTop()),mm(q.GetRight()),mm(q.GetBottom()),p.GetNetname(),p.GetNumber()])
    pos=f.GetPosition()
    D["fps"].append({"ref":f.GetReference(),"side":"B" if fl else "F","x":mm(pos.x),"y":mm(pos.y),"rot":f.GetOrientationDegrees(),"fpid":f.GetFPIDAsString(),
       "cy":[mm(bb.GetLeft()),mm(bb.GetTop()),mm(bb.GetRight()),mm(bb.GetBottom())] if bb else None,"pads":pads})
for t in b.GetTracks():
    if t.Type()==pcbnew.PCB_VIA_T:
        D["vias"].append([mm(t.GetPosition().x),mm(t.GetPosition().y),mm(t.GetWidth(pcbnew.F_Cu)),t.GetNetname()])
    else:
        D["tracks"].append([b.GetLayerName(t.GetLayer()),mm(t.GetStart().x),mm(t.GetStart().y),mm(t.GetEnd().x),mm(t.GetEnd().y),mm(t.GetWidth()),t.GetNetname()])
json.dump(D,open(sys.argv[2],"w"))
