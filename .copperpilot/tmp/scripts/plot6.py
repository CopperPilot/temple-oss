import json, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
D=json.load(open(sys.argv[1])); out=sys.argv[2]
hl=set(sys.argv[3].split(",")) if len(sys.argv)>3 else set()
x0,x1,y0,y1=[float(v) for v in (sys.argv[4].split(",") if len(sys.argv)>4 else "142.3,154.7,92.8,117.2".split(","))]
L=["F.Cu","In1.Cu","In2.Cu","In3.Cu","In4.Cu","B.Cu"]
fig,axs=plt.subplots(1,6,figsize=(36,16))
for ax,lay in zip(axs,L):
    for e in D["edge"]:
        if e[0]=="seg": ax.plot([e[1],e[3]],[e[2],e[4]],'k-')
        else:
            t=np.radians(np.linspace(e[4],e[4]+e[5],50)); ax.plot(e[1]+e[3]*np.cos(t),e[2]+e[3]*np.sin(t),'k-')
    side="F" if lay=="F.Cu" else ("B" if lay=="B.Cu" else None)
    for f in D["fps"]:
        if side and f["side"]!=side: continue
        for p in f["pads"]:
            if not side and p[3-0]-p[1]<0: pass
            if side: 
                ax.add_patch(Rectangle((p[0],p[1]),p[2]-p[0],p[3]-p[1],fc='red' if p[4].split('/')[-1] in hl else 'orange',alpha=.6))
                ax.text((p[0]+p[2])/2,(p[1]+p[3])/2,p[4].split('/')[-1][:6],fontsize=6,ha='center',va='center',clip_on=True)
        if side:
            c=f["cy"]
            if c: ax.add_patch(Rectangle((c[0],c[1]),c[2]-c[0],c[3]-c[1],fill=False,ec='b',lw=.5))
            ax.text(f["x"],f["y"]-0.3,f["ref"],fontsize=7,ha='center',va='center',color='b',weight='bold',clip_on=True)
    for t in D["tracks"]:
        if t[0]==lay:
            n=t[6].split('/')[-1]
            ax.plot([t[1],t[3]],[t[2],t[4]],'-',color='r' if n in hl else 'g',lw=max(.5,t[5]*40),alpha=.6)
            ax.text((t[1]+t[3])/2,(t[2]+t[4])/2,n[:6],fontsize=5,color='k',clip_on=True)
    for v in D["vias"]:
        ax.add_patch(plt.Circle((v[0],v[1]),v[2]/2,color='r' if v[3].split('/')[-1] in hl else 'purple',alpha=.6))
    ax.set_xlim(x0,x1); ax.set_ylim(y1,y0); ax.set_aspect('equal')
    ax.set_xticks(np.arange(round(x0*2)/2,x1,0.5)); ax.set_yticks(np.arange(round(y0*2)/2,y1,0.5)); ax.tick_params(labelsize=4); ax.grid(True,lw=.3)
    ax.set_title(lay)
plt.savefig(out,dpi=110,bbox_inches='tight')
