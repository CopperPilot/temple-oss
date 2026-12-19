import pcbnew, sys
b = pcbnew.LoadBoard(sys.argv[1])
o = b.GetDesignSettings().GetAuxOrigin()
bb = b.GetBoardEdgesBoundingBox()
print("origin", pcbnew.ToMM(o.x), pcbnew.ToMM(o.y), "edges", pcbnew.ToMM(bb.GetX()),pcbnew.ToMM(bb.GetY()),pcbnew.ToMM(bb.GetWidth()),pcbnew.ToMM(bb.GetHeight()))
for f in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
    p = f.GetPosition(); cy = f.GetCourtyard(pcbnew.F_CrtYd if not f.IsFlipped() else pcbnew.B_CrtYd)
    r = f.GetReference()
    if len(sys.argv)>2 and r not in sys.argv[2].split(","): continue
    bbx = f.GetBoundingBox(False)
    print(r, f.GetFPIDAsString(), "%.3f %.3f"%(pcbnew.ToMM(p.x),pcbnew.ToMM(p.y)), "rel %.2f %.2f"%(pcbnew.ToMM(p.x-o.x),pcbnew.ToMM(p.y-o.y)), f.GetOrientationDegrees(), "B" if f.IsFlipped() else "F",
      "bbox %.2f %.2f %.2f %.2f"%(pcbnew.ToMM(bbx.GetLeft()),pcbnew.ToMM(bbx.GetTop()),pcbnew.ToMM(bbx.GetRight()),pcbnew.ToMM(bbx.GetBottom())))
