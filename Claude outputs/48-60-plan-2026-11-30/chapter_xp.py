"""Per chapter file: required and optional quest XP from its own [QT] tags (plain line = required, [O] line = optional),
highest required level, and the quest-level range. Usage: python chapter_xp.py <repo root> <first chapter number> [last]"""
import sys, os, re, json, glob
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = sys.argv[1]; LO = int(sys.argv[2]); HI = int(sys.argv[3]) if len(sys.argv) > 3 else 99
W = {}
for fn in sorted(glob.glob(os.path.join(ROOT, "data", "zone_*.json"))):
    for q in json.load(open(fn, encoding="utf-8")).get("quests", []):
        o = W.get(q["id"])
        if o is None or (q.get("_browser") or "") > (o.get("_browser") or ""): W[q["id"]] = q
tot_r = tot_o = 0
print("chapter                          req n   req XP  opt n   opt XP  maxreq  qlevels")
for fn in sorted(glob.glob(os.path.join(ROOT, "guide", "Guidelime_ForeverShaman", "*.lua"))):
    b = os.path.basename(fn); m = re.match(r"(\d+)(\w*)_", b)
    if not m or not (LO <= int(m.group(1)) <= HI): continue
    req, opt = {}, {}
    for line in open(fn, encoding="utf-8").read().split(chr(10)):
        for x in re.findall(r"\[QT(\d+)", line):
            (opt if line.startswith("[O]") else req)[int(x)] = 1
    for x in list(opt):
        if x in req: del opt[x]
    xp = lambda d: sum((W.get(q, {}).get("xp") or 0) for q in d)
    rq = [W.get(q, {}).get("reqlevel") or 0 for q in req]
    lv = [W.get(q, {}).get("level") or 0 for q in req if W.get(q, {}).get("level")]
    print("%-32s %5d %8d %6d %8d %7s  %s" % (b[:-4][:32], len(req), xp(req), len(opt), xp(opt), max(rq) if rq else "-", ("%d-%d" % (min(lv), max(lv))) if lv else "-"))
    tot_r += xp(req); tot_o += xp(opt)
print("total required", tot_r, "optional", tot_o)
