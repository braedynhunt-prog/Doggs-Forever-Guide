"""Compare a combined zone TSV pull with data/zone_*.json: per field counts, and every change on a quest the guide tags.
Usage: python zone_diff.py <repo root> <zones.tsv>"""
import sys, os, re, json, glob, collections
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT, PATH = sys.argv[1], sys.argv[2]
text = open(PATH, encoding="utf-8", newline="").read()
blocks = [b for b in re.split(r"(?m)^(?=ZONE\t)", text) if b.startswith("ZONE\t")]
used = {}
for fn in sorted(glob.glob(os.path.join(ROOT, "guide", "Guidelime_ForeverShaman", "*.lua"))):
    b = os.path.basename(fn).split("_")[0]
    for m in re.finditer(r"\[Q[ATC](\d+)", open(fn, encoding="utf-8").read()):
        used.setdefault(int(m.group(1)), set()).add(b)
num = lambda s: None if s == "" else (int(float(s)) if float(s) == int(float(s)) else float(s))
FIELDS = ("xp", "level", "reqlevel", "side", "money")
byfield = collections.Counter(); guide_chg = {}; new_rows = {}; gone_guide = []
xp_dir = collections.Counter()
for b in blocks:
    lines = b.split(chr(10))
    zid = int(re.search(r"zone=(\d+)", lines[0]).group(1))
    fn = os.path.join(ROOT, "data", "zone_%d.json" % zid)
    old = {q["id"]: q for q in json.load(open(fn, encoding="utf-8"))["quests"]} if os.path.exists(fn) else {}
    pulled = set()
    for l in lines[1:]:
        if not l.strip(): continue
        f = l.split("\t"); qid = int(f[0]); pulled.add(qid)
        new = {"xp": num(f[3]), "level": num(f[1]), "reqlevel": num(f[2]), "side": num(f[4]), "money": num(f[11]) or 0, "name": f[14]}
        if qid not in old:
            new_rows[(zid, qid)] = new; continue
        for k in FIELDS:
            a, c = old[qid].get(k), new[k]
            if (a or 0) != (c or 0):
                byfield[k] += 1
                if k == "xp": xp_dir["up" if (c or 0) > (a or 0) else "down"] += 1
                if qid in used: guide_chg.setdefault(qid, []).append((zid, new["name"], k, a, c))
    for qid in old:
        if qid not in pulled and qid in used and old[qid].get("_browser"): gone_guide.append((zid, qid, old[qid].get("name")))
print("blocks", len(blocks), "changed fields by kind", dict(byfield), "xp direction", dict(xp_dir))
print("new rows", len(new_rows), "of which guide quests", sum(1 for (z, q) in new_rows if q in used))
print("guide quests with a changed field:", len(guide_chg))
seen = set()
for qid, chs in sorted(guide_chg.items()):
    for (zid, name, k, a, c) in chs:
        key = (qid, k, a, c)
        if key in seen: continue
        seen.add(key)
        print("  %d %s [ch %s] %s: %s -> %s (zone %d)" % (qid, name, ",".join(sorted(used[qid])), k, a, c, zid))
print("guide quests no longer listed on a zone page they were on:", len(gone_guide))
for g in gone_guide[:60]: print("  ", g, sorted(used[g[1]]))
