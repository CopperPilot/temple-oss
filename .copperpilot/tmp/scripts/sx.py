import sys
sys.path.insert(0, "/tmp/rea/rea-hardware/src")
from rea_hardware.sexpr import parse, Sym, load, head, children, child, walk, prop

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t") + '"'

def dumps(n, ind=0):
    if isinstance(n, Sym):
        return str(n)
    if isinstance(n, str):
        return q(n)
    if isinstance(n, (int, float)):
        return Sym(repr(n))
    # list
    simple = all(not isinstance(c, list) for c in n)
    if simple:
        return "(" + " ".join(dumps(c) for c in n) + ")"
    parts = []
    out = "(" + dumps(n[0]) if n else "("
    for c in n[1:]:
        if isinstance(c, list):
            out += "\n" + "  " * (ind + 1) + dumps(c, ind + 1)
        else:
            out += " " + dumps(c)
    return out + "\n" + "  " * ind + ")"

def save(node, path):
    txt = dumps(node) + "\n"
    assert parse(txt) == node
    open(path, "w").write(txt)

def S(x):
    return Sym(x)
