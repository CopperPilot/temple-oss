import json, sys, time, numpy as np
D=json.load(open(".copperpilot/tmp/board.json"))
F={f["ref"]:f for f in D["fps"] if f["side"]=="B"}
M=0.05
def bb(rs): return (min(r[0] for r in rs),min(r[1] for r in rs),max(r[2] for r in rs),max(r[3] for r in rs))
def cy_of(ref):
    l=bb([p[:4] for p in F[ref]["pads"]]); c=F[ref]["cy"]
    return (min(l[0]-M,c[0]),min(l[1]-M,c[1]),max(l[2]+M,c[2]),max(l[3]+M,c[3]))
def rr(r,deg):  # rotate rect about origin by 90 multiples
    return r if deg%180==0 else (r[1],r[0],r[3],r[2])
def tmpl(ref):
    if ref in ("L1","L2"): return [(-1.6,-.9,-.4,.9),(.4,-.9,1.6,.9)],(-1.65,-.95,1.65,.95)
    if ref in ("C7","C32"): return [(-1.225,-.475,-.325,.475),(.325,-.475,1.225,.475)],(-1.48,-.73,1.48,.73)
    if ref in ("R18","R19"): return [(-.79,-.27,-.21,.27),(.21,-.27,.79,.27)],(-.93,-.47,.93,.47)
    f=F[ref]; x,y=f["x"],f["y"]; c=cy_of(ref)
    ps=[(p[0]-x,p[1]-y,p[2]-x,p[3]-y) for p in f["pads"]]; rc=(c[0]-x,c[1]-y,c[2]-x,c[3]-y)
    if abs(f["rot"])%180==90: ps=[rr(p,90) for p in ps]; rc=rr(rc,90)
    return ps,rc
def inside(r,ins):
    for (x,y) in [(r[0],r[1]),(r[2],r[1]),(r[0],r[3]),(r[2],r[3])]:
        yc=min(max(y,99),111)
        if (x-148.5)**2+(y-yc)**2 > (6-ins)**2+1e-9: return False
    return True
def ov(a,b): return min(a[2],b[2])-max(a[0],b[0])>1e-6 and min(a[3],b[3])-max(a[1],b[1])>1e-6
def dist(a,b):
    dx=max(0,max(a[0],b[0])-min(a[2],b[2])); dy=max(0,max(a[1],b[1])-min(a[3],b[3])); return (dx*dx+dy*dy)**.5
def dmin(A,B): return min(dist(a,b) for a in A for b in B)
CLS={"Q1":"SOT","U9":"SOT","U8":"SOT","C7":"0603","C32":"0603","R18":"0402","R19":"0402"}
def minsp(a,b):
    if "SOT" in (a,b): return 0.4 if a==b else 0.2
    return 0.18 if "0603" in (a,b) else 0.15
args=[a for a in sys.argv[1:] if not a.startswith("--")]
spec=json.loads(args[0]); TL=float(args[1]) if len(args)>1 else 120
movable=[s[0] for s in spec]
U1P=[tuple(p[:4]) for p in F["U1"]["pads"]]+[(145.0,101.1,151.0,107.1)]; U1B=bb(U1P)
obst=[(r,cy_of(r),[tuple(p[:4]) for p in F[r]["pads"]]) for r in F if r not in movable]
def place(ref,x,y,r):
    ps,c=tmpl(ref); ps=[rr(p,r) for p in ps]; c=rr(c,r)
    return [(x+p[0],y+p[1],x+p[2],y+p[3]) for p in ps],(x+c[0],y+c[1],x+c[2],y+c[3])
def valid_fixed(ref,P,c):
    if not all(inside(p,0.3) for p in P): return False
    for (o,oc,ops) in obst:
        if ov(c,oc): return False
        if dmin(P,ops)<0.03: return False
    if CLS.get(ref) and dist(bb(P),U1B)<1.0 and dmin(P,U1P)<1.0: return False
    return True
C={}
for ref,ax,ay,rots,R in spec:
    out=[]
    for r in rots:
        for x in np.arange(ax-R,ax+R+1e-6,0.05):
            for y in np.arange(ay-R,ay+R+1e-6,0.05):
                P,c=place(ref,x,y,r)
                if valid_fixed(ref,P,c): out.append(((x-ax)**2+(y-ay)**2,round(x,3),round(y,3),r,P,c))
    out.sort(key=lambda t:t[0]); C[ref]=out; print(ref,len(out),file=sys.stderr)
order=movable
placed={}; t0=time.time(); best=[0,None]
def compat(ref,P,c):
    for pr,(pP,pc,_) in placed.items():
        if ov(c,pc): return False
        d=dmin(P,pP)
        if d<0.03: return False
        a,b=CLS.get(ref),CLS.get(pr)
        if a and b and d<minsp(a,b): return False
    return True
def solve(i):
    if time.time()-t0>TL: return False
    if i>best[0]: best[0]=i; best[1]={k:v[2] for k,v in placed.items()}
    if i==len(order): return True
    ref=order[i]; tried=[]
    for d,x,y,r,P,c in C[ref]:
        if any(abs(x-tx)<0.5 and abs(y-ty)<0.5 and r==tr for tx,ty,tr in tried): continue
        if compat(ref,P,c):
            tried.append((x,y,r)); placed[ref]=(P,c,(x,y,r))
            if solve(i+1): return True
            del placed[ref]
            if len(tried)>=int(__import__("os").environ.get("BR","5")): break
    return False
ok=solve(0)
print(ok, json.dumps({k:v[2] for k,v in placed.items()} if ok else best))
