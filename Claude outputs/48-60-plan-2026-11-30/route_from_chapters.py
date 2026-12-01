"""Build a route file for tooling/route_xp.py from the WRITTEN chapters 58 and up (30 Nov 2026, main session).
The block for chapters 42-57 is copied from the draft route file (route_r3.txt), which already describes written chapters.
Per chapter file: required = quests with a [QT] on a plain line, opt = quests with a [QT] only on [O] lines,
wants = the level-check line's "wants level N", zones = the zone ids of its [G] tags plus the instance ids below,
kill = the assumed kill XP of its dungeon run (the draft's figures; a conditional second visit counts nothing).
A quest handed in on lines of two chapters (a gated or "if still open" line written again later) is counted in the
later one; a quest the 42-57 block already lists is not counted again.
Optional third argument N:LEVEL (for example 68:54): a chapter line "dungeon runs" carrying the kill XP that brings him
to LEVEL is put in front of chapter N (his answer of 30 Nov: dungeon runs only), computed with the route tool's own
level arithmetic.
Usage: python route_from_chapters.py <repo root> <out file> [N:LEVEL]"""
import sys, os, re, glob
ROOT = sys.argv[1]; OUT = sys.argv[2]
sys.path.insert(0, os.path.join(ROOT, "tooling"))
import guidelib as gl
import route_xp as rx
NL = chr(10)
src = open(os.path.join(ROOT, "tooling", "tarcheck.py"), encoding="utf-8").read()
ZID = eval(src[src.index("ZID = ") + 6: src.index("import glob")])
KILL = {60: 20000, 62: 20000, 63: 35000, 69: 35000, 70: 25000, 72: 30000, 73: 30000, 74: 30000, 75: 25000, 76: 25000,
        77: 25000, 79: 30000, 81: 25000, 82: 30000}
INST = {60: [1477], 62: [16620], 63: [1584, 1585, 10074], 69: [1584, 1585, 10074], 70: [16554], 72: [1583, 10074],
        73: [2017], 74: [2017], 75: [2557, 10022, 10023, 10024, 10025, 10026], 76: [2557, 10022, 10023, 10024, 10025, 10026],
        77: [2557, 10022, 10023, 10024, 10025, 10026], 79: [2057], 80: [2057, 2017], 81: [16667], 82: [1583, 10074]}
draft = open(os.path.join(ROOT, "Claude outputs", "48-60-plan-2026-11-30", "route_r3.txt"), encoding="utf-8").read().split(NL)
cut = next(i for i, l in enumerate(draft) if l.startswith("== 58 "))
head = [l for l in draft[:cut] if not l.startswith("#")]
out = ["# Chapters 42-82 of the 30-60 guide as written: required quests per chapter, 30 Nov 2026.",
       "# Chapters 42-57: the block of the draft route. Chapters 58 and up: built from the chapter files' own tags by",
       "# 'Claude outputs/48-60-plan-2026-11-30/route_from_chapters.py' (plain [QT] = required, [O] [QT] = opt).",
       "# python tooling/route_xp.py --written <this file>"] + head
early = {int(x) for l in head if l and not l.startswith(("==", "start", "share"))
         for x in l.replace("opt:", " ").split() if x.isdigit()}
G = os.path.join(ROOT, "guide", "Guidelime_ForeverShaman")
unknown = set(); rows = []
for fn in sorted(glob.glob(os.path.join(G, "*.lua"))):
    m = re.match(r"(\d+)_", os.path.basename(fn))
    if not m or int(m.group(1)) < 58: continue
    n = int(m.group(1)); txt = gl.read(fn)
    req, opt, zones = [], [], []
    for ln, line in gl.steps(txt):
        o = gl.is_optional(line)
        for code, qid, _ in gl.quest_tags(line):
            if code == "QT": (opt if o else req).append(qid)
        for x, y, z in gl.gotos(line):
            zid = ZID.get(z.strip())
            if zid is None: unknown.add(z.strip())
            elif zid not in zones: zones.append(zid)
    req = list(dict.fromkeys(req)); opt = [q for q in dict.fromkeys(opt) if q not in req]
    w = re.search(r"wants level (\d+)", txt)
    title = re.search(r"\[N ([^\]]+)\]", txt).group(1)
    hdr = "== %d %s | wants %s" % (n, title, w.group(1) if w else "?")
    if n in KILL: hdr += " | kill %d" % KILL[n]
    hdr += " | zones " + " ".join(str(z) for z in zones + [z for z in INST.get(n, []) if z not in zones])
    rows.append([n, hdr, req, opt])
later = set()
for r in reversed(rows):                       # a quest on plain lines of two chapters counts in the later one
    r[2] = [q for q in r[2] if q not in later and q not in early]; later |= set(r[2])
seen_opt = set()
for r in reversed(rows):                       # the same for optional lines; a quest required anywhere is not optional
    r[3] = [q for q in r[3] if q not in later and q not in early and q not in seen_opt]; seen_opt |= set(r[3])

def build(fill=None):
    o = list(out)
    for n, hdr, req, opt in rows:
        if fill and fill[0] == n:
            o += ["== %da Dungeon runs until level %d (his choice of dungeon) | wants %d | kill %d | zones 46 1584 1585 1477 10074"
                  % (n - 1, fill[1], 0, fill[2]), ""]
        o += [hdr, " ".join(map(str, req))]
        if opt: o.append("opt: " + " ".join(map(str, opt)))
    return o

fill = None
if len(sys.argv) > 3:
    N, LV = (int(x) for x in sys.argv[3].split(":"))
    Q = rx.load_quests()
    start = float(next(l for l in head if l.startswith("start")).split()[1])
    share = float(next(l for l in head if l.startswith("share")).split()[1])
    level = start; chap = None; kill = 0; req = []
    def close():
        global level
        xp = sum(round((Q.get(q, {}).get("xp") or 0) * rx.scale(int(level), Q.get(q, {}).get("level") or 0)) for q in req)
        level = rx.add_xp(level, xp / share + kill)
    stream = [l for l in head if l and not l.startswith(("start", "share"))]
    for n, hdr, rq, op in rows:
        if n >= N: break
        stream += [hdr, " ".join(map(str, rq))]
    for l in stream:
        if l.startswith("=="):
            if chap is not None: close()
            chap = l; req = []; k = re.search(r"kill\s+(\d+)", l); kill = int(k.group(1)) if k else 0
        elif not l.startswith("opt:"): req += [int(x) for x in l.split() if x.isdigit()]
    close()
    need = 0
    if level < LV:
        lo = int(level)
        need = round((lo + 1 - level) * rx.XP_TO_LEVEL[lo]) + sum(rx.XP_TO_LEVEL[x] for x in range(lo + 1, LV))
    print("before chapter %d he stands at %.2f; XP to reach %d: %d" % (N, level, LV, need))
    if need: fill = (N, LV, need)
open(OUT, "wb").write((NL.join(build(fill)) + NL).encode("utf-8"))
print("chapters from files:", len(rows), "| zone names without an id:", sorted(unknown))
