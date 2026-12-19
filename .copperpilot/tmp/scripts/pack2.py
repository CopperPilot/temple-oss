import json, sys, time, numpy as np
D=json.load(open(".copperpilot/tmp/board.json"))
F={f["ref"]:f for f in D["fps"] if f["side"]=="B"}
M=0.05
def lands_of(ref):
    p=F[ref]["pads"]; return (min(a[0] for a in p),min(a[1] for a in p),max(a[2] for a in p),max(a[3] for a in p))
def cy_of(ref):
    l=lands_of(ref); c=F[ref]["cy"]
    return (min(l[0]-M,c[0]),min(l[1]-M,c[1]),max(l[2]+M,c[2]),max(l[3]+M,c[3]))
def tmpl(ref):
    if ref in ("L1","L2"): return (-1.6,-.9,1.6,.9),(-1.65,-.95,1.65,.95)
    if ref in ("C7","C32"): return (-1.225,-.475,1.225,.475),(-1.48,-.73,1.48,.73)
    f=F[ref]; l=lands_of(ref); c=cy_of(ref); x,y=f["x"],f["y"]
    rl=(l[0]-x,l[1]-y,l[2]-x,l[3]-y); rc=(c[0]-x,c[1]-y,c[2]-x,c[3]-y)
    if abs(f["rot"])%180==90: rl=(rl[1],rl[0],rl[3],rl[2]); rc=(rc[1],rc[0],rc[3],rc[2])
    return rl,rc
def rot(r,d): return r if d%180==0 else (r[1],r[0],r[3],r[2])
def inside(r,ins):
    for (x,y) in [(r[0],r[1]),(r[2],r[1]),(r[0],r[3]),(r[2],r[3])]:
        yc=min(max(y,99),111)
        if (x-148.5)**2+(y-yc)**2 > (6-ins)**2+1e-9: return False
    return True
def ov(a,b): return min(a[2],b[2])-max(a[0],b[0])>1e-6 and min(a[3],b[3])-max(a[1],b[1])>1e-6
def dist(a,b):
    dx=max(0,max(a[0],b[0])-min(a[2],b[2])); dy=max(0,max(a[1],b[1])-min(a[3],b[3])); return (dx*dx+dy*dy)**.5
CLS={"Q1":"SOT","U9":"SOT","U8":"SOT","C7":"0603","C32":"0603"}
def minsp(a,b):
    if "SOT" in (a,b): return 0.4 if a==b else 0.2
    return 0.18
spec=json.loads(sys.argv[1]); fixed_extra=sys.argv[2].split(",") if len(sys.argv)>2 and sys.argv[2] else []
movable=[s[0] for s in spec]
U1L=lands_of("U1")
obst=[(r,cy_of(r),[tuple(p[:4]) for p in F[r]["pads"]]) for r in F if r not in movable]
def valid_fixed(ref,l,c):
    if not inside(l,0.3): return False
    for (o,oc,ops) in obst:
        if ov(c,oc): return False
        for p in ops:
            if dist(l,p)<0.03: return False
    if CLS.get(ref) and dist(l,U1L)<1.0: return False
    return True
C={}
for ref,ax,ay,rots,R in spec:
    lt,ct=tmpl(ref); out=[]
    for r in rots:
        L=rot(lt,r); Cc=rot(ct,r)
        for x in np.arange(ax-R,ax+R+1e-6,0.1):
            for y in np.arange(ay-R,ay+R+1e-6,0.1):
                l=(x+L[0],y+L[1],x+L[2],y+L[3]); c=(x+Cc[0],y+Cc[1],x+Cc[2],y+Cc[3])
                if valid_fixed(ref,l,c): out.append(((x-ax)**2+(y-ay)**2,round(x,2),round(y,2),r,l,c))
    out.sort(); C[ref]=out; print(ref,len(out),file=sys.stderr)
order=movable if "--keep" in sys.argv else sorted(movable,key=lambda r:len(C[r]))
placed={}; t0=time.time(); best=[0,None]
def compat(ref,l,c):
    for pr,(pl,pc,_) in placed.items():
        if ov(c,pc): return False
        if dist(l,pl)<0.03: return False
        a,b=CLS.get(ref),CLS.get(pr)
        if a and b and dist(l,pl)<minsp(a,b): return False
    return True
def solve(i):
    if time.time()-t0>float(sys.argv[3] if len(sys.argv)>3 else 120): return False
    if i>best[0]: best[0]=i; best[1]={k:v[2] for k,v in placed.items()}
    if i==len(order): return True
    ref=order[i]
    tried=[]
    for d,x,y,r,l,c in C[ref]:
        if any(abs(x-tx)<0.6 and abs(y-ty)<0.6 and r==tr for tx,ty,tr in tried): continue
        if compat(ref,l,c):
            tried.append((x,y,r)); placed[ref]=(l,c,(x,y,r))
            if solve(i+1): return True
            del placed[ref]
            if len(tried)>=6: break
    return False
ok=solve(0)
print(ok, json.dumps({k:v[2] for k,v in placed.items()} if ok else best))
