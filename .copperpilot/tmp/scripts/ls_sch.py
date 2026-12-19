import sys; sys.path.insert(0, ".copperpilot/tmp/scripts")
from sx import *
n = load(sys.argv[1])
for s in children(n, "symbol"):
    at = child(s, "at")
    print(prop(s, "Reference"), prop(s, "Value"), child(s,"lib_id")[1], at[1:], prop(s,"Footprint"), prop(s,"LCSC"))
for t in children(n, "text"):
    print("TEXT", repr(t[1][:200]), child(t,"at")[1:])
for t in children(n, "label"):
    pass
