import sys; sys.path.insert(0, ".copperpilot/tmp/scripts")
from sx import *
n = load(sys.argv[1]); x0,y0,x1,y1 = map(float, sys.argv[2:6])
def inr(x,y): return x0<=x<=x1 and y0<=y<=y1
for w in children(n,"wire"):
    pts=[(float(p[1]),float(p[2])) for p in child(w,"pts")[1:]]
    if any(inr(*p) for p in pts): print("WIRE",pts)
for kind in ("label","global_label","hierarchical_label","junction","no_connect","text"):
    for l in children(n,kind):
        at=child(l,"at"); 
        if inr(float(at[1]),float(at[2])): print(kind, l[1] if kind not in("junction","no_connect") else "", at[1:])
