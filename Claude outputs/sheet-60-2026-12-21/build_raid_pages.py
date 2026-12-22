"""Leveling sheet, 21 Dec 2026: rebuild pages 7 to 9, add three raid-gear pages after them, move the shopping page to 13.

    python -I build_raid_pages.py <sheet_in.html> <sheet_out.html> [--dump]

The sheet that goes in is the ten-page one of 12 Dec 2026 (pages 6-10 from ../sheet-60-2026-12-12/build_sheet.py).
Pages 1-6 and the shopping page keep their content; only "Page N of 10" and three page references change.
(The first build of the day rebuilt page 9 only, as planned; Braedyn then chose to have pages 7 and 8 rebuilt too,
so that pages 7 to 12 read from one simulator version and page 7 loses a chapter note the guide no longer backs.)
Every number on the new pages is computed here from weights/bis60/results-v1.0.115 (the searches, the set
comparison sets.json, the mana and hit checks checks.json), the Wowhead Forever item pull of 21 Dec
(wowhead_items_2026-12-21.txt in the same folder) and his Auctionator scan.
"""
import sys, json, re, os, glob, datetime, html
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__)).replace(chr(92), "/")
ROOT = "C:/Users/Braedyn/Documents/WoW Forever Atlas"
sys.path.insert(0, ROOT + "/Claude outputs/sheet-60-2026-12-12")
sys.path.insert(0, ROOT + "/weights/bis60")
import aucdb
import report21
RES = ROOT + "/weights/bis60/results-v1.0.115/"
GUIDE = ROOT + "/guide/Guidelime_ForeverShaman/"
NL = chr(10)
src_in, src_out = sys.argv[1], sys.argv[2]
DUMP = "--dump" in sys.argv
SIMV = "v1.0.115"
SIM_DAY = "21 Dec"

# ---------------------------------------------------------------- data
def J(p): return json.load(open(RES + p, encoding="utf-8"))
PULL_PATH = RES + "wowhead_items_2026-12-21.txt"
def _int(x):
    try: return int(x)
    except Exception: return 0
def adapt(p):
    """One line of the 21 Dec pull in the shape the 12 Dec builder read."""
    lv = {}
    if "D" in p: lv["dropped-by"] = {"n": p["D"][0], "rows": [dict(name=r[0], count=_int(r[1]), outof=_int(r[2]),
                 location=[_int(x) for x in r[3].split(",") if x], classification=_int(r[4])) for r in p["D"][1] if len(r) >= 5]}
    if "Q" in p: lv["reward-from-q"] = {"n": p["Q"][0], "rows": [dict(id=_int(r[0]), name=r[1]) for r in p["Q"][1] if len(r) >= 2]}
    if "S" in p:
        rows = []
        for r in p["S"][1]:
            try: cost = json.loads(r[3])
            except Exception: cost = []
            rows.append(dict(id=_int(r[0]), name=r[1], cost=cost))
        lv["sold-by"] = {"n": p["S"][0], "rows": rows}
    if "O" in p: lv["contained-in-object"] = {"n": p["O"][0], "rows": [dict(name=r[0], count=_int(r[1]), outof=_int(r[2])) for r in p["O"][1] if len(r) >= 3]}
    if "I" in p: lv["contained-in-item"] = {"n": p["I"][0], "rows": [dict(id=_int(r[0]), name=r[1], count=_int(r[2]), outof=_int(r[3])) for r in p["I"][1] if len(r) >= 4]}
    if "C" in p: lv["created-by"] = {"n": p["C"][0], "rows": [dict(id=_int(r[0]), name=r[1], learnedat=_int(r[3]), reagents=r[4] if len(r) > 4 else "") for r in p["C"][1] if len(r) >= 4]}
    return {"title": p["title"], "lv": lv, "tabs": p["tabs"]}
pull = {i: adapt(p) for i, p in report21.load_pull().items()}
PULL_DAY = datetime.date(2026, 12, 21)
F = {(m, b): J("%s/final_%s.json" % (m, b)) for m in ("pre", "raid") for b in ("A", "B")}
W = {(m, b): J("%s/weights_%s.json" % (m, b))["weights"] for m in ("pre", "raid") for b in ("A", "B")}
SETS = J("sets.json")
CHK = J("checks.json")["runs"]
TIPS = J("tooltip_requirements.json")["items"]
adb, aday = aucdb.load()
SCAN_DAY = datetime.date(2020, 1, 1) + datetime.timedelta(days=aday)

def dmy(d): return "%d %s" % (d.day, d.strftime("%b"))
def e(s): return html.escape(s, quote=False).replace("'", "&#39;")
def num(x): return format(round(x), ",")
def minus(s): return s.replace("-", "&minus;")

chap_text = {}
for f in sorted(glob.glob(GUIDE + "*.lua")):
    n_ = os.path.basename(f).split("_")[0]
    if n_ == "83": continue
    chap_text[n_] = open(f, encoding="utf-8").read()
def chapter_of_quest(qid):
    for n_, t in chap_text.items():
        if re.search(r"\[QT%d[\] ]" % qid, t): return n_
    return None
def chapter_of_npc(name):
    late = [(n_, t) for n_, t in chap_text.items() if re.match(r"\d+", n_) and int(re.match(r"\d+", n_).group()) >= 39]
    hits = [n_ for n_, t in late if re.search(r"\[TAR\d+ %s\]" % re.escape(name), t)] or [n_ for n_, t in late if name in t]
    return hits[0] if hits else None

def pct(c, o):
    p = 100.0 * c / o
    return ("%.0f%%" % p) if p >= 10 else ("%.1f%%" % p) if p >= 1 else ("%.2f%%" % p)
def rate(r):
    c, o = r.get("count"), r.get("outof")
    if not c or not o or c <= 0 or o <= 0: return None
    return "%s (%s of %s)" % (pct(c, o), format(c, ","), format(o, ","))
def ah(iid):
    p = aucdb.price(adb, aday, iid)
    if not p: return None
    return "auction house %s, %s listed" % (aucdb.money(p[0], short=True), p[1]) if p[2] == 0 else "auction house %s, last seen %d days before" % (aucdb.money(p[0], short=True), p[2])

T05 = {227017: (1, "E"), 227001: (1, "o"), 227009: (1, "o"),
       227022: (2, "Impact"), 227018: (2, "Impact"), 227006: (2, "Eruption"), 227008: (2, "Eruption"), 227014: (2, "Relief"), 227010: (2, "Relief"),
       227023: (3, "Impact"), 227020: (3, "Impact"), 227019: (3, "Impact"), 227007: (3, "Eruption"), 227005: (3, "Eruption"), 227003: (3, "Eruption"),
       227015: (3, "Relief"), 227012: (3, "Relief"), 227011: (3, "Relief"),
       227021: (4, "Impact"), 227024: (4, "Impact"), 227002: (4, "Eruption"), 227004: (4, "Eruption"), 227013: (4, "Relief"), 227016: (4, "Relief")}
PACKSPEC = {"Impact": "Enhancement", "Eruption": "Elemental", "Relief": "Restoration"}
import report as _report
PIX_9DEC = _report.PIX
CHAINBOSS = {"Kormok": "summoned in the Tier 0.5 chain, step 21", "Mor Grayhoof": "summoned in the Tier 0.5 chain, step 24", "Lord Valthalak": "summoned in the Tier 0.5 chain, step 26"}
# Rows whose note the pull alone does not give (21 Dec 2026): item id -> (where, chance, note)
#   18403  the Onyxia head hand-in (docs/bis-60-2026-12-09.md)
#   19289  the card is the reward for an Elementals Deck (item 19267, tooling/qdb item row), priced from his scan
#   270275, 270276  Saving Sharpbeak 2994 follows Return to the Hinterlands 2993, the last quest of that chain in chapter 58
#   15411  In Dreams 5944 ends Tirion Fordring's chain, which left the guide on 20 Dec (docs/audit-2026-12-20.md)
_deck = ah(19267)
SPECIAL = {
    18403: ("quest: Celebrating Good Times", "quest", "hand in the Head of Onyxia"),
    19289: ("quest: Darkmoon Elementals Deck", "quest", "hand in an Elementals Deck" + ("; " + _deck if _deck else "")),
    270276: ("quest: Saving Sharpbeak, The Hinterlands", "quest", "elite; the quest after chapter 58's last one there"),
    270275: ("quest: Saving Sharpbeak, The Hinterlands", "quest", "elite; the quest after chapter 58's last one there"),
    15411: ("quest: In Dreams", "quest", "Tirion's chain, out of the guide since 20 Dec"),
}
SHORT_PLACE = {"Dreambound Cache": "Hyjal Summit"}
def tier_where(iid, lab):
    """A raid tier piece: its token's boss and count, then the errand quest (wowhead_tokens_2026-12-21.txt)."""
    t = report21.TIERS[iid]
    zone = lab.split(";")[0].split(", ")[-1] if ", " in lab else ""
    return ("token: %s%s" % (t["boss"], (", " + zone) if zone else ""), "%s (%s of %s)" % (pct(t["count"], t["outof"]), format(t["count"], ","), format(t["outof"], ",")),
            "tier piece; then quest %s (%s)" % (t["quest"], t["errand"].split(":")[0]))
def mats(iid):
    """What the reagents of a crafted piece cost at his scan, or None when one of them is not in the scan."""
    cb = pull.get(iid, {}).get("lv", {}).get("created-by")
    if not cb or not cb["rows"] or not cb["rows"][0].get("reagents"): return None
    total = 0
    for part in cb["rows"][0]["reagents"].split("+"):
        rid, n = part.split("*")
        p = aucdb.price(adb, aday, int(rid))
        if not p: return None
        total += p[0] * int(n)
    return total

def reals(iid):
    lv = pull.get(iid, {}).get("lv", {}); sb = lv.get("sold-by")
    if sb:
        for r in sb["rows"]:
            c = r.get("cost") or []
            if c and isinstance(c[0], list): c = c[0]          # the item pages wrap the cost once more
            for x in (c[1] if len(c) > 1 and isinstance(c[1], list) else []):
                if isinstance(x, list) and len(x) == 2 and x[0] == 3469: return x[1]     # currency 3469 = Tarnished Undermine Real
    return PIX_9DEC.get(iid)

def where(it):
    """-> (where, chance, note) for one gear row of a final_<build>.json."""
    iid, cls, lab = it["id"], it["cls"], it["src"]
    lv = pull.get(iid, {}).get("lv", {})
    tier = "Spiritcaller" in it["name"]
    if iid in SPECIAL: return SPECIAL[iid]
    if iid in report21.TIERS: return tier_where(iid, lab)
    if iid in T05:
        step, pack = T05[iid]
        if step == 1:
            return ("Tier 0.5 chain, hand-in 1 of 4", "quest", "your pick of the three wrists" if pack == "E" else "another of the three wrists")
        if pack == "Impact":
            return ("Tier 0.5 chain, hand-in %d of 4" % step, "quest", "Impact's pack (Enhancement)")
        return ("Tier 0.5 chain, hand-in %d of 4" % step, "quest", "%s's pack (%s) instead of Impact's" % (pack, PACKSPEC[pack]))
    if cls == "vendor-reals" or "Pix Xizzix" in lab:
        n = reals(iid)
        return ("Pix Xizzix, Booty Bay", "vendor", ("%d Tarnished Undermine Reals" % n if n else "Tarnished Undermine Reals") + " (55+ dungeon bosses, unverified)")
    if cls == "crafted":
        prof = lab.replace("crafted, ", "")
        cb = lv.get("created-by"); sk = ""
        if cb and cb["rows"] and cb["rows"][0].get("learnedat"): sk = " %s" % cb["rows"][0]["learnedat"]
        bind = (TIPS.get(str(iid)) or {}).get("binds")
        m_ = mats(iid)
        price = ah(iid) or ("materials about %s at your scan" % aucdb.money(m_, short=True) if m_ else "not in your auction scan")
        return ("crafted, %s%s" % (prof, sk), "bind on equip" if bind == "equipped" else "binds when picked up" if bind == "picked up" else "crafted",
                ("tier set, crafted version; " if tier else "") + price)
    rq = lv.get("reward-from-q")
    if (cls == "quest" or lab.startswith("quest ") or rq) and "dropped-by" not in lv and "contained-in-object" not in lv:
        names = [(r.get("name"), r.get("id")) for r in (rq["rows"] if rq else [])]
        ch = None; nm = None
        for n_, i_ in names:
            c_ = chapter_of_quest(i_) if i_ else None
            if c_: ch, nm = c_, n_; break
        if not nm:
            m = re.match(r"quest (.*?) \((\d+)\)", lab)
            nm = m.group(1) if m else (names[-1][0] if names else lab.replace("quest ", ""))
            if m: ch = chapter_of_quest(int(m.group(2)))
        return ("quest: %s" % nm, "quest", ("guide chapter %s" % ch) if ch else "not in the guide")
    co = lv.get("contained-in-object")
    db_ = lv.get("dropped-by")
    counted = [r for r in (db_["rows"] if db_ else []) if r.get("count", 0) > 0]
    if co and (iid in (18537, 18538) or not counted):
        r = co["rows"][0]
        if iid in (18537, 18538):
            return ("%s chest, Dire Maul North" % r["name"], rate(r) or "rate not known", "guide chapter 76; the tribute run")
        first = lab.split(";")[0]; zone = first.split(", ")[-1] if ", " in first else ""
        place = SHORT_PLACE.get(r["name"]) or report21.OBJECT_PLACE.get(r["name"], zone if zone and zone != "?" else "")
        return ("%s%s" % (r["name"], (", " + place) if place else ""), rate(r) or "rate not known",
                "tier set piece" if tier else "a chest" + ("" if place else "; which raid is not on Wowhead"))
    if db_:
        n, rows = db_["n"], db_["rows"]
        first = lab.split(";")[0]
        zone = first.split(", ")[-1] if ", " in first else ""
        zname = lambda r: report21.ZONES.get(r["location"][0] if r.get("location") else 0, "")
        if (not zone or zone == "?") and rows: zone = zname(rows[0])
        if 1 < n <= 6 and len(rows) > 1 and zname(rows[0]) != zname(rows[1]) and rate(rows[0]) and rate(rows[1]):
            # droppers in two places (a world boss and a raid boss): name both
            return (" or ".join("%s (%s)" % (r["name"], zname(r) or "?") for r in rows[:2]), "; ".join(pct(r["count"], r["outof"]) for r in rows[:2]),
                    " / ".join("%s of %s" % (format(r["count"], ","), format(r["outof"], ",")) for r in rows[:2]))
        if n > 6 and cls == "raid":
            r = rows[0]
            return ("trash in %s (%d kinds of mob)" % (zone, n), "%s at best" % pct(r["count"], r["outof"]), "%s: %s of %s" % (r["name"], format(r["count"], ","), format(r["outof"], ",")) + ("; " + ah(iid) if ah(iid) else ""))
        if n == 1:
            r = rows[0]
            notes = []
            if tier: notes.append("tier set piece")
            if r.get("classification") in (2, 4): notes.append("rare spawn")
            c_ = chapter_of_npc(r["name"]) if cls != "raid" else None
            if c_: notes.append("guide chapter %s" % c_)
            if r["name"] in CHAINBOSS: notes.append(CHAINBOSS[r["name"]])
            a = ah(iid)
            if a: notes.append(a)
            return ("%s%s" % (r["name"], (", " + zone) if zone and zone != "?" else ""), rate(r) or "rate not known", "; ".join(notes))
        if n <= 6:
            top = [r for r in rows[:2] if rate(r)]
            c_ = chapter_of_npc(top[0]["name"]) if top and cls != "raid" else None
            return ("%s: %s" % (zone or "several", " or ".join(r["name"] for r in top)), "; ".join(pct(r["count"], r["outof"]) for r in top),
                    " / ".join("%s of %s" % (format(r["count"], ","), format(r["outof"], ",")) for r in top) + (("; guide chapter %s" % c_) if c_ else ""))
        best = max((r["count"] / r["outof"] for r in rows if r.get("count", 0) > 0 and r.get("outof", 0) >= 500), default=None)
        return ("world drop (%d droppers on Wowhead)" % n, ("%.2f%% at best" % (100 * best)) if best else "rate not known", ah(iid) or "not in your auction scan")
    if cls == "raid":
        if "boss not in" in lab: return ("raid drop, source not known", "", "no source in the simulator's data or on Wowhead")
        return (lab, "rate not known", ("tier set piece; " if tier else "") + "the simulator's data; Wowhead lists no source yet")
    return (lab, "", ah(iid) or "")

SLOTS = [("main_hand", "Two-hander"), ("head", "Head"), ("neck", "Neck"), ("shoulder", "Shoulders"), ("back", "Cloak"), ("chest", "Chest"),
         ("wrist", "Wrists"), ("hands", "Hands"), ("waist", "Waist"), ("legs", "Legs"), ("feet", "Feet"), ("finger", "Rings"),
         ("trinket", "Trinkets"), ("ranged", "Totem")]
def gear_rows(Fx):
    rows = []
    for g, label in SLOTS:
        info = Fx["slots"][g]
        for k, w in enumerate(info["worn"]):
            wh = where(w)
            rows.append(dict(slot=label if k == 0 else "", first=(k == 0), best=True, name=w["name"], id=w["id"], d="best", where=wh[0], chance=wh[1], note=wh[2]))
        for r in info["runners"]:
            wh = where(r)
            tie = abs(r["delta"]) <= r["ci95"]
            rows.append(dict(slot="", first=False, best=False, name=r["name"], id=r["id"], d=minus("%+.1f" % r["delta"]) + (" tie" if tie else ""),
                             where=wh[0], chance=wh[1], note=wh[2]))
    return rows
ROWS = {m: gear_rows(F[(m, "A")]) for m in ("pre", "raid")}

def weights_row(Wx):
    def v(key, mult=1): return Wx[key]["rel"] * mult
    return dict(dps=v("main_hand_dps +4"), st=v("strength"), ag=v("agility"), it=v("intellect"), sp=v("spell_damage"), crit=v("crit_rating +28", 14),
                hit=v("hit_rating -10", 10), haste=v("haste_rating +20", 10), exp=v("expertise_rating +10", 10))
P = {k: weights_row(v) for k, v in W.items()}
def hit_pct(mode, b): return CHK["%s_%s_cons" % (mode, b)]["hit_rating_on_gear"] / 10.0
def oom(mode, b): return CHK["%s_%s_nocons" % (mode, b)]["secondsOomAvg"]

if DUMP:
    print("pull", len(pull), "items | scan", SCAN_DAY)
    for m in ("pre", "raid"):
        print("==", m, "A", F[(m, "A")]["dps"], "B", F[(m, "B")]["dps"], "hit on gear A %.1f%% B %.1f%%" % (hit_pct(m, "A"), hit_pct(m, "B")), "oom", oom(m, "A"), oom(m, "B"))
        for r in ROWS[m]:
            print("%-10s %-36s %-10s | %-58s | %-22s | %s" % (r["slot"], r["name"], r["d"].replace("&minus;", "-"), r["where"], r["chance"], r["note"]))

# ---------------------------------------------------------------- html
def gear_table(rows):
    out = ['<table class="gear">', "<tr><th>Slot</th><th>Item</th><th>Dps</th><th>Where it comes from</th><th>Chance</th><th>Price or note</th></tr>"]
    for r in rows:
        cl = " ".join(c for c in ("best" if r["best"] else "", "first" if r["first"] else "") if c)
        out.append('<tr%s><td class="sl">%s</td><td class="it">%s</td><td class="d">%s</td><td class="wh">%s</td><td class="ch">%s</td><td class="nt">%s</td></tr>' % (
            (' class="%s"' % cl) if cl else "", r["slot"], e(r["name"]), r["d"], e(r["where"]), e(r["chance"]), e(r["note"])))
    out.append("</table>")
    return NL.join(out)
def split_rows(rows, slots):
    out = []; on = False
    for r in rows:
        if r["slot"]: on = r["slot"] in slots
        if on: out.append(r)
    return out
TOTAL = 13
def foot(n, name, text): return '<div class="foot"><span>Page %d of %d &middot; %s</span><span>%s</span></div>' % (n, TOTAL, name, text)
GEAR_FOOT = "Dps lost: wowsims/forever %s (%s), one raid boss with raid buffs; tie = inside the error. Chances: Wowhead Forever counts, %s. Prices: your Auctionator scan, %s." % (SIMV, SIM_DAY, dmy(PULL_DAY), dmy(SCAN_DAY))
def kv(pairs): return '<dl class="kv">' + "".join("<dt>%s</dt><dd>%s</dd>" % p for p in pairs) + "</dl>"
up = lambda a, b: "+%.0f%%" % (100.0 * (a / b - 1))
f1 = lambda x: ("%.1f" % x)
f0 = lambda x: ("%.0f" % x)

def swaps(mode):
    out = []
    FA, FB = F[(mode, "A")], F[(mode, "B")]
    for gk, label in SLOTS:
        a = [w["id"] for w in FA["slots"][gk]["worn"]]
        for w in FB["slots"][gk]["worn"]:
            if w["id"] not in a:
                wh = where(w)
                ch = wh[1].split(" (")[0]
                out.append('<tr><td class="sl" style="width:74px">%s</td><td class="it" style="width:auto">%s</td><td>%s</td><td class="ch">%s</td></tr>' % (
                    label.rstrip("s") if label in ("Rings", "Trinkets") else label, e(w["name"]), e(wh[0]), e(ch)))
    return out
def enchants(mode):
    names = {"main_hand": "weapon", "head": "head", "neck": "neck", "back": "cloak", "chest": "chest", "wrist": "wrists", "hands": "hands", "legs": "legs", "feet": "feet"}
    def lst(b):
        return {gk: F[(mode, b)]["slots"][gk]["worn"][0].get("enchant", "") for gk, _ in SLOTS}
    a, b = lst("A"), lst("B")
    seen = []
    for gk, label in SLOTS:
        if a[gk]:
            s = "%s <b>%s</b>" % (names.get(gk, label.lower()), e(a[gk].replace("Enchant ", "").split(" - ")[-1]))
            if b[gk] and b[gk] != a[gk]: s += " (raid spec: %s)" % e(b[gk].replace("Enchant ", "").split(" - ")[-1])
            seen.append(s)
    return ", ".join(seen), a == b
def pawn_tr(lab, Px):
    return '<tr><td class="lv" style="width:48px">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        lab, f1(Px["dps"]), f1(Px["st"]), f1(Px["ag"]), f1(Px["it"]), f1(Px["sp"]), f0(Px["crit"]), f0(Px["hit"]), f0(Px["haste"]), f0(Px["exp"]))
def pawn_panel(mode, title, legend):
    return NL.join(['<div class="panel">', '<h2>%s <span class="m">(attack power = 1)</span></h2>' % title, '<table class="lad">',
        "<tr><th></th><th>Dps</th><th>Str</th><th>Agi</th><th>Int</th><th>Spell</th><th>Crit</th><th>Hit</th><th>Haste</th><th>Exp</th></tr>",
        pawn_tr("Yours", P[(mode, "A")]), pawn_tr("Raid", P[(mode, "B")]), "</table>", '<p class="legend">%s</p>' % legend, "</div>"])
def hp(x): return ("%.0f%%" % x) if abs(x - round(x)) < 0.05 else ("%.1f%%" % x)

def page_gear(n, pid, mode, part, slots, extra="", small=None):
    FA = F[(mode, "A")]
    if mode == "pre":
        title, name = "Gear at 60", "Gear at 60 (%d of 3)" % part
        rules = ('<ul class="rules"><li><b>Each slot:</b> the best item that is no raid drop, then three runners-up and the dps they lose. Your build 34 / 6 / 11: %s dps on this list '
                 '(sim %s of %s). Raid drops: pages 10 to 12.</li></ul>' % (num(FA["dps"]), SIMV, SIM_DAY))
    else:
        title, name = "Raid gear at 60", "Raid gear at 60 (%d of 3)" % part
        rules = ('<ul class="rules"><li><b>Each slot:</b> the best item with raid drops counted (Onyxia, the Barrow Deeps, Hyjal Summit), then three runners-up and the dps they lose. '
                 'Your build 34 / 6 / 11: %s dps on this list, %s on the list without raid drops (pages 7 to 9).</li></ul>' % (num(FA["dps"]), num(F[("pre", "A")]["dps"])))
    return NL.join(['<!-- ============ PAGE %d : %s, PART %d ============ -->' % (n, title.upper(), part), '<section class="page" id="%s">' % pid, "<header>",
                    '  <h1>Dogg &middot; %s <small>part %d of 3 &middot; %s</small></h1>' % (title, part, small or ", ".join(slots).lower()), "  " + rules, "</header>",
                    '<div class="panel" style="padding:3px 8px">', gear_table(split_rows(ROWS[mode], slots)), "</div>", extra, foot(n, name, GEAR_FOOT), "</section>", ""])

# --- page 9 (pre-raid part 3): the raid spec on the pre-raid lists, Pawn
FA, FB = F[("pre", "A")], F[("pre", "B")]
ench_txt, ench_same = enchants("pre")
RAID_KV = kv([
    ("Take", "Concussion 5, Reverberation 3, Call of Flame 3, Trial by Fire 2, Elemental Focus 1; Elemental Devastation to 3/3, Ancestral Knowledge to 5/5"),
    ("Give up", "Convection 5, Mindfulness 3, Improved Healing Wave 2, Water Shield, Anticipation 1; Tidal Focus to 1/5, Elemental Weapons to 1/3, Improved Stormstrike to 1/2"),
    ("Damage", '<b class="g">%s</b> against %s dps with full raid consumables (%s); %s against %s without (%s)' % (
        num(FB["dps"]), num(FA["dps"]), up(FB["dps"], FA["dps"]), num(FB["no_consumables"]), num(FA["no_consumables"]), up(FB["no_consumables"], FA["no_consumables"]))),
    ("Mana", 'without potions and runes it is dry for <b class="r">%s s</b> of a 3-minute fight, your build %s s; with them neither runs dry' % (f0(oom("pre", "B")), f0(oom("pre", "A")))),
    ("Hit", "%s on gear, where your build wears %s (Tidal Focus gives it 5%%)" % (hp(hit_pct("pre", "B")), hp(hit_pct("pre", "A")))),
    ("Yours", "34 / 6 / 11 stays for solo and dungeons: the raid spec was only tried on a raid boss")])
P9_EXTRA = NL.join(['<div style="display:grid;grid-template-columns:1fr 1.12fr 0.78fr;gap:10px;min-height:0">',
    '<div class="panel">', '<h2>Raid spec 33 / 17 / 1 <span class="m">(the simulator&#39;s standard build)</span></h2>', RAID_KV, "</div>",
    '<div class="panel" style="padding:5px 8px">', '<h2>The raid spec wears instead <span class="m">(%s dps on its own list)</span></h2>' % num(FB["dps"]),
    '<table class="gear">'] + swaps("pre") + ["</table>",
    '<p class="legend"><b style="color:var(--gold2)">Enchants%s:</b> %s.</p>' % (", both builds" if ench_same else "", ench_txt), "</div>",
    pawn_panel("pre", "Pawn at 60, before raid gear",
               "Spirit 0, Stamina 0. Crit, Hit, Haste and Expertise are per 1%%. Hit counts only until the gear holds %s (yours) or %s (raid spec), then nothing. "
               "For level-60 gear only: page 4 stays the scale for levelling. With raid gear: page 12." % (hp(hit_pct("pre", "A")), hp(hit_pct("pre", "B")))),
    "</div>"])
P9 = page_gear(9, "p9", "pre", 3, ["Trinkets", "Totem"], P9_EXTRA, small="trinkets, totem &middot; raid spec &middot; Pawn")

# --- pages 10-12 (raid)
RA, RB = F[("raid", "A")], F[("raid", "B")]
def tier_rows():
    out = ['<table class="lad">', "<tr><th>Tier pieces worn</th><th>Yours</th><th>Raid spec</th></tr>"]
    a, b = SETS["raid"]["A"], SETS["raid"]["B"]
    keep = ["no tier piece", "2: shoulders, feet", "4: + hands", "5: all but the head", "6: all"]
    label = {"no tier piece": "none", "2: shoulders, feet": "2 (shoulders, feet)", "4: + hands": "4 (+ legs, hands)", "5: all but the head": "5 (+ chest)", "6: all": "6 (+ head)"}
    best_a = max(r["dps"] for r in a); best_b = max(r["dps"] for r in b)
    for ra, rb in zip(a, b):
        if ra["variant"] not in keep: continue
        def c(r, best): return ('<b class="g">%s</b>' if r["dps"] == best else "%s") % num(r["dps"])
        out.append('<tr><td class="lv" style="width:150px">%s</td><td>%s</td><td>%s</td></tr>' % (label[ra["variant"]], c(ra, best_a), c(rb, best_b)))
    out.append("</table>")
    return NL.join(out)
ench_r, ench_r_same = enchants("raid")
RAID12_KV = kv([
    ("Damage", '<b class="g">%s</b> against %s dps with full raid consumables (%s); %s against %s without (%s)' % (
        num(RB["dps"]), num(RA["dps"]), up(RB["dps"], RA["dps"]), num(RB["no_consumables"]), num(RA["no_consumables"]), up(RB["no_consumables"], RA["no_consumables"]))),
    ("Mana", 'without potions and runes dry for <b class="r">%s s</b> of a 3-minute fight, your build %s s' % (f0(oom("raid", "B")), f0(oom("raid", "A")))),
    ("Hit", "%s on gear, your build %s" % (hp(hit_pct("raid", "B")), hp(hit_pct("raid", "A")))),
    ("Tier set", "Spiritcaller&#39;s Rage. 2: 1% attack and cast speed. 4: 24 attack power. 5: Stormstrike half a second sooner. Dps by pieces worn, the other slots on their best other piece:")])
P12_EXTRA = NL.join(['<div style="display:grid;grid-template-columns:1fr 1.12fr 0.78fr;gap:10px;min-height:0">',
    '<div class="panel">', '<h2>Raid spec 33 / 17 / 1 in raid gear <span class="m">(talents: page 9)</span></h2>', RAID12_KV, tier_rows(), "</div>",
    '<div class="panel" style="padding:5px 8px">', '<h2>The raid spec wears instead <span class="m">(%s dps on its own list)</span></h2>' % num(RB["dps"]),
    '<table class="gear">'] + swaps("raid") + ["</table>",
    '<p class="legend"><b style="color:var(--gold2)">Enchants%s:</b> %s.</p>' % (", both builds" if ench_r_same else "", ench_r), "</div>",
    pawn_panel("raid", "Pawn at 60, in raid gear",
               "Spirit 0, Stamina 0. Crit, Hit, Haste and Expertise are per 1%%. Hit counts only until the gear holds %s (yours) or %s (raid spec), then nothing. "
               "Expertise reads 0 for yours because this list already holds %s of it, the cap; under the cap it is worth %s. "
               "Measured on the raid lists; before raid gear use page 9." % (
                   hp(hit_pct("raid", "A")), hp(hit_pct("raid", "B")), hp(CHK["raid_A_cons"]["expertise_rating_on_gear"] / 10.0),
                   f0(W[("raid", "A")]["expertise_rating -10"]["rel"] * 10))),
    "</div>"])
P10 = page_gear(10, "p10", "raid", 1, ["Two-hander", "Head", "Neck", "Shoulders", "Cloak", "Chest"])
P11 = page_gear(11, "p11", "raid", 2, ["Wrists", "Hands", "Waist", "Legs", "Feet", "Rings"])
P12 = page_gear(12, "p12", "raid", 3, ["Trinkets", "Totem"], P12_EXTRA, small="trinkets, totem &middot; raid spec &middot; tier set &middot; Pawn")

# ---------------------------------------------------------------- write
raw = open(src_in, "rb").read()
assert raw.count(b"\r") == 0 and all(x < 128 for x in raw)
t = raw.decode("ascii")
def once(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:70])
    t = t.replace(a, b)
assert t.count('<section class="page"') == 10
# the old pages 7 to 9 go out whole, the new ones and the raid pages come in before the shopping page
m7 = "<!-- ============ PAGE 7 : GEAR AT 60, PART 1 ============ -->"
m10 = "<!-- ============ PAGE 10 : TIER 0.5 SHOPPING ============ -->"
assert t.count(m7) == 1 and t.count(m10) == 1
i, j = t.index(m7), t.index(m10)
assert t[i:j].count('<section class="page"') == 3
P7 = page_gear(7, "p7", "pre", 1, ["Two-hander", "Head", "Neck", "Shoulders", "Cloak", "Chest"])
P8 = page_gear(8, "p8", "pre", 2, ["Wrists", "Hands", "Waist", "Legs", "Feet", "Rings"])
t = t[:i] + NL.join([P7, P8, P9, P10, P11, P12]) + NL + t[j:]
once(m10, "<!-- ============ PAGE 13 : TIER 0.5 SHOPPING ============ -->")
once('<section class="page" id="p10">' + NL + "<header>" + NL + "  <h1>Dogg &middot; Tier 0.5 shopping", '<section class="page" id="p13">' + NL + "<header>" + NL + "  <h1>Dogg &middot; Tier 0.5 shopping")
once("Page 10 of 10 &middot; Shopping", "Page 13 of 13 &middot; Shopping")
for n in range(1, 7): once("Page %d of 10" % n, "Page %d of %d" % (n, TOTAL))
assert "of 10 &middot;" not in t
once("at your scan of 10 Dec (page 10).", "at your scan of 10 Dec (page 13).")
once("Raid spec and Pawn: page 9.</p>", "Raid gear and Pawn: pages 9 to 12.</p>")     # no longer than the old text: the strip must stay at two lines
once("Copy-paste lines: docs/forever-addons.md. Raids at 60: page 9.</p>", "Copy-paste lines: docs/forever-addons.md. Raids at 60: pages 9 and 12.</p>")
out = t.encode("ascii")   # fails on any non-ASCII character
open(src_out, "wb").write(out)
print("wrote", src_out, len(out), "bytes; lines", out.count(b"\n"), "| pages", t.count('<section class="page"'),
      "| gear rows pre", len(ROWS["pre"]), "raid", len(ROWS["raid"]))
