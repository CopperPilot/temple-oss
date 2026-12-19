# Small multi-layer grid A* router for remaining opens. Uses pcbnew (system python).
# usage: gridroute.py board.kicad_pcb drc.json [netfilter,...]
import sys, json, heapq, math
import numpy as np
import pcbnew
from shapely.geometry import Polygon, Point, LineString, MultiPolygon
from shapely.ops import unary_union
from shapely import contains_xy, prepare

P = sys.argv[1]; D = json.load(open(sys.argv[2]))
only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 and sys.argv[3] else None
b = pcbnew.LoadBoard(P); T = pcbnew.ToMM; mm = pcbnew.FromMM
LAYERS = ["F.Cu", "In3.Cu", "In4.Cu", "B.Cu"]
LID = {n: b.GetLayerID(n) for n in ["F.Cu", "In1.Cu", "In2.Cu", "In3.Cu", "In4.Cu", "B.Cu"]}
G = 0.05
TW = 0.09; CL = 0.09; VD = 0.25; VDR = 0.15
TRK_R = TW / 2 + CL + 0.012   # centerline keep-off from foreign copper
VIA_R = VD / 2 + CL + 0.012
VIA_HOLE = 0.36               # via centre to other via centre (hole-to-hole + clearance)
EDGE = 0.3

def poly_of_shape(sp):
    out = []
    for i in range(sp.OutlineCount()):
        o = sp.Outline(i)
        pts = [(T(o.CPoint(j).x), T(o.CPoint(j).y)) for j in range(o.PointCount())]
        if len(pts) >= 3: out.append(Polygon(pts).buffer(0))
    return unary_union(out) if out else None

def item_geom(it, lname):
    lid = LID[lname]
    if not it.IsOnLayer(lid): return None
    sp = pcbnew.SHAPE_POLY_SET()
    it.TransformShapeToPolygon(sp, lid, 0, mm(0.005), pcbnew.ERROR_INSIDE)
    return poly_of_shape(sp)

# board outline
edge = pcbnew.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(edge, True)
outline = poly_of_shape(edge)
inner_ok = outline.buffer(-(EDGE + TW / 2 + 0.01))
inner_ok_via = outline.buffer(-(EDGE + VD / 2 + 0.01))
ras = []
for z in b.Zones():
    if z.GetIsRuleArea() and z.GetDoNotAllowTracks():
        ras.append((set(b.GetLayerName(l) for l in z.GetLayerSet().Seq()), poly_of_shape(z.Outline())))

x0, y0, x1, y1 = outline.bounds
xs = np.arange(x0, x1 + G, G); ys = np.arange(y0, y1 + G, G)
NX, NY = len(xs), len(ys)
XX, YY = np.meshgrid(xs, ys, indexing="ij")

def collect():
    per = {l: [] for l in LID}   # (netcode, geom)
    vias = []
    for f in b.GetFootprints():
        for p in f.Pads():
            for l in LID:
                g = item_geom(p, l)
                if g is not None and not g.is_empty: per[l].append((p.GetNetCode(), g))
            if p.GetDrillSize().x > 0:
                vias.append((p.GetNetCode(), T(p.GetPosition().x), T(p.GetPosition().y)))
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T:
            vias.append((t.GetNetCode(), T(t.GetPosition().x), T(t.GetPosition().y)))
        for l in LID:
            if t.IsOnLayer(LID[l]):
                g = item_geom(t, l)
                if g is not None and not g.is_empty: per[l].append((t.GetNetCode(), g))
    return per, vias

def masks(per, vias, net):
    trk = {}; own = {}
    via_block = np.zeros((NX, NY), bool)
    for l in LID:
        foreign = unary_union([g for n, g in per[l] if n != net]) if per[l] else None
        m = np.zeros((NX, NY), bool)
        if foreign is not None and not foreign.is_empty:
            fb = foreign.buffer(TRK_R); prepare(fb); m |= contains_xy(fb, XX, YY)
            fv = foreign.buffer(VIA_R); prepare(fv); via_block |= contains_xy(fv, XX, YY)
        ow = unary_union([g for n, g in per[l] if n == net]) if per[l] else None
        own[l] = ow
        if l in LAYERS:
            ok = inner_ok
            for lays, pol in ras:
                if l in lays: ok = ok.difference(pol.buffer(TW / 2 + 0.01))
            prepare(ok); m |= ~contains_xy(ok, XX, YY)
            trk[l] = m
    okv = inner_ok_via
    for lays, pol in ras: okv = okv.difference(pol.buffer(VD / 2 + 0.01))
    prepare(okv); via_block |= ~contains_xy(okv, XX, YY)
    for n, x, y in vias:
        if n != net:
            via_block |= (XX - x) ** 2 + (YY - y) ** 2 < VIA_HOLE ** 2
    return trk, via_block, own

def cells_in(geom):
    g = geom.buffer(-0.01) if geom.area > 0.01 else geom
    prepare(g)
    return np.argwhere(contains_xy(g, XX, YY))

def astar(trk, vblk, starts, goals):
    # starts/goals: list of (li, i, j)
    goalset = set(goals)
    gi = np.array([g[1] for g in goals]); gj = np.array([g[2] for g in goals])
    def h(i, j):
        return np.min(np.hypot(gi - i, gj - j)) * 0.95
    import itertools
    cnt = itertools.count()
    dist = {}; prev = {}; pq = []
    for s in starts:
        dist[s] = 0; heapq.heappush(pq, (h(s[1], s[2]), next(cnt), s))
    dirs = [(1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)]
    VIAC = 12.0
    seen = 0
    while pq:
        f, _, s = heapq.heappop(pq)
        if s in goalset:
            path = [s]
            while s in prev: s = prev[s]; path.append(s)
            return path[::-1]
        seen += 1
        if seen > 2500000: return None
        li, i, j = s; d = dist[s]
        nb = []
        for di, dj, c in dirs:
            ni, nj = i + di, j + dj
            if 0 <= ni < NX and 0 <= nj < NY and not trk[LAYERS[li]][ni, nj]:
                if di and dj and (trk[LAYERS[li]][i + di, j] or trk[LAYERS[li]][i, j + dj]): continue
                nb.append(((li, ni, nj), c + (0.3 if (LAYERS[li] in ("F.Cu", "B.Cu")) else 0)))
        if not vblk[i, j]:
            for lj in range(len(LAYERS)):
                if lj != li and not trk[LAYERS[lj]][i, j]: nb.append(((lj, i, j), VIAC))
        for n, c in nb:
            nd = d + c
            if nd < dist.get(n, 1e18):
                dist[n] = nd; prev[n] = s
                heapq.heappush(pq, (nd + h(n[1], n[2]), next(cnt), n))
    return None

def endpoints(uuid, net, trk, own):
    # cells of the item + any own-net copper connected? just item itself
    it = None
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.m_Uuid.AsString() == uuid: it = p
    if it is None:
        for t in b.GetTracks():
            if t.m_Uuid.AsString() == uuid: it = t
    if it is None:
        for z in b.Zones():
            if z.m_Uuid.AsString() == uuid: it = z
    res = []
    if it is None: return res
    for li, l in enumerate(LAYERS):
        if isinstance(it, pcbnew.ZONE):
            if not it.IsOnLayer(LID[l]): continue
            g = poly_of_shape(it.GetFilledPolysList(LID[l]))
        else:
            g = item_geom(it, l)
        if g is None or g.is_empty: continue
        for i, j in cells_in(g):
            if not trk[l][i, j] or True: res.append((li, int(i), int(j)))
    return res

def add_path(path, net):
    nc = b.FindNet(net) if isinstance(net, str) else None
    netinfo = b.GetNetInfo().GetNetItem(net)
    pts = [(LAYERS[li], float(xs[i]), float(ys[j])) for li, i, j in path]
    added = 0
    # segments: compress collinear
    k = 0
    while k < len(pts) - 1:
        l, x, y = pts[k]; ln, xn, yn = pts[k + 1]
        if ln != l:
            v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y))); v.SetWidth(mm(VD)); v.SetDrill(mm(VDR))
            v.SetNet(netinfo); b.Add(v); added += 1; k += 1; continue
        d = (round((xn - x) / G), round((yn - y) / G)); m = k + 1
        while m < len(pts) - 1 and pts[m + 1][0] == l and (round((pts[m + 1][1] - pts[m][1]) / G), round((pts[m + 1][2] - pts[m][2]) / G)) == d: m += 1
        t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(mm(x), mm(y))); t.SetEnd(pcbnew.VECTOR2I(mm(pts[m][1]), mm(pts[m][2])))
        t.SetWidth(mm(TW)); t.SetLayer(LID[l]); t.SetNet(netinfo); b.Add(t); added += 1
        k = m
    return added

done = set()
for u in D["unconnected_items"]:
    its = u["items"]
    netname = its[0]["description"].split("[")[1].split("]")[0]
    if only and netname.split("/")[-1] not in only and netname not in only: continue
    if any("Zone" in i["description"] for i in its): continue
    net = b.FindNet(netname).GetNetCode()
    per, vias = collect()
    trk, vblk, own = masks(per, vias, net)
    A = endpoints(its[0]["uuid"], net, trk, own); B = endpoints(its[1]["uuid"], net, trk, own)
    if not A or not B: print("no endpoints", netname); continue
    path = astar(trk, vblk, A, B)
    if path is None: print("FAIL", netname, [i["description"][:40] for i in its]); continue
    n = add_path(path, net)
    print("routed", netname, "len", len(path), "items", n, "vias", sum(1 for a, c in zip(path, path[1:]) if a[0] != c[0]))
b.Save(P)
