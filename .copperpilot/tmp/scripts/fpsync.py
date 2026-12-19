import pcbnew, sys, os
STOCK="/usr/share/kicad/footprints"
def libpath(lib, prj):
    if lib in ("lcsc","project"): return os.path.join(prj,lib+".pretty")
    return os.path.join(STOCK, lib+".pretty")
def load_lib_fp(fpid, prj):
    lib,name=fpid.split(":",1)
    return pcbnew.FootprintLoad(libpath(lib,prj), name)
def replace(board, old, fpid, prj, keep_text=True):
    new=load_lib_fp(fpid, prj)
    new.SetFPIDAsString(fpid) if hasattr(new,"SetFPIDAsString") else new.SetFPID(pcbnew.LIB_ID(*fpid.split(":",1)))
    new.SetParent(board)
    board.Add(new)
    if old.IsFlipped(): new.Flip(new.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)
    new.SetPosition(old.GetPosition()); new.SetOrientation(old.GetOrientation())
    new.SetPath(old.GetPath())
    new.SetReference(old.GetReference()); new.SetValue(old.GetValue())
    for f in old.GetFields():
        n=f.GetName()
        if n in ("Reference","Value","Footprint"): continue
        nf=new.GetField(n) if new.HasField(n) else None
        if nf is None:
            nf=pcbnew.PCB_FIELD(new, new.GetNextFieldOrdinal() if hasattr(new,'GetNextFieldOrdinal') else len(new.GetFields()), n)
            nf.SetLayer(f.GetLayer()); nf.SetVisible(False); new.Add(nf)
        nf.SetText(f.GetText())
    if keep_text:
        for nm in ("Reference","Value"):
            of=old.GetField(nm); nf=new.GetField(nm)
            nf.SetLayer(of.GetLayer()); nf.SetVisible(of.IsVisible()); nf.SetPosition(of.GetPosition()); nf.SetTextAngle(of.GetTextAngle())
            nf.SetTextSize(of.GetTextSize()); nf.SetTextThickness(of.GetTextThickness()); nf.SetMirrored(of.IsMirrored()); nf.SetKeepUpright(of.IsKeepUpright())
            nf.SetHorizJustify(of.GetHorizJustify()); nf.SetVertJustify(of.GetVertJustify())
    nets={p.GetNumber():p.GetNet() for p in old.Pads()}
    for p in new.Pads():
        if p.GetNumber() in nets: p.SetNet(nets[p.GetNumber()])
    new.SetLocked(old.IsLocked())
    board.Remove(old)
    return new
