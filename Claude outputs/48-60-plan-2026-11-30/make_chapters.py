"""Write chapters_r3.json: the round-2 chapters as the head (with the 30 Nov changes) and the round-3 chapter rules.
Usage: python make_chapters.py <repo root> <scratch r3 dir> <out json> [variant]
Dungeon chapters take their quest ids from the research agents' lists.json files (spec_dun_a/b/c)."""
import sys, json, os
ROOT, R3, OUT = sys.argv[1:4]
VAR = sys.argv[4] if len(sys.argv) > 4 else "base"
src = open(os.path.join(ROOT, "docs", "40-50-route-2026-11-12.txt"), encoding="utf-8").read().splitlines()
KILL = {"43": 15000, "51": 16000, "54": 20000}
DEFER = {"3881", "3883", "4243", "4290", "4291", "3882", "4501", "4491", "4492", "87492"}   # chapter 56 is counted to Tier A; Tiers B-D are chapter 61          # Un'Goro quests that need 49-50: moved to round 3
head, cur = [], None
HAS47B = any(l.startswith("== 47b") for l in src)
for l in src:
    if l.startswith("#") or l.startswith("start") or l.startswith("share"): continue
    if l.startswith("=="):
        cur = l[3:5]
        if cur in KILL: l = l.replace("| zones", "| kill %d | zones" % KILL[cur])
        if cur == "54" and "16651" not in l: l = l.replace("zones 440 405 2100", "zones 440 405 2100 16651")
        if cur == "48" and not HAS47B:
            head += ["== 47b Shen'dralas (new hub) | wants 43 | zones 405 16651",
                     "92914 96010 96018 93016 93394 93341 93362 93594 93450 93546 96060 93568"]
    elif cur == "54" and not l.startswith("opt:") and "93404" not in l: l += " 93404"
    elif cur == "56" and not l.startswith("opt:"): l = " ".join(x for x in l.split() if x not in DEFER)
    head.append(l)
D = {}
for sub in ("spec_dun_a", "spec_dun_b", "spec_dun_c"):
    p = os.path.join(R3, sub, "lists.json")
    if os.path.exists(p): D.update(json.load(open(p, encoding="utf-8")))
# 30 Nov rulings on the research lists: the Muigin chain (4141, 4142; Bloodpetal 35%) is an Un'Goro errand of chapter 59;
# The God Hakkar 3528 hangs on the elite lead-in The Ancient Egg 4787, so it is conditional
if "sunken_temple" in D:
    st = D["sunken_temple"]
    st["leadins"] = [i for i in st.get("leadins", []) if i not in (4141, 4142)]
    st["required"] = [i for i in st.get("required", []) if i != 3528]
    st["conditional"] = list(st.get("conditional", [])) + [3528, 4144]
def dun(key, n, title, wants, kill, extra_zones=()):
    d = D.get(key, {})
    req = list(d.get("required", [])) + list(d.get("leadins", []))
    opt = list(d.get("conditional", [])) + list(d.get("grind", [])) + list(d.get("group_leadins", []))
    return {"n": n, "title": title, "wants": wants, "kill": kill, "visits": sorted(set(d.get("zones", [])) | set(extra_zones)), "extra": req, "extra_opt": opt, "take": []}
PLANTS = [996, 998, 1514, 2523, 2878, 3363, 4113, 4114, 4115, 4116, 4117, 4119, 4221, 4343, 4401, 4403, 4443, 4444, 4445, 4446, 4447, 4448, 4461, 4462, 4464, 4465, 4466]
MORROW = [3763, 3781, 3788, 3764, 3785, 3791, 3789, 3787, 3790, 3792, 3803]
chapters = [
 {"n": "58", "title": "Loose Ends", "wants": 47, "visits": [1537, 4, 8, 11, 15, 357, 400, 440, 17, 47], "take": [],
  "extra": [98205, 98215, 98231, 3841, 3842, 3843, 86616, 3445, 3444], "extra_opt": [624, 625, 626, 2993]},
 {"n": "59", "title": "Felwood", "wants": 50, "visits": [440, 331, 361], "take": [], "extra": [8460, 8462, 5155, 5157, 86611, 4101]},
 {"n": "60", "title": "Sunken Temple (dungeon)", "wants": 52, "kill": 20000, "visits": [361, 331, 148, 11, 47, 4, 8, 1477, 1519], "take": [],
  "extra": [1475, 1446, 3446, 3447, 3373]},
 {"n": "61", "title": "Un'Goro Crater II", "wants": 51, "visits": [1519, 11, 15, 440, 490], "take": [],
  "extra": [3881, 3883, 4243, 4290, 4291, 4292, 3882, 4501, 4141, 4503, 4504, 4491, 4492, 87492]},
 dict(dun("alcaz_prison", "63", "Alcaz Prison (new dungeon)", 52, 20000), take=[{"cat": [15], "lv": [47, 60]}]),
 dict(dun("brd_run1", "65", "Burning Steppes and Blackrock Depths, first run (dungeon)", 53, 35000, extra_zones=(1519, 1537, 44, 46, 51)), take=[{"cat": [46], "lv": [0, 56]}, {"ids": [3371, 3701, 3702]}]),
 {"n": "64", "title": "Western Plaguelands I", "wants": 53, "visits": [1537, 1519, 1657, 141, 28],
  "take": [{"cat": [28], "lv": [0, 55], "rq": [0, 52]}, {"ids": [5066, 5090, 5091, 5048]}]},
 {"n": "66", "title": "Felwood II and Winterspring I", "wants": 54, "visits": [361, 1216, 618, 493, 1657, 141],
  "drop": PLANTS, "take": [{"cat": [361], "lv": [0, 57]}, {"cat": [1216]}, {"ids": [5158, 5159, 5165]}, {"cat": [618], "lv": [0, 56], "rq": [0, 53]}]},
 {"n": "67", "title": "Blasted Lands and the Swamp of Sorrows", "wants": 55, "visits": [1519, 4, 8, 36, 16560],
  "take": [{"cat": [4], "lv": [0, 57]}, {"cat": [8]}, {"cat": [16560], "lv": [0, 56]}]},
 {"n": "68", "title": "Western Plaguelands II and Eastern Plaguelands I", "wants": 55, "visits": [1537, 1519, 28, 139],
  "take": [{"cat": [28], "lv": [0, 57], "rq": [0, 55]}, {"cat": [139], "lv": [0, 57], "rq": [0, 53]}]},
 {"n": "69", "title": "Mount Hyjal I (new zone)", "wants": 55, "visits": [618, 361, 616, 493, 1657, 1519, 1537],
  "take": [{"cat": [616], "lv": [0, 57], "rq": [0, 54]}]},
 dun("brd_run2", "70", "Blackrock Depths, second run (dungeon)", 56, 35000),
 dun("blackmaw_hold", "71", "Blackmaw Hold (new dungeon)", 56, 25000),
 dun("dm_east", "72", "Dire Maul East (dungeon)", 57, 25000),
 {"n": "73", "title": "Mount Hyjal II", "wants": 57, "visits": [616, 618, 361],
  "take": [{"cat": [616], "lv": [0, 58]}]},
 dun("lbrs", "74", "Lower Blackrock Spire (dungeon)", 57, 30000),
 dun("stratholme_live", "75", "Stratholme, live side (dungeon)", 58, 30000),
 dun("stratholme_undead", "76", "Stratholme, undead side (dungeon)", 59, 30000),
 dun("dm_west", "77", "Dire Maul West (dungeon)", 58, 25000),
 dun("dm_north", "78", "Dire Maul North (dungeon)", 58, 25000),
 {"n": "79", "title": "Mount Hyjal III", "wants": 59, "visits": [616, 618, 361],
  "take": [{"cat": [616]}]},
 dun("scholomance_visit1", "80", "Scholomance (dungeon)", 59, 30000),
 dun("scholomance_visit2", "81", "Scholomance, second visit (only if the chain opened)", 60, 0),
 dun("shapers_terrace", "82", "The Shaper's Terrace (new dungeon)", 59, 25000),
 dun("ubrs", "83", "Upper Blackrock Spire (dungeon)", 60, 30000),
]
for i, ch in enumerate(chapters): ch["n"] = str(58 + i)
json.dump({"start": 41.8, "share": 0.8, "head": head, "chapters": chapters}, open(OUT, "w", encoding="utf-8"), indent=1)
print("head lines", len(head), "chapters", len(chapters), "dungeon lists found:", sorted(D))
