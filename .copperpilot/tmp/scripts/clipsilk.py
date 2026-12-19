# Clip F.SilkS graphics of library footprints to (courtyard shrunk by INSET) minus (pads grown by PADCLR).
import sys, os, math, pcbnew
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
LIB = sys.argv[1]; names = sys.argv[2].split(",")
INSET = 0.1; PADCLR = 0.15
T = pcbnew.ToMM; mm = pcbnew.FromMM
def pol(sp):
    out = []
    for i in range(sp.OutlineCount()):
        o = sp.Outline(i)
        out.append(Polygon([(T(o.CPoint(j).x), T(o.CPoint(j).y)) for j in range(o.PointCount())]).buffer(0))
    return unary_union(out)
for name in names:
    fp = pcbnew.FootprintLoad(LIB, name)
    fp.BuildCourtyardCaches()
    cy = pol(fp.GetCourtyard(pcbnew.F_CrtYd))
    pads = []
    for p in fp.Pads():
        sp = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(sp, pcbnew.F_Cu, 0, mm(0.005), pcbnew.ERROR_INSIDE)
        pads.append(pol(sp))
    allowed = cy.buffer(-INSET).difference(unary_union(pads).buffer(PADCLR))
    removed = added = kept = 0
    for g in list(fp.GraphicalItems()):
        if g.GetClass() != "PCB_SHAPE" or g.GetLayer() != pcbnew.F_SilkS: continue
        w = T(g.GetWidth()); sh = g.GetShape()
        if sh == pcbnew.SHAPE_T_SEGMENT:
            ln = LineString([(T(g.GetStart().x), T(g.GetStart().y)), (T(g.GetEnd().x), T(g.GetEnd().y))])
            reg = allowed.buffer(-w / 2)
            part = ln.intersection(reg)
            segs = [s for s in getattr(part, "geoms", [part]) if s.geom_type == "LineString" and s.length > 0.1]
            if len(segs) == 1 and abs(segs[0].length - ln.length) < 1e-4: kept += 1; continue
            fp.Remove(g); removed += 1
            for s in segs:
                (x1, y1), (x2, y2) = s.coords[0], s.coords[-1]
                n = pcbnew.PCB_SHAPE(fp); n.SetShape(pcbnew.SHAPE_T_SEGMENT); n.SetLayer(pcbnew.F_SilkS); n.SetWidth(mm(w))
                n.SetStart(pcbnew.VECTOR2I(mm(x1), mm(y1))); n.SetEnd(pcbnew.VECTOR2I(mm(x2), mm(y2))); fp.Add(n); added += 1
        else:
            sp = pcbnew.SHAPE_POLY_SET(); g.TransformShapeToPolygon(sp, pcbnew.F_SilkS, 0, mm(0.005), pcbnew.ERROR_INSIDE)
            gp = pol(sp)
            if allowed.contains(gp): kept += 1
            else: fp.Remove(g); removed += 1
    pcbnew.FootprintSave(LIB, fp)
    print(name, "kept", kept, "removed", removed, "added", added)
