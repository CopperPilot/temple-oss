import pcbnew, sys, math
sys.path.insert(0,".copperpilot/tmp/scripts"); from fpsync import *
PCB="hardware/optical-wellness-pod.kicad_pcb"; PRJ="hardware"
b=pcbnew.LoadBoard(PCB)
mm=pcbnew.FromMM; tomm=pcbnew.ToMM
FP=lambda r:[f for f in b.GetFootprints() if f.GetReference()==r][0]
SHEET="/22222222-1111-4000-8000-000000000001"
# 1. net rename
old=b.FindNet("+3V6_VLED"); new=pcbnew.NETINFO_ITEM(b,"+4V7_VLED"); b.Add(new)
for p in b.GetPads():
    if p.GetNetCode()==old.GetNetCode(): p.SetNet(new)
for t in b.GetTracks():
    if t.GetNetCode()==old.GetNetCode(): t.SetNet(new)
for z in b.Zones():
    if z.GetNetCode()==old.GetNetCode(): z.SetNet(new)
fbn=pcbnew.NETINFO_ITEM(b,"Net-(U7-FB)"); b.Add(fbn)
gnd=b.FindNet("GND")
# record old pad areas of parts that change (for stub removal)
CHG=["Q1","U8","Q2","L2","U7","C7","U9","L1","C32","F1","C33"]
oldpads=[]
for r in CHG:
    for p in FP(r).Pads(): oldpads.append((p.GetBoundingBox(), p.GetLayerSet()))
# U7 FB pad -> FB net
for p in FP("U7").Pads():
    if p.GetNumber()=="3": p.SetNet(fbn)
# 2. remove C33
b.Remove(FP("C33"))
# 3. footprint swaps
def swap(ref, fpid, fields):
    o=FP(ref); n=replace(b,o,fpid,PRJ,keep_text=True)
    for k,v in fields.items():
        if k=="Value": n.SetValue(v)
        else:
            f=n.GetField(k) if n.HasField(k) else None
            if f is None:
                f=pcbnew.PCB_FIELD(n, len(n.GetFields()), k); f.SetVisible(False); f.SetLayer(n.Value().GetLayer()); n.Add(f)
            f.SetText(v)
    return n
for r in ("L1","L2"):
    swap(r,"lcsc:L0806",{"Value":"2.2uH","LCSC":"C337891","MPN":"DFE201610E-2R2M=P2","Datasheet":"https://www.lcsc.com/datasheet/lcsc_datasheet_2304140030_Murata-Electronics-DFE201610E-2R2M-P2_C337891.pdf"})
for r in ("C7","C32"):
    c=swap(r,"Capacitor_SMD:C_0603_1608Metric",{"Value":"22uF","LCSC":"C84419","MPN":"GRM188R61A226ME15D"})
    c.Flip(c.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)
u7=FP("U7"); u7.SetValue("TPS61099DRVR"); u7.GetField("LCSC").SetText("C2842395")
if u7.HasField("MPN"): u7.GetField("MPN").SetText("TPS61099DRVR")
u8=FP("U8"); u8.SetValue("MCP73832T-2ACI/OT"); u8.GetField("LCSC").SetText("C38066")
if u8.HasField("MPN"): u8.GetField("MPN").SetText("MCP73832T-2ACI/OT")
# 4. add R18/R19 (clone R7 footprint)
r7=FP("R7")
def addR(ref,uuid,val,lcsc,mpn,x,y,rot,nets):
    n=load_lib_fp("Resistor_SMD:R_0402_1005Metric",PRJ); n.SetFPID(pcbnew.LIB_ID("Resistor_SMD","R_0402_1005Metric"))
    b.Add(n); n.SetPosition(pcbnew.VECTOR2I(mm(x),mm(y))); n.SetOrientationDegrees(rot)
    n.SetPath(pcbnew.KIID_PATH(SHEET+"/"+uuid)); n.SetReference(ref); n.SetValue(val)
    for nm in ("Reference","Value"):
        of=r7.GetField(nm); nf=n.GetField(nm); nf.SetLayer(of.GetLayer())
        nf.SetTextSize(of.GetTextSize()); nf.SetTextThickness(of.GetTextThickness())
    for k,v in (("LCSC",lcsc),("MPN",mpn)):
        f=pcbnew.PCB_FIELD(n,len(n.GetFields()),k); f.SetText(v); f.SetVisible(False); f.SetLayer(pcbnew.F_Fab); n.Add(f)
    for p in n.Pads(): p.SetNet(nets[p.GetNumber()])
    return n
addR("R18","bbadec12-9b93-4166-a5b3-11b676a6ea27","909k","C25799","0402WGF9093TCE",153.5,104.8,-90,{"1":new,"2":fbn})
addR("R19","0264d011-12f9-437c-8f7e-8e96d2a9d2ea","249k","C11425","0402WGF2493TCE",153.5,110.62,-90,{"1":fbn,"2":gnd})
# 5. library sync of every other footprint
done={"L1","L2","C7","C32","R18","R19"}
for f in list(b.GetFootprints()):
    if f.GetReference() in done: continue
    fid=f.GetFPIDAsString()
    if f.GetReference()=="BT1": fid="project:BatteryTabs_SMD_2x1.4mm_P2.54mm"
    replace(b,f,fid,PRJ,keep_text=True)
# 6. placement
def best(fp, cands, skip=("GND","+1V8")):
    bestv=None
    for (x,y,a) in cands:
        fp.SetPosition(pcbnew.VECTOR2I(mm(x),mm(y))); fp.SetOrientationDegrees(a)
        s=0
        for p in fp.Pads():
            if p.GetNetname() in skip or not p.GetNetname(): continue
            ds=[ (p.GetPosition()-q.GetPosition()).EuclideanNorm() for q in b.GetPads() if q.GetNetCode()==p.GetNetCode() and q.GetParentFootprint().GetReference()!=fp.GetReference()]
            if ds: s+=min(ds)
        if bestv is None or s<bestv[0]: bestv=(s,x,y,a)
    fp.SetPosition(pcbnew.VECTOR2I(mm(bestv[1]),mm(bestv[2]))); fp.SetOrientationDegrees(bestv[3]); return bestv
f1=FP("F1"); f1.Flip(f1.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)  # to F.Cu
plan=[("Q1",151.85,98.6,(0,180)),("U8",146.95,95.7,(0,180)),("Q2",150.9,95.35,(0,)),("U9",152.85,110.5,(0,180)),
      ("U7",152.8,104.45,(0,180)),("L2",152.8,101.75,(90,270)),("C7",152.8,107.0,(90,270)),("L1",149.25,113.2,(0,180)),
      ("C32",152.4,113.0,(0,180)),("F1",143.3,110.1,(90,270))]
for r,x,y,angs in plan:
    v=best(FP(r),[(x,y,a) for a in angs]); print(r,v)
b.Save(PCB)
import json; json.dump([[bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom()] for bb,_ in oldpads],open(".copperpilot/tmp/oldpads.json","w"))
