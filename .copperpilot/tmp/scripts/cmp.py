import pcbnew, sys
sys.path.insert(0,".copperpilot/tmp/scripts"); from fpsync import *
b=pcbnew.LoadBoard(sys.argv[1])
def sig(fp):
    out=[]
    for p in fp.Pads():
        # in footprint-local coords
        pos=p.GetFPRelativePosition() if hasattr(p,'GetFPRelativePosition') else p.GetPos0()
        out.append((p.GetNumber(), p.GetAttribute(), p.GetShape(), round(pcbnew.ToMM(pos.x),3), round(pcbnew.ToMM(pos.y),3), round(pcbnew.ToMM(p.GetSize().x),3), round(pcbnew.ToMM(p.GetSize().y),3), round(pcbnew.ToMM(p.GetDrillSize().x),3), round(p.GetFPRelativeOrientation().AsDegrees(),1)))
    return sorted(out)
for f in b.GetFootprints():
    lib=load_lib_fp(f.GetFPIDAsString(),"hardware")
    # flip-normalize: compare a copy of board fp unflipped
    a=sig(f); l=sig(lib)
    if f.IsFlipped():
        a=sorted((n,at,sh,-x if False else x,y,w,h,d,o) for (n,at,sh,x,y,w,h,d,o) in a)
    if a!=l:
        print(f.GetReference(), f.GetFPIDAsString(), "board",len(a),"lib",len(l))
        sa,sl=set(a),set(l); print("   only board:",sorted(sa-sl)[:4]); print("   only lib:",sorted(sl-sa)[:4])
