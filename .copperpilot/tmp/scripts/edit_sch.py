import sys, copy, uuid
sys.path.insert(0,".copperpilot/tmp/scripts")
from sx import *
U=lambda: str(uuid.uuid4())
def setprop(s,k,v):
    for p in children(s,"property"):
        if p[1]==k: p[2]=v; return p
    # add hidden prop cloned from Footprint
    fp=[p for p in children(s,"property") if p[1]=="Footprint"][0]
    np_=copy.deepcopy(fp); np_[1]=k; np_[2]=v; s.append(np_); return np_
def sym_by_ref(n,r):
    for s in children(n,"symbol"):
        if prop(s,"Reference")==r: return s
def remove(n,pred):
    n[:]=[c for c in n if not (isinstance(c,list) and pred(c))]
def pts(w): return [(float(p[1]),float(p[2])) for p in child(w,"pts")[1:]]
def wire(x1,y1,x2,y2):
    return [S("wire"),[S("pts"),[S("xy"),S(f"{x1:g}"),S(f"{y1:g}")],[S("xy"),S(f"{x2:g}"),S(f"{y2:g}")]],[S("stroke"),[S("width"),S("0")],[S("type"),S("default")]],[S("uuid"),U()]]
def junction(x,y):
    return [S("junction"),[S("at"),S(f"{x:g}"),S(f"{y:g}")],[S("diameter"),S("0")],[S("color"),S("0"),S("0"),S("0"),S("0")],[S("uuid"),U()]]
def text(s,x,y,size=1.27,bold=False):
    font=[S("font"),[S("size"),S(f"{size:g}"),S(f"{size:g}")]]
    if bold: font.append([S("bold"),S("yes")])
    return [S("text"),s,[S("exclude_from_sim"),S("no")],[S("at"),S(f"{x:g}"),S(f"{y:g}"),S("0")],[S("effects"),font,[S("justify"),S("left"),S("bottom")]],[S("uuid"),U()]]
def rename_vled(n):
    # lib_symbols
    ls=child(n,"lib_symbols")
    if ls:
        for s in children(ls,"symbol"):
            if s[1]=="power_custom:+3V6_VLED":
                s[1]="power_custom:+4V7_VLED"
                for sub in children(s,"symbol"): sub[1]=sub[1].replace("+3V6_VLED","+4V7_VLED")
                for p in children(s,"property"):
                    if p[1]=="Value": p[2]="+4V7_VLED"
                    if p[1]=="Description": p[2]=p[2].replace("3V6","4V7").replace("3.6","4.65")
    for s in children(n,"symbol"):
        if child(s,"lib_id")[1]=="power_custom:+3V6_VLED":
            child(s,"lib_id")[1]="power_custom:+4V7_VLED"; setprop(s,"Value","+4V7_VLED")
    for kind in ("hierarchical_label","label","global_label"):
        for l in children(n,kind):
            if l[1]=="+3V6_VLED": l[1]="+4V7_VLED"
    for sh in children(n,"sheet"):
        for p in children(sh,"pin"):
            if p[1]=="+3V6_VLED": p[1]="+4V7_VLED"

# ---------- power sheet
P="hardware/power.kicad_sch"; n=load(P)
rename_vled(n)
# U7
u7=sym_by_ref(n,"U7"); setprop(u7,"Value","TPS61099DRVR"); setprop(u7,"LCSC","C2842395"); setprop(u7,"MPN","TPS61099DRVR")
setprop(u7,"Datasheet","https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2302220830_Texas-Instruments-TPS61099DRVR_C2842395.pdf")
# U8
u8=sym_by_ref(n,"U8"); setprop(u8,"Value","MCP73832T-2ACI/OT"); setprop(u8,"LCSC","C38066"); setprop(u8,"MPN","MCP73832T-2ACI/OT")
setprop(u8,"Datasheet","https://www.lcsc.com/datasheet/lcsc_datasheet_2304140030_Microchip-Tech-MCP73832T-2ACI-OT_C38066.pdf")
# inductors
for r in ("L1","L2"):
    s=sym_by_ref(n,r); setprop(s,"Footprint","lcsc:L0806"); setprop(s,"LCSC","C337891"); setprop(s,"MPN","DFE201610E-2R2M=P2"); setprop(s,"Value","2.2uH")
    setprop(s,"Datasheet","https://www.lcsc.com/datasheet/lcsc_datasheet_2304140030_Murata-Electronics-DFE201610E-2R2M-P2_C337891.pdf")
# caps
for r in ("C7","C32"):
    s=sym_by_ref(n,r); setprop(s,"Value","22uF"); setprop(s,"Footprint","Capacitor_SMD:C_0603_1608Metric"); setprop(s,"LCSC","C84419"); setprop(s,"MPN","GRM188R61A226ME15D")
# remove C33, its GND, and junction at 290.83,168.91
c33=sym_by_ref(n,"C33"); pw514=sym_by_ref(n,"#PWR514"); pw325=sym_by_ref(n,"#PWR325")
remove(n,lambda c: c is c33 or c is pw514 or c is pw325)
remove(n,lambda c: c[0]==S("junction") and (float(child(c,"at")[1]),float(child(c,"at")[2]))==(290.83,168.91))
# FB wires to GND removal: (254,161.29)-(256.54,161.29) and (256.54,161.29)-(256.54,163.83)
remove(n,lambda c: c[0]==S("wire") and set(pts(c)) in ({(254.0,161.29),(256.54,161.29)},{(256.54,161.29),(256.54,163.83)}))
# new FB wiring: pin3 (254,161.29) -> (256.54,161.29) -> (256.54,176.53) -> (266.7,176.53)
for w in [wire(254,161.29,256.54,161.29),wire(256.54,161.29,256.54,176.53),wire(256.54,176.53,266.7,176.53)]: n.append(w)
r7=sym_by_ref(n,"R7")
def newR(ref,val,x,y,lcsc,mpn):
    s=copy.deepcopy(r7); child(s,"at")[1:3]=[S(f"{x:g}"),S(f"{y:g}")]; child(s,"uuid")[1]=U()
    for p in children(s,"pin"): child(p,"uuid")[1]=U()
    setprop(s,"Reference",ref); setprop(s,"Value",val); setprop(s,"LCSC",lcsc); setprop(s,"MPN",mpn)
    for p in children(s,"property"):
        if p[1]=="Reference": child(p,"at")[1:3]=[S(f"{x+2.54:g}"),S(f"{y:g}")]
        elif p[1]=="Value": child(p,"at")[1:3]=[S(f"{x+2.54:g}"),S(f"{y+2.54:g}")]
        else: child(p,"at")[1:3]=[S(f"{x:g}"),S(f"{y:g}")]
    for path in walk(s,"path"): child(path,"reference")[1]=ref
    return s
n.append(newR("R18","909k",266.7,172.72,"C25799","0402WGF9093TCE"))   # pins 168.91 / 176.53
n.append(newR("R19","249k",266.7,180.34,"C11425","0402WGF2493TCE"))   # pins 176.53 / 184.15
n.append(junction(266.7,168.91)); n.append(junction(266.7,176.53))
g=copy.deepcopy(pw514); child(g,"at")[1:3]=[S("266.7"),S("184.15")]; child(g,"uuid")[1]=U()
for p in children(g,"pin"): child(p,"uuid")[1]=U()
setprop(g,"Reference","#PWR515")
for p in children(g,"property"): child(p,"at")[1:3]=[S("266.7"),S("187.96") if p[1]=="Value" else S("184.15")]
for path in walk(g,"path"): child(path,"reference")[1]="#PWR515"
n.append(g)
# texts
for t in children(n,"text"):
    if t[1].startswith("4. 3.6V VLED BOOST"): t[1]="4. 4.65V VLED BOOST (+4V7_VLED)"
    elif t[1].startswith("U7 FB (pin 3) to GND"):
        t[1]=("U7 TPS61099 (adjustable, VREF 1.00 V): R18 VOUT-FB, R19 FB-GND\n"
              "VOUT = 1.00 V x (1 + 909k/249k) = 4.65 V nom (4.49-4.86 V worst case)\n"
              "inside MAX30101 VLED+ 3.1-5.0 V; green LED keeps driver headroom.\n"
              "Divider ~4 uA, only while VLED_EN high (U7 disconnects VOUT in shutdown).")
    elif t[1].startswith("TPS610995 COUT"):
        t[1]=("TPS61099 COUT: C7+C32 = 2x 22 uF/10 V X5R 0603 = 44 uF nominal, ~16-20 uF effective at 4.65 V\n"
              "(SLVSD88 8.2.2.5: >=20 uF nominal with 2.2 uH, >=10 uF effective, <=100 uF). L2 = DFE201610E 2.2 uH, Isat 2.4 A.")
# U8 STAT note + chain label + L1 note
n.append(text("U8 = MCP73832: STAT is OPEN-DRAIN (low = charging,\nHi-Z = done / no input). R3 10k pulls it to +1V8,\nso CHG_STAT_N never exceeds the nRF52832 GPIO rail.",165.1,116.84))
n.append(text("ESD (D1) -> PPTC (F1) -> RPP (Q2)",60.96,60.96))
# F1 -> Device:Polyfuse
dev=parse(open("/usr/share/kicad/symbols/Device.kicad_sym").read())
poly=[s for s in children(dev,"symbol") if s[1]=="Polyfuse"][0]; poly=copy.deepcopy(poly); poly[1]="Device:Polyfuse"
ls=child(n,"lib_symbols")
if not any(s[1]=="Device:Polyfuse" for s in children(ls,"symbol")): ls.append(poly)
f1=sym_by_ref(n,"F1"); child(f1,"lib_id")[1]="Device:Polyfuse"
child(f1,"at")[1:4]=[S("73.66"),S("64.77"),S("90")]
for p in children(f1,"property"):
    if p[1]=="Reference": child(p,"at")[1:4]=[S("73.66"),S("61.976"),S("0")]
    if p[1]=="Value": child(p,"at")[1:4]=[S("73.66"),S("67.818"),S("0")]
n.append(wire(64.77,64.77,69.85,64.77)); n.append(wire(77.47,64.77,82.55,64.77))
save(n,P)

# ---------- other sheets
for path in ("hardware/sensors_storage.kicad_sch","hardware/optical-wellness-pod.kicad_sch"):
    m=load(path); rename_vled(m); save(m,path)
# RF note
Q="hardware/mcu_rf.kicad_sch"; m=load(Q)
xs={prop(s,"Reference"):(float(child(s,"at")[1]),float(child(s,"at")[2])) for s in children(m,"symbol")}
print({k:xs[k] for k in ("C21","L3","C22","ANT1")})
save(m,Q)
