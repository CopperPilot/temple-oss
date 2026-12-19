import json, sys, numpy as np
D=json.load(open(".copperpilot/tmp/board.json")); side=sys.argv[1]
movable=set(sys.argv[2].split(",")) if len(sys.argv)>2 else set()
res=0.05; x0,y0=142.5,93.0; W,H=int(12/res),int(24/res)
occ=np.zeros((H,W),bool)
xs=x0+(np.arange(W)+.5)*res; ys=y0+(np.arange(H)+.5)*res
X,Y=np.meshgrid(xs,ys)
# outline: stadium centre x 148.5, semicircles centres y 99 and 111 radius 6 ; inset 0.3
def inside(x,y,ins):
    yc=np.clip(y,99,111); return (x-148.5)**2+(y-yc)**2 <= (6-ins)**2
occ |= ~inside(X,Y,0.3)
for f in D["fps"]:
    if f["side"]!=side or f["ref"] in movable: continue
    rects=[p[:4] for p in f["pads"]]+([f["cy"]] if f["cy"] else [])
    for r in rects:
        occ |= (X>=r[0]-0.0)&(X<=r[2]+0.0)&(Y>=r[1])&(Y<=r[3])
# maximal empty rectangles approx: for each cell, largest WxH starting there for candidate sizes
def fits(w,h):
    from numpy.lib.stride_tricks import sliding_window_view
    nw,nh=int(np.ceil(w/res)),int(np.ceil(h/res))
    s=np.pad(np.cumsum(np.cumsum(occ,0),1),((1,0),(1,0)))
    tot=s[nh:,nw:]-s[:-nh,nw:]-s[nh:,:-nw]+s[:-nh,:-nw]
    yy,xx=np.nonzero(tot==0)
    return [(round(x0+x*res+w/2,2),round(y0+y*res+h/2,2)) for y,x in zip(yy,xx)]
for name,w,h in [("0402v",0.96,1.86),("0402h",1.86,0.96),("wson",2.3,2.9),("wsonh",2.9,2.3),("F1",2.6,1.0),("F1v",1.0,2.6)]:
    c=fits(w,h)
    # cluster
    cl=[]
    for p in c:
        if not any(abs(p[0]-q[0])<1 and abs(p[1]-q[1])<1 for q in cl): cl.append(p)
    print(name,len(c),cl[:15])
