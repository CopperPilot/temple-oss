import pcbnew, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
b = pcbnew.LoadBoard(sys.argv[1]); side = sys.argv[2]; out=sys.argv[3]
mm = pcbnew.ToMM
fig, ax = plt.subplots(figsize=(7,13))
# outline
for d in b.GetDrawings():
    if d.GetLayer()==pcbnew.Edge_Cuts:
        sh = d.GetShape()
        if sh==pcbnew.SHAPE_T_SEGMENT:
            ax.plot([mm(d.GetStart().x),mm(d.GetEnd().x)],[mm(d.GetStart().y),mm(d.GetEnd().y)],'k-')
        elif sh==pcbnew.SHAPE_T_ARC:
            pts=[d.GetArcMid(), d.GetStart(), d.GetEnd()]
            for p in pts: ax.plot(mm(p.x),mm(p.y),'k.')
            import numpy as np
            c=d.GetCenter(); r=mm(d.GetRadius())
            a0=d.GetArcAngleStart().AsDegrees(); a1=a0+d.GetArcAngle().AsDegrees()
            t=np.radians(np.linspace(a0,a1,40)); ax.plot(mm(c.x)+r*np.cos(t), mm(c.y)+r*np.sin(t),'k-')
for f in b.GetFootprints():
    fl = f.IsFlipped()
    if (side=="B") != fl: continue
    cy = f.GetCourtyard(pcbnew.B_CrtYd if fl else pcbnew.F_CrtYd)
    bb = cy.BBox() if cy.OutlineCount() else None
    pb=None
    for p in f.Pads():
        pbb=p.GetBoundingBox()
        pb = pbb if pb is None else (pb.Merge(pbb) or pb)
        ax.add_patch(Rectangle((mm(pbb.GetLeft()),mm(pbb.GetTop())),mm(pbb.GetWidth()),mm(pbb.GetHeight()),fc='orange',alpha=.5))
    if bb: ax.add_patch(Rectangle((mm(bb.GetLeft()),mm(bb.GetTop())),mm(bb.GetWidth()),mm(bb.GetHeight()),fill=False,ec='b'))
    p=f.GetPosition(); ax.text(mm(p.x),mm(p.y),f.GetReference(),fontsize=8,ha='center',color='r')
for t in b.GetTracks():
    if t.GetLayer()==(pcbnew.B_Cu if side=="B" else pcbnew.F_Cu) or t.Type()==pcbnew.PCB_VIA_T:
        if t.Type()==pcbnew.PCB_VIA_T:
            ax.plot(mm(t.GetPosition().x),mm(t.GetPosition().y),'g.',ms=4)
        else:
            ax.plot([mm(t.GetStart().x),mm(t.GetEnd().x)],[mm(t.GetStart().y),mm(t.GetEnd().y)],'g-',lw=1,alpha=.6)
ax.set_xlim(142.3,154.7); ax.set_ylim(117.2,92.8); ax.set_aspect('equal'); ax.grid(True,lw=.3)
ax.set_xticks([142.5+i*0.5 for i in range(25)]); ax.tick_params(labelsize=5)
ax.set_yticks([93+i*0.5 for i in range(49)])
plt.savefig(out,dpi=110,bbox_inches='tight')
