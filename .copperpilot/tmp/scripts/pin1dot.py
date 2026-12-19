import sys, pcbnew
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union, nearest_points
LIB=sys.argv[1]; names=sys.argv[2].split(","); T=pcbnew.ToMM; mm=pcbnew.FromMM
def pol(sp):
    out=[]
    for i in range(sp.OutlineCount()):
        o=sp.Outline(i); out.append(Polygon([(T(o.CPoint(j).x),T(o.CPoint(j).y)) for j in range(o.PointCount())]).buffer(0))
    return unary_union(out)
for name in names:
    fp=pcbnew.FootprintLoad(LIB,name); fp.BuildCourtyardCaches()
    cy=pol(fp.GetCourtyard(pcbnew.F_CrtYd)); pads=[]
    p1=None
    for p in fp.Pads():
        sp=pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(sp,pcbnew.F_Cu,0,mm(0.005),pcbnew.ERROR_INSIDE); pads.append(pol(sp))
        if p.GetNumber()=="1": p1=Point(T(p.GetPosition().x),T(p.GetPosition().y))
    R=0.075; W=0.1
    ok=cy.buffer(-(0.1+R+W/2)).difference(unary_union(pads).buffer(0.15+R+W/2))
    if ok.is_empty or p1 is None: print(name,"no room"); continue
    q=nearest_points(ok,p1)[0]
    if q.distance(p1)>1.2: print(name,"too far",q.distance(p1)); continue
    c=pcbnew.PCB_SHAPE(fp); c.SetShape(pcbnew.SHAPE_T_CIRCLE); c.SetLayer(pcbnew.F_SilkS); c.SetWidth(mm(W))
    c.SetCenter(pcbnew.VECTOR2I(mm(q.x),mm(q.y))); c.SetEnd(pcbnew.VECTOR2I(mm(q.x+R),mm(q.y))); fp.Add(c)
    pcbnew.FootprintSave(LIB,fp); print(name,"dot at",round(q.x,2),round(q.y,2),"dist",round(q.distance(p1),2))
