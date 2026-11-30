"""Lists for the second browser pull (quest / item / npc pages) and the shell tooltip fetches, from the r3 pool.
Usage: python needs_r3.py <repo root> <pool dir> <out dir>"""
import sys, os, re, json, glob
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT, PD, OUT = sys.argv[1:4]
P = json.load(open(os.path.join(PD, "_pool.json"), encoding="utf-8"))
ld = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
Q, N, I = ld("tooling/qdb/quest.json"), ld("tooling/qdb/npc.json"), ld("tooling/qdb/item.json")
DR = ld("data/drop_rates.json")["items"]
WL = ld("data/wowhead_quest_links.json")["quests"]
TT = set()
for fn in glob.glob(os.path.join(ROOT, "weights", "tooltips", "*.json")):
    for name, rec in json.load(open(fn, encoding="utf-8")).items():
        if isinstance(rec, dict) and rec.get("id"): TT.add(int(rec["id"]))
SKIP = {1977, 2597, 3456, -344, -182, -369, 3428, -368, 2677, 2717, 2839, 3429, -1003, -284, -25, -366, 3277, -1005, -22, -101, 0, 3217,
        -1002, 16941, -1006, -1004, -367, 976, 16593}
g = lambda r, c: r[c] if r and c < len(r) else None
quests, multi, single, npcs, rewards = {}, {}, {}, {}, set()
for q in P.values():
    if q["cat"] in SKIP: continue
    fl = q["flags"]
    if "RAID" in fl or "PVP" in fl: continue
    if any(f in fl for f in ("NOSTART", "NOEND", "NOTINQDB", "SIDE?")) and str(q["id"]) not in WL: quests[q["id"]] = q["name"]
    for it in q["items"]:
        if it["mobs"] and not it["objects"] and not it["vendors"] and it["rate"] is None:
            (multi if len(it["mobs"]) > 1 else single)[it["id"]] = it["name"]
    for k in q["kills"]:
        if k["id"] > 200000 and (k["rank"] is None or k["min"] is None): npcs[k["id"]] = k["name"]
    for x in q["rew"]:
        if x not in TT: rewards.add(x)
# stale item-page rows of quests the guide uses from chapter 38 on
used = {}
for fn in sorted(glob.glob(os.path.join(ROOT, "guide", "Guidelime_ForeverShaman", "*.lua"))):
    b = os.path.basename(fn).split("_")[0]
    for m in re.finditer(r"\[Q[ATC](\d+)", open(fn, encoding="utf-8").read()): used.setdefault(int(m.group(1)), set()).add(b)
def late(ch):
    m = re.match(r"(\d+)", ch)
    return bool(m) and int(m.group(1)) >= 38
stale = {}
for iid, rec in DR.items():
    if "npcs" not in rec: continue
    qs = [q for q in rec.get("quests", []) if q in used and any(late(c) for c in used[q])]
    if qs and "2026-11-30" not in rec.get("source", ""): stale[int(iid)] = rec["name"]
# quests of the guide from chapter 38 on that Wowhead now lists with side 2 or blank
W = {}
for fn in glob.glob(os.path.join(ROOT, "data", "zone_*.json")):
    z = json.load(open(fn, encoding="utf-8"))
    for q in z["quests"]:
        if z.get("_browser_refresh") and q.get("_browser") != z["_browser_refresh"]: continue
        W[q["id"]] = q
sidecheck = {}
for qid, chs in used.items():
    if not any(late(c) for c in chs): continue
    w = W.get(qid)
    if w is None: sidecheck[qid] = "no current Wowhead row"
    elif w.get("side") not in (1, 3): sidecheck[qid] = "%s side %s" % (w.get("name"), w.get("side"))
print("quest pages (pool, unlinked or side blank):", len(quests))
print("item pages (pool, multi-dropper, no rate):", len(multi))
print("item tooltips (pool, single dropper, no rate):", len(single))
print("npc pages (pool, new npc with blank rank/level):", len(npcs))
print("reward tooltips missing:", len(rewards))
print("stale item-page rows on guide quests ch 38+:", len(stale))
print("guide quests ch 38+ with side not 1/3 or no row:", len(sidecheck))
for k, v in sorted(sidecheck.items()): print("   ", k, v, sorted(used[k]))
os.makedirs(OUT, exist_ok=True)
allq = sorted(set(quests) | set(sidecheck) | {98313})
alli = sorted(set(multi) | set(stale))
alln = sorted(set(npcs) | {269127, 2543})
json.dump({"quests": allq, "items": alli, "npcs": alln}, open(os.path.join(OUT, "pull_b.json"), "w"))
open(os.path.join(OUT, "single_ids.txt"), "w", newline=chr(10)).write(chr(10).join(str(x) for x in sorted(single)) + chr(10))
open(os.path.join(OUT, "reward_ids.txt"), "w", newline=chr(10)).write(chr(10).join(str(x) for x in sorted(rewards)) + chr(10))
print("pull B:", len(allq), "quests,", len(alli), "items,", len(alln), "npcs =", len(allq) + len(alli) + len(alln), "pages")
