"""
Markdown tables for docs/bis-60-2026-12-09.md from the search results.

    python -I weights/bis60/report.py            -> results/tables_A.md, tables_B.md, tables_misc.md

Reads results/final_<build>.json, weights_<build>.json, tooltip_requirements.json and wowhead_sources.txt (the Wowhead
Forever item pages read through Chrome on 9 Dec 2026). Vendor prices are the ones on the NPC pages of the same day.
"""
import sys, json, re
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = Path(__file__).resolve().parent / "results"
NL = chr(10)

# copper, Deliana (npc 230319)
DELIANA = {227001: 84110, 227002: 156342, 227003: 150214, 227004: 209092, 227005: 210915, 227006: 68173, 227007: 159262,
           227008: 86321, 227009: 86630, 227010: 86946, 227011: 154680, 227012: 221968, 227013: 151072, 227014: 65160,
           227015: 152248, 227016: 202857, 227017: 82842, 227018: 83158, 227019: 147964, 227020: 206998, 227021: 155740,
           227022: 67164, 227023: 156914, 227024: 209050}
# Tarnished Undermine Reals, Pix Xizzix (npc 227853)
PIX = {272406: 75, 272408: 75, 272411: 75, 272414: 75, 272415: 75, 272432: 50, 272433: 50, 272431: 50, 228176: 15, 272437: 125,
       272399: 100}
# quests the guide's chapters hand in (grep of guide/Guidelime_ForeverShaman, 9 Dec 2026)
GUIDE_QUEST = {"Your Final Reward": "chapter 55, Azshara", "The Princess's Surprise": "chapter 69, Blackrock Depths II",
               "In Dreams": "chapter 74, Stratholme", "General Drakkisath's Demise": "chapter 82, Upper Blackrock Spire"}

def gold(c): return "%dg %ds" % (c // 10000, c % 10000 // 100)

def load_sources():
    src = {}
    for ln in open(OUT / "wowhead_sources.txt", encoding="utf-8"):
        m = re.match("([0-9]+) ## (.*?) ## (.*?) ## (.*)$", ln.rstrip())
        if not m: continue
        lv = {}
        for part in m.group(4).split(" ~~ "):
            pm = re.match("([a-z-]+)[(]([0-9]+)[)]: (.*)$", part)
            if pm: lv[pm.group(1)] = (int(pm.group(2)), [r.split("/") for r in pm.group(3).split("; ")])
        src[int(m.group(1))] = lv
    return src

def rate(count, outof):
    try: c, o = int(count), int(outof)
    except Exception: return "rate not known"
    if c <= 0 or o <= 0: return "rate not known"
    p = 100.0 * c / o
    return "%d of %d (%s%%)" % (c, o, ("%.0f" % p) if p >= 10 else ("%.1f" % p) if p >= 1 else ("%.2f" % p))

def where(row, src, tips):
    iid, cls, lab = row["id"], row["cls"], row["src"]
    lv = src.get(iid, {})
    # 10 Dec 2026: QuestieDB holds the Tier 0.5 quest chain at Deliana (shaman quests 97447-97450); the gold price
    # is her vendor listing, and whether it opens before the quest step is done is not verified.
    if iid in DELIANA: return "Deliana, Ironforge: Tier 0.5 quest chain (vendor price %s)" % gold(DELIANA[iid])
    if iid in PIX: return "Pix Xizzix, Booty Bay: %d Tarnished Undermine Reals" % PIX[iid]
    if cls == "crafted":
        prof = lab.replace("crafted, ", "")
        bind = (tips.get(str(iid)) or {}).get("binds")
        return "crafted (%s)%s" % (prof, ", bind on equip" if bind == "equipped" else (", binds when picked up" if bind == "picked up" else ""))
    if "reward-from-q" in lv:
        names = [r[0] for r in lv["reward-from-q"][1]]
        name = next((n for n in names if n in GUIDE_QUEST), names[-1])
        extra = " (guide %s)" % GUIDE_QUEST[name] if name in GUIDE_QUEST else ""
        return "quest %s%s" % (name, extra)
    if "contained-in-object" in lv and lv["contained-in-object"][0] == 1 and "dropped-by" not in lv or (iid in (18537,)):
        r = lv["contained-in-object"][1][0]
        return "%s chest, Dire Maul: %s" % (r[0], rate(r[1], r[2]) if len(r) > 2 else "rate not known")
    if "dropped-by" in lv:
        n, rows = lv["dropped-by"]
        first = lab.split(";")[0]
        zone = first.split(", ")[-1] if ", " in first else ""
        if n == 1:
            r = rows[0]
            return "%s%s: %s" % (r[0], (", " + zone) if zone and zone != "?" else "", rate(r[1], r[2]) if len(r) > 2 else "rate not known")
        if n <= 6:
            return "%s: %s" % (zone or "several bosses", "; ".join("%s %s" % (r[0], rate(r[1], r[2])) for r in rows[:2] if len(r) > 2))
        return "world drop (%d droppers listed; auction house)" % n
    return lab

def table(build, src, tips):
    f = json.load(open(OUT / ("final_%s.json" % build), encoding="utf-8"))
    names = {"main_hand": "Two-hander", "head": "Head", "neck": "Neck", "shoulder": "Shoulders", "back": "Cloak", "chest": "Chest",
             "wrist": "Wrists", "hands": "Hands", "waist": "Waist", "legs": "Legs", "feet": "Feet", "finger": "Rings",
             "trinket": "Trinkets", "ranged": "Totem"}
    out = ["| Slot | Best | Where it comes from | Enchant | Next best (dps lost) |", "|---|---|---|---|---|"]
    for g, info in f["slots"].items():
        worn = info["worn"]
        best = "<br>".join("**%s**" % w["name"] for w in worn)
        wh = "<br>".join(where(w, src, tips) for w in worn)
        ench = worn[0]["enchant"].replace("Enchant ", "") or "-"
        runs = []
        for r in info["runners"]:
            tie = " (tie)" if abs(r["delta"]) <= r["ci95"] else ""
            runs.append("%s %+.1f%s: %s" % (r["name"], r["delta"], tie, where(r, src, tips)))
        out.append("| %s | %s | %s | %s | %s |" % (names[g], best, wh, ench, "<br>".join(runs)))
    return NL.join(out), f

def misc(src, tips):
    out = []
    for build in ("A", "B"):
        f = json.load(open(OUT / ("final_%s.json" % build), encoding="utf-8"))
        out.append("**Build %s**" % build)
        out.append("")
        out.append("| Slot | Item | Kind | Change in dps |")
        out.append("|---|---|---|---|")
        for g, info in f["slots"].items():
            for r in info["raid"]:
                out.append("| %s | %s | Onyxia's head, quest %s | %+.1f (+-%.1f) |" % (g, r["name"], "Celebrating Good Times", r["delta"], r["ci95"]))
            seen = set()
            for r in info["left_out"]:
                if r["delta"] > r["ci95"] and r["delta"] not in seen:
                    seen.add(r["delta"])
                    out.append("| %s | %s | left out: %s | %+.1f (+-%.1f) |" % (g, r["name"], r["src"], r["delta"], r["ci95"]))
        out.append("")
    return NL.join(out)

def weights_table():
    rows = [("attack_power", "Attack power", 1), ("strength", "Strength", 1), ("agility", "Agility", 1), ("intellect", "Intellect", 1),
            ("spirit", "Spirit", 1), ("stamina", "Stamina", 1), ("spell_damage", "Spell damage", 1),
            ("crit_rating +28", "Crit, per 1%", 14), ("hit_rating -10", "Hit, per 1%, under the cap", 10),
            ("hit_rating +10", "Hit, per 1%, over the cap", 10), ("haste_rating +20", "Haste, per 1%", 10),
            ("expertise_rating +10", "Expertise, per 1%", 10), ("main_hand_dps +4", "Weapon dps", 1)]
    w = {b: json.load(open(OUT / ("weights_%s.json" % b), encoding="utf-8"))["weights"] for b in ("A", "B")}
    out = ["| Stat | Your sheet's build | Standard build |", "|---|---|---|"]
    for key, label, mult in rows:
        out.append("| %s | %.1f | %.1f |" % (label, round(w["A"][key]["rel"] * mult, 1) + 0.0, round(w["B"][key]["rel"] * mult, 1) + 0.0))
    return NL.join(out)

def main():
    src, tips = load_sources(), json.load(open(OUT / "tooltip_requirements.json", encoding="utf-8"))["items"]
    for b in ("A", "B"):
        t, f = table(b, src, tips)
        open(OUT / ("tables_%s.md" % b), "w", encoding="utf-8", newline=NL).write(t + NL)
        print("build %s: %.1f +-%.1f dps (n %d), without consumables %.1f" % (b, f["dps"], f["ci95"], f["n"], f["no_consumables"]))
    open(OUT / "tables_misc.md", "w", encoding="utf-8", newline=NL).write(misc(src, tips) + NL + NL + weights_table() + NL)
    print(open(OUT / "tables_A.md", encoding="utf-8").read())
    print(open(OUT / "tables_B.md", encoding="utf-8").read())
    print(open(OUT / "tables_misc.md", encoding="utf-8").read())

if __name__ == "__main__":
    main()
