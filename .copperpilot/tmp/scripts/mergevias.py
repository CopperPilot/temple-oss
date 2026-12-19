import pcbnew, sys, math
P=sys.argv[1]; b=pcbnew.LoadBoard(P); T=pcbnew.ToMM
vias=[t for t in b.GetTracks() if t.Type()==pcbnew.PCB_VIA_T]
gone=set(); n=0
for i,a in enumerate(vias):
    if id(a) in gone: continue
    for c in vias[i+1:]:
        if id(c) in gone or c.GetNetCode()!=a.GetNetCode(): continue
        pa,pc=a.GetPosition(),c.GetPosition()
        if math.hypot(T(pa.x-pc.x),T(pa.y-pc.y))<0.36:
            for t in b.GetTracks():
                if t.Type()==pcbnew.PCB_TRACE_T and t.GetNetCode()==a.GetNetCode():
                    if t.GetStart()==pc: t.SetStart(pa)
                    if t.GetEnd()==pc: t.SetEnd(pa)
            b.Remove(c); gone.add(id(c)); n+=1
for t in list(b.GetTracks()):
    if t.Type()==pcbnew.PCB_TRACE_T and t.GetStart()==t.GetEnd(): b.Remove(t)
b.Save(P); print("merged",n)
