"""
Markdown tables for docs/bis-60-2026-12-21.md from the search results on simulator v1.0.115.

    python -I weights/bis60/report21.py     -> results-<TAG>/tables_pre_A.md, tables_pre_B.md, tables_raid_A.md,
                                               tables_raid_B.md, tables_misc.md, and a printout

Reads results-<TAG>/<mode>/final_<build>.json and weights_<build>.json, results-<TAG>/sets.json,
tooltip_requirements.json and wowhead_items_2026-12-21.txt (the Wowhead Forever item pages read through Chrome on
21 Dec 2026, one line per item, written by Claude outputs/sheet-60-2026-12-21/pull_items.js), and the 9 Dec results
in results/ for the comparison. The 9 Dec script report.py is left as it was; its price tables are reused here.
"""
import sys, json, re
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bis      # noqa: E402
import report   # noqa: E402  (DELIANA and PIX price tables, gold(), rate())

BASE = bis.BASE
ROOT = HERE.parents[1]
NL = chr(10)
PULL = BASE / "wowhead_items_2026-12-21.txt"
EXTRA = BASE / "wowhead_extra_2026-12-21.txt"    # second pass: the crafting recipes (C lines) and eight quest pages (QUEST lines)

# Wowhead zone ids seen in the pull (names from the pages of 21 Dec 2026 and the simulator's zone list)
ZONES = {1583: "Blackrock Spire", 1584: "Blackrock Depths", 2017: "Stratholme", 2057: "Scholomance", 2557: "Dire Maul",
         2100: "Maraudon", 1477: "Sunken Temple", 2159: "Onyxia's Lair", 16597: "Hyjal Summit", 16871: "The Barrow Deeps",
         16620: "Alcaz Prison", 4: "Blasted Lands, world boss"}
# chests whose Wowhead row carries no zone: the raid is the one the simulator gives for another item of the same chest
OBJECT_PLACE = {"Cache of the Warden": "The Barrow Deeps", "Dreambound Cache": "Nythus the Dreambound, Hyjal Summit",
                "Gordok Tribute": "Dire Maul North"}
JUNK_TABS = {"see-also", "comments", "screenshots", "videos", "videos-english", "add-your-comment", "submit-a-screenshot",
             "suggest-a-video", "submit-your-data", "same-model-as", "outfits", "guides", "disenchanting", "transmog-with",
             "shared-cooldown", "objective-of"}
SLOT_NAMES = {"main_hand": "Two-hander", "head": "Head", "neck": "Neck", "shoulder": "Shoulders", "back": "Cloak",
              "chest": "Chest", "wrist": "Wrists", "hands": "Hands", "waist": "Waist", "legs": "Legs", "feet": "Feet",
              "finger": "Rings", "trinket": "Trinkets", "ranged": "Totem"}


def load_pull(path=PULL):
    """-> {item id: {"title", "tabs", "D"/"Q"/"S"/"O"/"I"/"C": (row count, rows as lists of strings)}}"""
    out = {}
    if not path.exists(): return out
    for ln in open(path, encoding="utf-8"):
        p = ln.rstrip(NL).split(" ## ")
        if len(p) < 2 or not p[0].isdigit(): continue
        d = {"title": p[1], "tabs": [t for t in (p[2] if len(p) > 2 else "").split(",") if t and t not in JUNK_TABS]}
        for part in p[3:]:
            m = re.match("([DQSOIC])([0-9?]+):(.*)$", part.strip())
            if not m or m.group(2) == "?": continue
            d[m.group(1)] = (int(m.group(2)), [r.split("/") for r in m.group(3).split("; ") if r])
        out[int(p[0])] = d
    if EXTRA.exists():
        for ln in open(EXTRA, encoding="utf-8"):
            p = ln.rstrip(NL).split(" ## ")
            m = re.match("C([0-9]+):(.*)$", p[2]) if len(p) == 3 and p[0] == "C" else None
            if m and int(p[1]) in out: out[int(p[1])]["C"] = (int(m.group(1)), [r.split("/") for r in m.group(2).split("; ") if r])
    return out


def load_tokens(path=BASE / "wowhead_tokens_2026-12-21.txt"):
    """tier piece id -> its token, the boss that drops the token with Wowhead's counts, and the errand quest"""
    out = {}
    if not path.exists(): return out
    for ln in open(path, encoding="utf-8"):
        p = ln.rstrip(NL).split(" ## ")
        if ln.startswith("#") or len(p) != 6: continue
        boss, c, o = p[3].split("/")
        out[int(re.search("[(]([0-9]+)[)]", p[1]).group(1))] = dict(
            slot=p[0], token=p[2].split(" (")[0], boss=boss, count=int(c), outof=int(o), quest=p[4].split(" (")[0], errand=p[5])
    return out


TIERS = load_tokens()


def load_quests():
    """quest id -> (title, Wowhead's one-line description, side, starter, ender) from the QUEST lines of the second pass"""
    out = {}
    if EXTRA.exists():
        for ln in open(EXTRA, encoding="utf-8"):
            p = ln.rstrip(NL).split(" ## ")
            if p[0] == "QUEST" and len(p) >= 7: out[int(p[1])] = (p[2].split(" - Quest")[0], p[3].replace("&apos ", "'"), p[4], p[5], p[6])
    return out


def guide_quests():
    """quest id -> 'chapter NN' for every quest a chapter of the shaman guide hands in ([QT] tags)."""
    out = {}
    for f in sorted((ROOT / "guide" / "Guidelime_ForeverShaman").glob("*.lua")):
        chap = f.name.split("_")[0]
        for m in re.finditer("QT([0-9]+)", f.read_text(encoding="utf-8", errors="replace")):
            out.setdefault(int(m.group(1)), "chapter " + chap)
    return out


def rate(count, outof):
    return report.rate(count, outof)


def cost_text(iid, cost):
    """Wowhead's sold-by cost: [copper, [[currency id, n], ...], [[item id, n], ...]]"""
    try: c = json.loads(cost)
    except Exception: c = None
    if c and isinstance(c[0], list): c = c[0]      # the item pages wrap the cost once more
    if c and len(c) > 1 and c[1] and c[1][0][0] == 3469: return "%d Tarnished Undermine Reals" % c[1][0][1]
    if iid in report.PIX: return "%d Tarnished Undermine Reals" % report.PIX[iid]   # his NPC page of 9 Dec, where the item page lists a swap
    if c and len(c) > 1 and c[1]: return "%d of currency %d" % (c[1][0][1], c[1][0][0])
    if c and c[0]: return report.gold(c[0])
    return "price not read"


def where(row, pull, tips, quests):
    iid, cls, lab = row["id"], row["cls"], row["src"]
    p = pull.get(iid, {})
    first = lab.split(";")[0]
    zone = first.split(", ")[-1] if ", " in first else ""
    if iid in report.DELIANA: return "Tier 0.5 quest chain, Deliana in Ironforge (guide chapter 83)"
    if iid in TIERS:
        t = TIERS[iid]
        return "token from %s%s: %s; then the quest %s (%s)" % (t["boss"], (", " + zone) if zone else "", rate(t["count"], t["outof"]),
                                                              t["quest"], t["errand"].split(":")[0])
    if iid == 18403: return "quest Celebrating Good Times: hand in the Head of Onyxia"
    if iid == 19289: return "quest Darkmoon Elementals Deck: hand in an Elementals Deck"
    if iid in (270275, 270276): return "quest Saving Sharpbeak, The Hinterlands (elite; the quest after the last one of that chain in guide chapter 58)"
    if iid == 15411: return "quest In Dreams (the end of Tirion Fordring's chain, which left the guide on 20 Dec)"
    if cls == "crafted":
        prof = lab.replace("crafted, ", "")
        bind = (tips.get(str(iid)) or {}).get("binds")
        return "crafted (%s)%s" % (prof, ", bind on equip" if bind == "equipped" else (", binds when picked up" if bind == "picked up" else ""))
    if "S" in p and "D" not in p:
        r = p["S"][1][0]
        npc = "Pix Xizzix, Booty Bay" if r[0] == "227853" else r[1]
        return "%s: %s" % (npc, cost_text(iid, r[3] if len(r) > 3 else ""))
    if "Q" in p and "D" not in p:
        rows = p["Q"][1]
        r = next((r for r in rows if int(r[0]) in quests), rows[-1])
        return "quest %s%s" % (r[1], " (guide %s)" % quests[int(r[0])] if int(r[0]) in quests else "")
    counted = [r for r in p.get("D", (0, []))[1] if len(r) > 2 and r[1].isdigit() and int(r[1]) > 0]
    if "O" in p and not counted:
        r = p["O"][1][0]
        place = OBJECT_PLACE.get(r[0], zone if zone and zone != "?" else "")
        return "%s%s: %s" % (r[0], (", " + place) if place else "", rate(r[1], r[2]))
    if "D" in p:
        n, rows = p["D"]
        zid = lambda r: int(r[3].split(",")[0]) if r[3].split(",")[0].isdigit() else 0
        if not zone or zone == "?": zone = ZONES.get(zid(rows[0]), "")
        if n == 1:
            return "%s%s: %s" % (rows[0][0], (", " + zone) if zone else "", rate(rows[0][1], rows[0][2]))
        if n <= 6:
            if len({zid(r) for r in rows[:2]}) == 1:
                return "%s: %s" % (zone or "several bosses", "; ".join("%s %s" % (r[0], rate(r[1], r[2])) for r in rows[:2]))
            return "; ".join("%s (%s) %s" % (r[0], ZONES.get(zid(r), "zone not read"), rate(r[1], r[2])) for r in rows[:2])
        if cls == "raid":
            return "trash in %s (%d kinds of mob; most often %s, %s)" % (zone, n, rows[0][0], rate(rows[0][1], rows[0][2]))
        return "world drop (%d droppers listed; auction house)" % n
    if "I" in p:
        r = p["I"][1][0]
        return "from %s: %s" % (r[1], rate(r[2], r[3]))
    if cls == "raid" and iid in pull and not p.get("tabs"):
        if "boss not in" in lab: return "raid drop, source not known: none in the simulator's data, none on its Wowhead page"
        return lab + " (the simulator's data; its Wowhead page lists no source yet)"
    return lab


def cell(rows, pull, tips, quests, n=3):
    out = []
    for r in rows[:n]:
        tie = " (tie)" if abs(r["delta"]) <= r["ci95"] else ""
        out.append("%s %+.1f%s: %s" % (r["name"], r["delta"], tie, where(r, pull, tips, quests)))
    return "<br>".join(out)


def table(mode, build, pull, tips, quests):
    f = json.load(open(BASE / mode / ("final_%s.json" % build), encoding="utf-8"))
    head = "| Slot | Best | Where it comes from | Enchant | Next best (dps lost) |"
    if mode == "raid": head += " Best that is no raid drop |"
    out = [head, "|---" * (6 if mode == "raid" else 5) + "|"]
    for g, info in f["slots"].items():
        worn = info["worn"]
        line = "| %s | %s | %s | %s | %s |" % (
            SLOT_NAMES[g], "<br>".join("**%s**" % w["name"] for w in worn),
            "<br>".join(where(w, pull, tips, quests) for w in worn),
            worn[0]["enchant"].replace("Enchant ", "") or "-", cell(info["runners"], pull, tips, quests))
        if mode == "raid":
            other = sorted([r for r in info["runners"] + info["nonraid"] if r["cls"] != "raid"], key=lambda r: -r["delta"])
            if all(w["cls"] != "raid" for w in worn): line += " (the pick is none) |"
            else: line += " %s |" % (cell(other, pull, tips, quests, 1) or "-")
        out.append(line)
    return NL.join(out), f


def left_out_table(mode):
    out = []
    for build in ("A", "B"):
        f = json.load(open(BASE / mode / ("final_%s.json" % build), encoding="utf-8"))
        out += ["**Build %s, %s**" % (build, "pre-raid" if mode == "pre" else "raid"), "",
                "| Slot | Item | Why it is left out | Change in dps |", "|---|---|---|---|"]
        for g, info in f["slots"].items():
            seen = set()
            for r in info["left_out"]:
                if r["delta"] > r["ci95"] and r["delta"] not in seen:
                    seen.add(r["delta"])
                    out.append("| %s | %s | %s | %+.1f (+-%.1f) |" % (SLOT_NAMES[g], r["name"], r["src"], r["delta"], r["ci95"]))
        out.append("")
    return NL.join(out)


def weights_table():
    rows = [("attack_power", "Attack power", 1), ("strength", "Strength", 1), ("agility", "Agility", 1), ("intellect", "Intellect", 1),
            ("spirit", "Spirit", 1), ("stamina", "Stamina", 1), ("spell_damage", "Spell damage", 1),
            ("crit_rating +28", "Crit, per 1%", 14), ("hit_rating -10", "Hit, per 1%, under the cap", 10),
            ("hit_rating +10", "Hit, per 1%, over the cap", 10), ("haste_rating +20", "Haste, per 1%", 10),
            ("expertise_rating +10", "Expertise, per 1%, adding", 10), ("expertise_rating -10", "Expertise, per 1%, losing", 10),
            ("main_hand_dps +4", "Weapon dps", 1)]
    w = {(m, b): json.load(open(BASE / m / ("weights_%s.json" % b), encoding="utf-8"))["weights"]
         for m in ("pre", "raid") for b in ("A", "B")}
    out = ["| Stat | Your build, pre-raid set | Your build, raid set | Standard build, pre-raid set | Standard build, raid set |",
           "|---|---|---|---|---|"]
    for key, label, mult in rows:
        out.append("| %s | %s |" % (label, " | ".join("%.1f" % (round(w[k][key]["rel"] * mult, 1) + 0.0)
                                                      for k in (("pre", "A"), ("raid", "A"), ("pre", "B"), ("raid", "B")))))
    return NL.join(out)


def sets_table():
    f = BASE / "sets.json"
    if not f.exists(): return "(sets21.py has not run)"
    s = json.load(open(f, encoding="utf-8"))
    out = []
    for mode, title in (("pre", "Pre-raid: against the finished pre-raid sets"), ("raid", "Raid: how many tier pieces")):
        out += ["**%s**" % title, "", "| Variant | Your build | Standard build |", "|---|---|---|"]
        a, b = s[mode]["A"], s[mode]["B"]
        for ra, rb in zip(a, b):
            out.append("| %s | %+.1f | %+.1f |" % (ra["variant"], ra["delta"], rb["delta"]))
        out.append("")
    return NL.join(out)


def changes(mode_new="pre"):
    """What differs between the 9 Dec finished sets and this run's pre-raid sets."""
    out = []
    for b in ("A", "B"):
        old = json.load(open(bis.PREV / ("final_%s.json" % b), encoding="utf-8"))
        new = json.load(open(BASE / mode_new / ("final_%s.json" % b), encoding="utf-8"))
        out.append("build %s: 9 Dec %.1f (+-%.1f), now %.1f (+-%.1f); without consumables %.1f -> %.1f"
                   % (b, old["dps"], old["ci95"], new["dps"], new["ci95"], old["no_consumables"], new["no_consumables"]))
        for g in new["slots"]:
            o = sorted(w["name"] for w in old["slots"][g]["worn"]); n = sorted(w["name"] for w in new["slots"][g]["worn"])
            if o != n: out.append("   %s: %s -> %s" % (SLOT_NAMES[g], " + ".join(o), " + ".join(n)))
            oe = [w["enchant"] for w in old["slots"][g]["worn"]]; ne = [w["enchant"] for w in new["slots"][g]["worn"]]
            if oe != ne and o == n: out.append("   %s enchant: %s -> %s" % (SLOT_NAMES[g], oe, ne))
    return NL.join(out)


def main():
    pull, quests = load_pull(), guide_quests()
    tips = json.load(open(BASE / "tooltip_requirements.json", encoding="utf-8"))["items"]
    missing = set()
    for mode in ("pre", "raid"):
        for b in ("A", "B"):
            t, f = table(mode, b, pull, tips, quests)
            open(BASE / ("tables_%s_%s.md" % (mode, b)), "w", encoding="utf-8", newline=NL).write(t + NL)
            print("%s build %s: %.1f +-%.1f dps (n %d), without consumables %.1f" % (mode, b, f["dps"], f["ci95"], f["n"], f["no_consumables"]))
            print(t + NL)
            for info in f["slots"].values():
                for k in ("worn", "runners", "nonraid"):
                    missing |= {r["id"] for r in info.get(k, []) if r["id"] not in pull}
    misc = NL.join([left_out_table("pre"), left_out_table("raid"), weights_table(), "", sets_table(), "", changes()])
    open(BASE / "tables_misc.md", "w", encoding="utf-8", newline=NL).write(misc + NL)
    print(misc)
    print(NL + "items on the lists without a line in the Wowhead pull: %d %s" % (len(missing), sorted(missing)))


if __name__ == "__main__":
    main()
