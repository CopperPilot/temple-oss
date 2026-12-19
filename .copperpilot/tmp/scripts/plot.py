import json, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
D=json.load(open(sys.argv[1])); side=sys.argv[2]; out=sys.argv[3]
lay={"B":"B.Cu","F":"F.Cu"}[side]
fig,ax=plt.subplots(figsize=(8,15))
for e in D["edge"]:
    if e[0]=="seg": ax.plot([e[1],e[3]],[e[2],e[4]],'k-')
    else:
        t=np.radians(np.linspace(e[4],e[4]+e[5],50)); ax.plot(e[1]+e[3]*np.cos(t),e[2]+e[3]*np.sin(t),'k-')
for t in D["tracks"]:
    if t[0]==lay: ax.plot([t[1],t[3]],[t[2],t[4]],'-',color='g',lw=max(.5,t[5]*30),alpha=.5)
for v in D["vias"]:
    ax.add_patch(plt.Circle((v[0],v[1]),v[2]/2,color='purple',alpha=.6))
for f in D["fps"]:
    if f["side"]!=side: continue
    for p in f["pads"]: ax.add_patch(Rectangle((p[0],p[1]),p[2]-p[0],p[3]-p[1],fc='orange',alpha=.6))
    c=f["cy"]
    if c: ax.add_patch(Rectangle((c[0],c[1]),c[2]-c[0],c[3]-c[1],fill=False,ec='b'))
    ax.text(f["x"],f["y"],f["ref"],fontsize=9,ha='center',va='center',color='r',weight='bold')
ax.set_xlim(142.3,154.7); ax.set_ylim(117.2,92.8); ax.set_aspect('equal')
ax.set_xticks(np.arange(142.5,154.6,0.5)); ax.set_yticks(np.arange(93,117.1,0.5)); ax.tick_params(labelsize=5); ax.grid(True,lw=.3)
ax.set_title(side+" side (not mirrored)")
plt.savefig(out,dpi=100,bbox_inches='tight')
