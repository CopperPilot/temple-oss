import json, sys, itertools, numpy as np
from shapely.geometry import box, Point
from shapely.ops import unary_union
D=json.load(open(".copperpilot/tmp/board.json"))
F={f["ref"]:f for f in D["fps"] if f["side"]=="B"}
M=0.1  # courtyard margin around lands
def inside_outline(r, ins):
    # r: (x0,y0,x1,y1); stadium centre x 148.5, y 99..111, R 6
    for (x,y) in [(r[0],r[1]),(r[2],r[1]),(r[0],r[3]),(r[2],r[3])]:
        yc=min(max(y,99),111)
        if (x-148.5)**2+(y-yc)**2 > (6-ins)**2: return False
    return True
def lands_of(ref):
    p=F[ref]["pads"]; return (min(a[0] for a in p),min(a[1] for a in p),max(a[2] for a in p),max(a[3] for a in p))
def cy_of(ref):
    l=lands_of(ref); c=F[ref]["cy"]
    return (min(l[0]-M,c[0]),min(l[1]-M,c[1]),max(l[2]+M,c[2]),max(l[3]+M,c[3]))
# part templates at rot0 relative to centre: lands (w,h), cy (w,h), class
T={
 "L0806":dict(l=(3.2,1.8),c=(3.4,2.0),cls=None),
 "C0603":dict(l=(2.45,0.95),c=(2.96,1.46),cls="0603"),
}
def tmpl_from_board(ref):
    f=F[ref]; l=lands_of(ref); c=cy_of(ref); x,y=f["x"],f["y"]
    rel_l=(l[0]-x,l[1]-y,l[2]-x,l[3]-y); rel_c=(c[0]-x,c[1]-y,c[2]-x,c[3]-y)
    if abs(f["rot"])%180==90:  # convert to rot0 by swapping
        rel_l=(rel_l[1],rel_l[0],rel_l[3],rel_l[2]); rel_c=(rel_c[1],rel_c[0],rel_c[3],rel_c[2])
    return rel_l, rel_c
def sym(w,h): return (-w/2,-h/2,w/2,h/2)
def rot(r,deg):
    return r if deg%180==0 else (r[1],r[0],r[3],r[2])
movable=sys.argv[1].split(",")
U1L=box(*lands_of("U1"))
obst=[]
for ref,f in F.items():
    if ref in movable: continue
    obst.append((ref, box(*cy_of(ref)), unary_union([box(*p[:4]) for p in f["pads"]]), ref in ("U1",), None))
CLS={"Q1":"SOT","U9":"SOT","U8":"SOT","C7":"0603","C32":"0603"}
def minsp(a,b):
    if "QFN" in (a,b): return 1.0
    if "SOT" in (a,b): return 0.4 if a==b else 0.2
    return 0.18
def templ(ref):
    if ref in ("L1","L2"): return sym(3.2,1.8), sym(3.4,2.0)
    if ref in ("C7","C32"): return sym(2.45,0.95), sym(2.96,1.46)
    return tmpl_from_board(ref)
anch=json.loads(sys.argv[2])
placed={}
def ok(ref, l, c):
    if not inside_outline(l,0.3) or not inside_outline(c,0.0): return False
    cb=box(*c); lb=box(*l)
    for (oref,ocy,olands,isu1,_) in obst:
        if cb.intersects(ocy) and cb.intersection(ocy).area>1e-6: return False
        if lb.distance(olands)<0.15: return False
    cls=CLS.get(ref)
    if cls and lb.distance(U1L)<1.0: return False
    for pr,(pl,pc) in placed.items():
        if cb.intersection(box(*pc)).area>1e-6: return False
        a,b=CLS.get(ref),CLS.get(pr)
        if a and b and lb.distance(box(*pl))<minsp(a,b): return False
    return True
order=[a[0] for a in anch]
def cands(ref, ax, ay, rots):
    out=[]
    lt,ct=templ(ref)
    for r in rots:
        L=rot(lt,r); C=rot(ct,r)
        for dx in np.arange(-6,6.01,0.05):
            for dy in np.arange(-8,8.01,0.05):
                x,y=ax+dx,ay+dy
                out.append((dx*dx+dy*dy,x,y,r,(x+L[0],y+L[1],x+L[2],y+L[3]),(x+C[0],y+C[1],x+C[2],y+C[3])))
    out.sort(key=lambda t:t[0]); return out
res={}
def solve(i):
    if i==len(anch): return True
    ref,ax,ay,rots=anch[i]
    if isinstance(ax,str): ax=res[ax][0]; 
    if isinstance(ay,str): ay=res.get(ay,(150,105))[1]
    n=0
    for d,x,y,r,l,c in cands(ref,ax,ay,rots):
        if ok(ref,l,c):
            placed[ref]=(l,c); res[ref]=(round(x,3),round(y,3),r)
            n+=1
            if solve(i+1): return True
            del placed[ref]; del res[ref]
            if n>=int(sys.argv[3]) if len(sys.argv)>3 else 3: break
    return False
print(solve(0), json.dumps(res))
# greedy diagnostics
placed.clear(); res.clear()
for ref,ax,ay,rots in anch:
    if isinstance(ax,str): ax=res.get(ax,(150,105))[0]
    if isinstance(ay,str): ay=res.get(ay,(150,105))[1]
    for d,x,y,r,l,c in cands(ref,ax,ay,rots):
        if ok(ref,l,c):
            placed[ref]=(l,c); res[ref]=(round(x,3),round(y,3),r); break
    print(ref, res.get(ref,"FAIL"))
