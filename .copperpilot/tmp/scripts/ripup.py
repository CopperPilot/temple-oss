import pcbnew, sys, json
PCB="hardware/optical-wellness-pod.kicad_pcb"
b=pcbnew.LoadBoard(PCB); mm=pcbnew.FromMM
FP=lambda r:[f for f in b.GetFootprints() if f.GetReference()==r][0]
CHG=["Q1","U8","Q2","L2","U7","C7","U9","L1","C32","F1","R18","R19"]
keep={"GND","+1V8"}
rip=set()
for r in CHG:
    for p in FP(r).Pads():
        if p.GetNetname() and p.GetNetname() not in keep: rip.add(p.GetNetname())
print("rip nets",sorted(rip))
oldpads=[pcbnew.BOX2I(pcbnew.VECTOR2I(int(a),int(c)),pcbnew.VECTOR2L(int(bb-a),int(d-c))) for a,c,bb,d in json.load(open(".copperpilot/tmp/oldpads.json"))]
areas=[]
for r in CHG:
    f=FP(r); lay=pcbnew.B_Cu if f.IsFlipped() else pcbnew.F_Cu
    cy=f.GetCourtyard(pcbnew.B_CrtYd if f.IsFlipped() else pcbnew.F_CrtYd).BBox(); cy.Inflate(mm(0.12))
    areas.append((cy,lay))
dele=[]
for t in b.GetTracks():
    if t.GetNetname() in rip: dele.append(t); continue
    isvia=t.Type()==pcbnew.PCB_VIA_T
    bb=t.GetBoundingBox()
    hit=False
    for cy,lay in areas:
        if bb.Intersects(cy) and (isvia or t.GetLayer()==lay): hit=True;break
    if not hit and not isvia:
        for ob in oldpads:
            if ob.Contains(t.GetStart()) or ob.Contains(t.GetEnd()): hit=True;break
    if hit: dele.append(t)
for t in dele: b.Remove(t)
print("removed",len(dele))
# iterative dangling cleanup for remaining tracks
def endpoints_ok(t):
    ok=[]
    for pt in (t.GetStart(),t.GetEnd()):
        c=False
        for p in b.GetPads():
            if p.GetNetCode()==t.GetNetCode() and p.IsOnLayer(t.GetLayer()) and p.HitTest(pt): c=True;break
        if not c:
            for u in b.GetTracks():
                if u is t or u.GetNetCode()!=t.GetNetCode(): continue
                if u.Type()==pcbnew.PCB_VIA_T:
                    if (u.GetPosition()-pt).EuclideanNorm()<u.GetWidth(pcbnew.F_Cu)//2: c=True;break
                elif u.GetLayer()==t.GetLayer() and (u.GetStart()==pt or u.GetEnd()==pt or u.HitTest(pt)): c=True;break
        if not c:
            for z in b.Zones():
                if z.GetNetCode()==t.GetNetCode() and not z.GetIsRuleArea() and z.IsOnLayer(t.GetLayer()) and z.HitTestFilledArea(t.GetLayer(),pt): c=True;break
        ok.append(c)
    return all(ok)
for it in range(6):
    dang=[t for t in b.GetTracks() if t.Type()!=pcbnew.PCB_VIA_T and not endpoints_ok(t)]
    for t in dang: b.Remove(t)
    print("dangling removed",len(dang))
    if not dang: break
b.Save(PCB)
