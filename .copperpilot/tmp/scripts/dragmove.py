# move footprints by (dx,dy) and drag attached track ends / vias inside their pads
import sys, json, pcbnew
P = sys.argv[1]; moves = json.loads(sys.argv[2])
b = pcbnew.LoadBoard(P); mm = pcbnew.FromMM
FP = {f.GetReference(): f for f in b.GetFootprints()}
for ref, (dx, dy) in moves.items():
    f = FP[ref]; d = pcbnew.VECTOR2I(mm(dx), mm(dy))
    boxes = []
    for p in f.Pads():
        bb = p.GetBoundingBox(); boxes.append((p, bb))
    for t in b.GetTracks():
        for p, bb in boxes:
            if t.GetNetCode() != p.GetNetCode(): continue
            if t.Type() == pcbnew.PCB_VIA_T:
                if bb.Contains(t.GetPosition()) and t.IsOnLayer(p.GetLayer() if p.GetAttribute()==pcbnew.PAD_ATTRIB_SMD else pcbnew.F_Cu):
                    t.SetPosition(t.GetPosition() + d)
                    # drag tracks ending at this via
                continue
            if not any(p.IsOnLayer(l) for l in [t.GetLayer()]): continue
            if bb.Contains(t.GetStart()): t.SetStart(t.GetStart() + d)
            if bb.Contains(t.GetEnd()): t.SetEnd(t.GetEnd() + d)
    f.Move(d)
b.Save(P)
print("moved", list(moves))
