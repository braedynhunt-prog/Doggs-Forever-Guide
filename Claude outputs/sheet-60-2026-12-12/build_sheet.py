"""Build pages 6-10 of the leveling sheet.

    python -I build_sheet.py <sheet_in.html> <sheet_out.html> <pull.tsv> [--dump]

Every number on the new pages is computed here from: weights/bis60/results (sim of 9 Dec 2026), the four check sims of
10 Dec (sim_checks_2026-12-10.json beside this script), the Wowhead Forever item pull (pull.tsv), his Auctionator scan and his save file.
"""
import sys, json, re, os, glob, datetime, html
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__)).replace(chr(92), "/")
sys.path.insert(0, HERE)
import aucdb
ROOT = "C:/Users/Braedyn/Documents/WoW Forever Atlas"
RES = ROOT + "/weights/bis60/results/"
GUIDE = ROOT + "/guide/Guidelime_ForeverShaman/"
SAVE = "C:/Program Files (x86)/World of Warcraft/_forever_/WTF/Account/91845139#1/91/Dogg-Four/SavedVariables/RoadToSixty.lua"
NL = chr(10)
src_in, src_out, pull_path = sys.argv[1], sys.argv[2], sys.argv[3]
DUMP = "--dump" in sys.argv

# ---------------------------------------------------------------- data
pull = {}
for ln in open(pull_path, encoding="utf-8"):
    p = ln.rstrip(NL).split(chr(9))
    if len(p) == 3 and p[0] == "ITEM":
        pull[int(p[1])] = json.loads(p[2])
PULL_DAY = datetime.date.fromtimestamp(os.path.getmtime(pull_path))
FA = json.load(open(RES + "final_A.json", encoding="utf-8"))
FB = json.load(open(RES + "final_B.json", encoding="utf-8"))
WA = json.load(open(RES + "weights_A.json", encoding="utf-8"))["weights"]
WB = json.load(open(RES + "weights_B.json", encoding="utf-8"))["weights"]
qitem = json.load(open(ROOT + "/tooling/qdb/item.json", encoding="utf-8"))
adb, aday = aucdb.load()
SCAN_DAY = datetime.date(2020, 1, 1) + datetime.timedelta(days=aday)

def dmy(d): return "%d %s" % (d.day, d.strftime("%b"))
def e(s): return html.escape(s, quote=False).replace("'", "&#39;")

def oom(tag):
    return json.load(open(HERE + "/sim_checks_2026-12-10.json", encoding="utf-8"))["runs"][tag]["secondsOomAvg"]
OOM_A, OOM_B = oom("A_nocons"), oom("B_nocons")

def save_state():
    L = open(SAVE, encoding="utf-8", errors="replace").read().split(NL)
    depth = 0; cur = None; n = 0; money = None; ad = None
    for i, s in enumerate(L):
        s = s.strip()
        if depth == 1:
            m = re.match(r'\["?([^"\]]+)"?\] = ', s)
            if m: cur = m.group(1)
        if depth == 2 and cur == "levels" and s == "{": n += 1
        if cur == "levels":
            m = re.match(r'\["money"\] = (\d+)', s)
            if m: money = int(m.group(1))
        if depth == 2 and cur == "reps" and s.startswith("[529] = {"):
            ad = int(L[i + 1].strip().rstrip(","))
        depth += s.count("{") - s.count("}")
    return n, money, ad, datetime.date.fromtimestamp(os.path.getmtime(SAVE))
LEVEL, MONEY, AD, SAVE_DAY = save_state()
STANDING = {1: "Hated", 2: "Hostile", 3: "Unfriendly", 4: "Neutral", 5: "Friendly", 6: "Honored", 7: "Revered", 8: "Exalted"}
REP_TO_HONORED = {4: 9000, 5: 6000}

# guide index: which chapter hands a quest in / names a boss
chap_text = {}
for f in sorted(glob.glob(GUIDE + "*.lua")):
    b = os.path.basename(f); num = b.split("_")[0]
    if num == "83": continue
    chap_text[num] = open(f, encoding="utf-8").read()
def chapter_of_quest(qid):
    for num, t in chap_text.items():
        if re.search(r"\[QT%d[\] ]" % qid, t): return num
    return None
def chapter_of_npc(name):
    late = [(num, t) for num, t in chap_text.items() if re.match(r"\d+", num) and int(re.match(r"\d+", num).group()) >= 39]
    hits = [num for num, t in late if re.search(r"\[TAR\d+ %s\]" % re.escape(name), t)] or [num for num, t in late if name in t]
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
sys.path.insert(0, ROOT + "/weights/bis60")
import report as _report
PIX_9DEC = _report.PIX   # Pix Xizzix's NPC page, 9 Dec 2026
CLS = {1: "elite", 2: "rare elite", 3: "boss", 4: "rare"}
CHAINBOSS = {"Kormok": "summoned in the Tier 0.5 chain, step 21", "Mor Grayhoof": "summoned in the Tier 0.5 chain, step 24", "Lord Valthalak": "summoned in the Tier 0.5 chain, step 26"}
ZONEFIX = {"Tribute, Dire Maul": "Gordok Tribute chest, Dire Maul North"}

def vendor_cost(iid, prefer=None):
    lv = pull.get(iid, {}).get("lv", {})
    sb = lv.get("sold-by")
    if not sb or sb == "PARSEERR" or not sb["rows"]: return None
    r = next((x for x in sb["rows"] if x.get("name") == prefer), sb["rows"][0]); c = r.get("cost") or []
    money = c[0] if c and isinstance(c[0], int) else (c[0][0] if c and isinstance(c[0], list) and c[0] and isinstance(c[0][0], int) else 0)
    cur = c[1] if len(c) > 1 else (c[0][1] if c and isinstance(c[0], list) and len(c[0]) > 1 else [])
    items = c[2] if len(c) > 2 else (c[0][2] if c and isinstance(c[0], list) and len(c[0]) > 2 else [])
    return r.get("name"), money, cur, items

def where(it):
    """-> (where, chance, note) for one gear row of final_<build>.json."""
    iid, cls, lab = it["id"], it["cls"], it["src"]
    lv = pull.get(iid, {}).get("lv", {})
    if iid in T05:
        step, pack = T05[iid]
        if step == 1:
            return ("Tier 0.5 chain, hand-in 1 of 4", "quest", "your pick of the three wrists" if pack == "E" else "another of the three wrists")
        v = vendor_cost(iid, "Deliana")
        vend = "; her vendor about %s, unverified" % aucdb.money(v[1], short=True) if v and v[1] and v[0] == "Deliana" else ""
        if pack == "Impact":
            return ("Tier 0.5 chain, hand-in %d of 4" % step, "quest", "Impact's pack (Enhancement)")
        return ("Tier 0.5 chain, hand-in %d of 4" % step, "quest", "%s's pack (%s) instead of Impact's%s" % (pack, PACKSPEC[pack], vend))
    if cls == "vendor-reals" or "Pix Xizzix" in lab:
        v = vendor_cost(iid, "Pix Xizzix")
        n = None
        if v:
            for x in v[2] or []:
                if isinstance(x, list) and len(x) == 2 and x[0] == 3469: n = x[1]     # currency 3469 = Tarnished Undermine Real
        if not n: n = PIX_9DEC.get(iid)                                              # the item page lists a swap; his NPC page of 9 Dec gave the price
        return ("Pix Xizzix, Booty Bay", "vendor", ("%d Tarnished Undermine Reals" % n if n else "Tarnished Undermine Reals") + " (55+ dungeon bosses, unverified)")
    if cls == "crafted":
        prof = lab.replace("crafted, ", "")
        cb = lv.get("created-by")
        sk = ""
        if cb and cb != "PARSEERR" and cb["rows"] and cb["rows"][0].get("learnedat"): sk = " %s" % cb["rows"][0]["learnedat"]
        q = qitem.get(str(iid))
        return ("crafted, %s%s" % (prof, sk), "bind on equip", ah(iid) or "not in your auction scan")
    rq = lv.get("reward-from-q")
    if cls in ("quest", "raid") or (rq and rq != "PARSEERR" and "dropped-by" not in lv and "contained-in-object" not in lv):
        names = [(r.get("name"), r.get("id")) for r in (rq["rows"] if rq and rq != "PARSEERR" else [])]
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
    if co and co != "PARSEERR" and (iid in (18537, 18538) or "dropped-by" not in lv):
        r = co["rows"][0]
        return ("%s chest, Dire Maul North" % r["name"], rate(r) or "rate not known", "guide chapter 76; the tribute run" + ("; Wowhead read 54 of 10,433 on 2 Dec" if iid == 18538 else ""))
    db_ = lv.get("dropped-by")
    if db_ and db_ != "PARSEERR":
        n, rows = db_["n"], db_["rows"]
        first = lab.split(";")[0]
        zone = first.split(", ")[-1] if ", " in first else ""
        if n == 1:
            r = rows[0]
            notes = []
            if r.get("classification") in (2, 4): notes.append("rare spawn")
            c_ = chapter_of_npc(r["name"])
            if c_: notes.append("guide chapter %s" % c_)
            if r["name"] in CHAINBOSS: notes.append(CHAINBOSS[r["name"]])
            a = ah(iid)
            if a: notes.append(a)
            return ("%s%s" % (r["name"], (", " + zone) if zone and zone != "?" else ""), rate(r) or "rate not known", "; ".join(notes))
        if n <= 6:
            top = [r for r in rows[:2] if rate(r)]
            c_ = chapter_of_npc(top[0]["name"]) if top else None
            return ("%s: %s" % (zone or "several", " or ".join(r["name"] for r in top)), "; ".join(pct(r["count"], r["outof"]) for r in top),
                    " / ".join("%s of %s" % (format(r["count"], ","), format(r["outof"], ",")) for r in top) + (("; guide chapter %s" % c_) if c_ else ""))
        best = max((r["count"] / r["outof"] for r in rows if r.get("count", 0) > 0 and r.get("outof", 0) >= 500), default=None)
        return ("world drop (%d droppers on Wowhead)" % n, ("%.2f%% at best" % (100 * best)) if best else "rate not known", ah(iid) or "not in your auction scan")
    return (lab, "", ah(iid) or "")

SLOTS = [("main_hand", "Two-hander"), ("head", "Head"), ("neck", "Neck"), ("shoulder", "Shoulders"), ("back", "Cloak"), ("chest", "Chest"),
         ("wrist", "Wrists"), ("hands", "Hands"), ("waist", "Waist"), ("legs", "Legs"), ("feet", "Feet"), ("finger", "Rings"),
         ("trinket", "Trinkets"), ("ranged", "Totem")]
def gear_rows(F):
    rows = []
    for g, label in SLOTS:
        info = F["slots"][g]
        for k, w in enumerate(info["worn"]):
            wh = where(w)
            rows.append(dict(slot=label if k == 0 else "", first=(k == 0), best=True, name=w["name"], id=w["id"], d="best", where=wh[0], chance=wh[1], note=wh[2]))
        for r in info["runners"]:
            wh = where(r)
            tie = abs(r["delta"]) <= r["ci95"]
            rows.append(dict(slot="", first=False, best=False, name=r["name"], id=r["id"], d=("%+.1f" % r["delta"]).replace("-", "&minus;") + (" tie" if tie else ""),
                             where=wh[0], chance=wh[1], note=wh[2]))
    return rows
ROWS_A = gear_rows(FA)

def weights_row(W):
    def v(key, mult=1): return W[key]["rel"] * mult
    return dict(dps=v("main_hand_dps +4"), st=v("strength"), ag=v("agility"), it=v("intellect"), sp=v("spell_damage"), crit=v("crit_rating +28", 14),
                hit=v("hit_rating -10", 10), haste=v("haste_rating +20", 10), exp=v("expertise_rating +10", 10), spi=v("spirit"), sta=v("stamina"))
PA, PB = weights_row(WA), weights_row(WB)

# ---------------------------------------------------------------- the chain's bill
BILL = [  # (stage, name, id, count)
    (1, "Bindings of Elements", 16671, 1),
    (2, "Delicate Arcanite Converter", 16006, 1), (2, "Greater Eternal Essence", 16203, 4), (2, "Stonescale Oil", 13423, 10),
    (3, "Cord of Elements", 16673, 1), (3, "Gauntlets of Elements", 16672, 1),
    (4, "Dark Iron Bar", 11371, 3), (4, "Enchanted Leather", 12810, 20), (4, "Mooncloth", 14342, 3), (4, "Cured Rugged Hide", 15407, 4),
    (4, "Dark Rune", 20520, 4), (4, "Large Brilliant Shard", 14344, 8),
    (5, "Flask of Supreme Power", 13512, 1)]
def vend_money(iid):
    v = vendor_cost(iid)
    return v[1] if v else None
def vend_all(iid):
    sb = pull.get(iid, {}).get("lv", {}).get("sold-by")
    out = []
    for r in (sb["rows"] if sb and sb != "PARSEERR" else []):
        c = r.get("cost") or []
        if c and isinstance(c[0], list) and c[0] and isinstance(c[0][0], int): out.append(c[0][0])
        elif c and isinstance(c[0], int): out.append(c[0])
    return out
ROD_WH = vend_all(21939)            # what Wowhead lists (observed prices, they move with reputation discounts)
ROD = 400000                         # the quest text: "Make sure he only charges you forty gold"
BRAZ_WH = vend_all(22014)
BRAZIER = max(BRAZ_WH)
FEES = [(1, "Gold to Deliana (quest)", 200000), (2, "Gold to Mux (quest)", 400000),
        (2, "Fel Elemental Rod (Vi'el)", ROD), (5, "Hallowed Brazier (Honored)", BRAZIER)]
STAGE = {1: "1 Bands", 2: "2 Revealer", 3: "3 Fists", 4: "4 Treads", 5: "5 Chain"}
STAGE_LONG = {1: "Bands", 2: "Ghost Revealer", 3: "Fists, Girdle", 4: "Treads, Spaulders", 5: "Chain"}
bill_rows = []; stage_tot = {}
for st, name, iid, cnt in BILL:
    assert qitem[str(iid)][0] == name, (iid, name, qitem[str(iid)][0])
    p = aucdb.price(adb, aday, iid)
    each = p[0] if p else None
    bill_rows.append(dict(stage=st, name=name, cnt=cnt, each=each, total=(each * cnt if each else None), listed=(p[1] if p else None), kind="ah"))
    if each: stage_tot[st] = stage_tot.get(st, 0) + each * cnt
for st, name, c in FEES:
    bill_rows.append(dict(stage=st, name=name, cnt=1, each=c, total=c, listed=None, kind="fee"))
    stage_tot[st] = stage_tot.get(st, 0) + (c or 0)
bill_rows.sort(key=lambda r: (r["stage"], r["kind"] == "fee"))
AH_TOTAL = sum(r["total"] or 0 for r in bill_rows if r["kind"] == "ah")
FEE_TOTAL = sum(r["total"] or 0 for r in bill_rows if r["kind"] == "fee")
GRAND = AH_TOTAL + FEE_TOTAL

def droppers(iid, k=3, minout=40):
    lv = pull.get(iid, {}).get("lv", {}); d = lv.get("dropped-by")
    if not d or d == "PARSEERR": return []
    rows = [r for r in d["rows"] if r.get("count", 0) > 0 and r.get("outof", 0) >= minout]
    rows.sort(key=lambda r: -r["count"] / r["outof"])
    return rows[:k]
def drop_txt(iid, k=3):
    return ", ".join("%s %s" % (r["name"], pct(r["count"], r["outof"])) for r in droppers(iid, k))
def one_rate(iid):
    r = droppers(iid, 1, 1)
    return (r[0]["name"], pct(r[0]["count"], r[0]["outof"]), r[0]["count"], r[0]["outof"]) if r else None

FARM = [  # (stage, name, id, count, where, note)
    (1, "Winterspring Blood Sample", 21928, 15, "Winterspring: frostsabers and bears", None),
    (2, "Volcanic Ash", 22338, 25, "Burning Steppes: ash piles on the ground", "ground object, 71 points in QuestieDB"),
    (2, "Scorched Ectoplasm", 21937, 12, "Silithus, with the Distiller set down", None),
    (2, "Frozen Ectoplasm", 21936, 12, "Winterspring, with the Distiller", None),
    (2, "Stable Ectoplasm", 21935, 12, "Eastern Plaguelands, with the Distiller", None),
    (2, "Magma Core", 21938, 1, "Burning Steppes 35,58 (60, not elite)", None),
    (4, "Ogre Warbeads", 21982, 25, "Dire Maul North ogres (lower spire ogres about 3%)", None),
    (4, "Jeering Spectre's Essence", 22224, 1, "Dire Maul West ghosts", None),
    (5, "Incendicite of Incendius", 21987, 1, "Blackrock Depths", None),
    (5, "Ember of Emberseer", 21988, 1, "upper Blackrock Spire", None),
    (5, "Ash of Asharell", 279415, 1, "Burning Steppes 72,70 (62 elite)", None),
    (5, "Soul Ashes of the Banished", 22229, 1, "Purgation Isle, Hillsbrad (elite)", None),
    (5, "Bloodkelp", 22094, 20, "Alcaz Island naga (elite), or the baskets there", None),
    (5, "Druidical Remains", 22226, 1, "Silithus, Hive'Regal (elite)", None),
    (5, "Blackrock Bracer", 22138, 40, "upper Blackrock Spire orcs (lower spire under 1%)", None)]
ELEM = [(1, "Bindings of Elements", 16671, "Stratholme and Scholomance trash"), (3, "Cord of Elements", 16673, "Blackrock Spire trash"),
        (3, "Gauntlets of Elements", 16672, "upper spire"), (4, "Boots of Elements", 16670, "lower spire"),
        (4, "Kilt of Elements", 16668, "Stratholme"), (4, "Pauldrons of Elements", 16669, "upper spire"),
        (5, "Coif of Elements", 16667, "Scholomance"), (5, "Vest of Elements", 16666, "upper spire")]
for _, name, iid, *_r in FARM + [(x[0], x[1], x[2]) for x in ELEM]:
    assert qitem[str(iid)][0] == name, (iid, name, qitem[str(iid)][0])

if DUMP:
    print("pull", len(pull), "items, pulled", PULL_DAY, "| scan", SCAN_DAY, "| save", SAVE_DAY, "level", LEVEL, "money", MONEY, "AD", AD)
    print("oom", OOM_A, OOM_B, "| rod", ROD, ROD_WH, "brazier", BRAZIER, BRAZ_WH, "| AH", aucdb.money(AH_TOTAL), "fees", aucdb.money(FEE_TOTAL), "all", aucdb.money(GRAND))
    for r in ROWS_A:
        print("%-10s %-36s %-10s | %-58s | %-22s | %s" % (r["slot"], r["name"], r["d"].replace("&minus;", "-"), r["where"], r["chance"], r["note"]))
    for st, name, iid, cnt, wh, note in FARM: print("FARM", st, name, cnt, "|", wh, "|", drop_txt(iid), "|", note)
    for st, name, iid, wh in ELEM: print("ELEM", st, name, "|", wh, "|", drop_txt(iid, 4), "|", ah(iid))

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

g = aucdb.money
SIM = "sim v1.0.36 of 9 Dec, before raid loot"
def foot(n, name, text): return '<div class="foot"><span>Page %d of 10 &middot; %s</span><span>%s</span></div>' % (n, name, text)
GEAR_FOOT = "Dps lost: wowsims/forever v1.0.36 (9 Dec), one raid boss with raid buffs; tie = inside the error. Chances: Wowhead Forever counts, %s. Prices: your Auctionator scan, %s." % (dmy(PULL_DAY), dmy(SCAN_DAY))
GEAR_RULES = '<ul class="rules"><li><b>Each slot:</b> the best item, then three runners-up and the dps they lose. Your build 34 / 6 / 11: %s dps on this list (%s).</li></ul>' % (format(round(FA["dps"]), ","), SIM)

def page_gear(n, pid, part, slots, extra="", small=None):
    return NL.join(['<!-- ============ PAGE %d : GEAR AT 60, PART %d ============ -->' % (n, part), '<section class="page" id="%s">' % pid, "<header>",
                    '  <h1>Dogg &middot; Gear at 60 <small>part %d of 3 &middot; %s</small></h1>' % (part, small or ", ".join(slots).lower()), "  " + GEAR_RULES, "</header>",
                    '<div class="panel" style="padding:3px 8px">', gear_table(split_rows(ROWS_A, slots)), "</div>", extra, foot(n, "Gear at 60 (%d of 3)" % part, GEAR_FOOT), "</section>", ""])

def kv(pairs): return '<dl class="kv">' + "".join("<dt>%s</dt><dd>%s</dd>" % p for p in pairs) + "</dl>"
up = lambda a, b: "+%.0f%%" % (100.0 * (a / b - 1))
f1 = lambda x: ("%.1f" % x)
f0 = lambda x: ("%.0f" % x)

# --- page 9 extras: the raid spec, what it wears instead, Pawn
def swaps():
    out = []
    for gk, label in SLOTS:
        a = [w["id"] for w in FA["slots"][gk]["worn"]]
        for w in FB["slots"][gk]["worn"]:
            if w["id"] not in a:
                wh = where(w)
                ch = wh[1].split(" (")[0]
                out.append('<tr><td class="sl" style="width:74px">%s</td><td class="it" style="width:auto">%s</td><td>%s</td><td class="ch">%s</td></tr>' % (label.rstrip("s") if label in ("Rings", "Trinkets") else label, e(w["name"]), e(wh[0]), e(ch)))
    return out
def enchants():
    seen = []
    names = {"main_hand": "weapon", "head": "head", "neck": "neck", "back": "cloak", "chest": "chest", "wrist": "wrists", "hands": "hands", "legs": "legs", "feet": "feet"}
    for gk, label in SLOTS:
        w = FA["slots"][gk]["worn"][0]
        if w.get("enchant"): seen.append("%s <b>%s</b>" % (names.get(gk, label.lower()), e(w["enchant"].replace("Enchant ", "").split(" - ")[-1])))
    return ", ".join(seen)
def onyxia():
    out = []
    for gk, label in SLOTS:
        for r in FA["slots"][gk].get("raid", []):
            out.append("%s %s" % (e(r["name"]), ("%+.1f" % r["delta"]).replace("-", "&minus;")))
    return ", ".join(out)
def pawn_tr(lab, P, cap):
    return '<tr><td class="lv" style="width:48px">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        lab, f1(P["dps"]), f1(P["st"]), f1(P["ag"]), f1(P["it"]), f1(P["sp"]), f0(P["crit"]), f0(P["hit"]), f0(P["haste"]), f0(P["exp"]))
RAID_KV = kv([
    ("Take", "Concussion 5, Reverberation 3, Call of Flame 3, Trial by Fire 2, Elemental Focus 1; Elemental Devastation to 3/3, Ancestral Knowledge to 5/5"),
    ("Give up", "Convection 5, Mindfulness 3, Improved Healing Wave 2, Water Shield, Anticipation 1; Tidal Focus to 1/5, Elemental Weapons to 1/3, Improved Stormstrike to 1/2"),
    ("Damage", '<b class="g">%s</b> against %s dps with full raid consumables (%s); %s against %s without (%s)' % (
        format(round(FB["dps"]), ","), format(round(FA["dps"]), ","), up(FB["dps"], FA["dps"]), format(round(FB["no_consumables"]), ","), format(round(FA["no_consumables"]), ","), up(FB["no_consumables"], FA["no_consumables"]))),
    ("Mana", 'without potions and runes it is dry for <b class="r">%s s</b> of a 3-minute fight, your build %s s; with them neither runs dry' % (f0(OOM_B), f0(OOM_A))),
    ("Hit", "6% on gear, where your build needs 2% (Tidal Focus)"),
    ("Shield", "no Water Shield; the sim cast no shield at all"),
    ("Yours", "34 / 6 / 11 stays for solo and dungeons: the raid spec was only tried on a raid boss")])
P9_EXTRA = NL.join(['<div style="display:grid;grid-template-columns:1fr 1.12fr 0.78fr;gap:10px;min-height:0">',
    '<div class="panel">', '<h2>Raid spec 33 / 17 / 1 <span class="m">(the simulator&#39;s standard build)</span></h2>', RAID_KV, "</div>",
    '<div class="panel" style="padding:5px 8px">', '<h2>The raid spec wears instead <span class="m">(%s dps on its own list)</span></h2>' % format(round(FB["dps"]), ","),
    '<table class="gear">'] + swaps() + ["</table>",
    '<p class="legend"><b style="color:var(--gold2)">Enchants, both builds:</b> %s.</p>' % enchants(),
    '<p class="legend"><b style="color:var(--gold2)">Onyxia&#39;s head</b> (quest Celebrating Good Times), dps against your list: %s.</p>' % onyxia(), "</div>",
    '<div class="panel">', '<h2>Pawn at 60, raids <span class="m">(attack power = 1)</span></h2>', '<table class="lad">',
    "<tr><th></th><th>Dps</th><th>Str</th><th>Agi</th><th>Int</th><th>Spell</th><th>Crit</th><th>Hit</th><th>Haste</th><th>Exp</th></tr>",
    pawn_tr("Yours", PA, 2), pawn_tr("Raid", PB, 6), "</table>",
    '<p class="legend">Spirit 0, Stamina 0. Crit, Hit, Haste and Expertise are per 1%. Hit counts only until the gear holds 2% (yours) or 6% (raid spec), then nothing. For raid gear only: page 4 stays the scale for levelling and dungeons. Import lines: docs/forever-addons.md.</p>',
    "</div>", "</div>"])

# --- page 6
CHAIN = [  # (n, quest, where, bring or do, you get, is hand-in)
 ("1", "An Earnest Proposition", "Deliana, Ironforge 43.6,52.7", "Bindings of Elements, 15 Winterspring Blood Samples, 20g", "<b>Bands</b> (pick of three wrists)", True),
 ("2&ndash;3", "A Supernatural Device; The Ectoplasmic Distiller", "Mux, Gadgetzan 52.5,27.2", "Delicate Arcanite Converter, 4 Greater Eternal Essence, 10 Stonescale Oil, 25 Volcanic Ash, 40g", "Mux&#39;s Quality Goods", False),
 ("4", "Hunting for Ectoplasm", "Silithus, Winterspring, Eastern Plaguelands", "12 ectoplasm in each: set the Distiller down, kill the ghosts beside it", "", False),
 ("5", "A Portable Power Source", "Burning Steppes 35.4,57.8", "Magma Core from Magma Lord Bokk (60, not elite)", "", False),
 ("6&ndash;7", "A Shifty Merchant; Return to Deliana", "Vi&#39;el, Winterspring 58.9,78.4", "buy the Fel Elemental Rod, %s; back to Mux, then to Deliana" % g(ROD), "", False),
 ("8", "Just Compensation", "Deliana", "Cord of Elements, Gauntlets of Elements", "<b>Fists + Girdle</b>", True),
 ("9", "In Search of Anthion", "Stratholme gate, Eastern Plaguelands 26.1,11.3", "use the Ghost Revealer, talk to the ghost", "", False),
 ("10&ndash;11", "Dead Man&#39;s Plea; Proof of Life", "Stratholme", "free Ysida at Baron Rivendare (Classic: a 45-minute run, unverified); back to Anthion", "Ysida&#39;s Satchel", False),
 ("12", "Anthion&#39;s Strange Request", "Anthion", "3 Dark Iron Bars, 20 Enchanted Leather, 3 Mooncloth, 4 Cured Rugged Hides", "", False),
 ("13&ndash;14", "Anthion&#39;s Old Friend; Falrin&#39;s Vendetta", "Falrin, Dire Maul Athenaeum", "25 Ogre Warbeads from ogres in Dire Maul or Blackrock Spire", "Beads of Ogre Might or Mojo", False),
 ("15", "The Instigator&#39;s Enchantment", "Falrin", "Jeering Spectre&#39;s Essence, 4 Dark Runes, 8 Large Brilliant Shards", "", False),
 ("16", "The Challenge", "Blackrock Depths, Ring of the Law", "plant the banner at the sentencing, kill Theldren&#39;s team; back to Anthion", "", False),
 ("17", "Anthion&#39;s Parting Words", "Deliana", "Boots, Kilt and Pauldrons of Elements", "<b>Treads + Spaulders</b> + Legplates", True),
 ("18&ndash;19", "Bodley&#39;s Unfortunate Fate; Three Kings of Flame", "Bodley, Blackrock Mountain, at the Spire door", "Incendicite (Lord Incendius), Ember (Emberseer), Ash (Executor Asharell, 62 elite), Hallowed Brazier (<span class=\"r\">Argent Dawn Honored</span>)", "", False),
 ("20&ndash;21", "Components of Importance; The Left Piece of Lord Valthalak&#39;s Amulet", "Purgation Isle; Scholomance", "Soul Ashes of the Banished (elite undead); summon and kill Kormok", "", False),
 ("22", "I See Alcaz Island In Your Future...", "Alcaz Island, Dustwallow", "20 Bloodkelp from the elite naga or the baskets", "", False),
 ("23&ndash;24", "More Components of Importance; The Right Piece", "Silithus, Hive&#39;Regal; lower Blackrock Spire", "Druidical Remains (elite silithid); summon and kill Mor Grayhoof", "a Bloodkelp Elixir", False),
 ("25", "Final Preparations", "Blackrock Spire", "40 Blackrock Bracers from the orcs, 1 Flask of Supreme Power", "", False),
 ("26&ndash;28", "Mea Culpa, Lord Valthalak; Return to Bodley; Back to the Beginning", "upper Blackrock Spire, The Beast&#39;s room", "summon and kill Lord Valthalak, use the amulet on the corpse; Bodley, then Deliana", "Brazier of Invocation", False),
 ("29", "Saving the Best for Last", "Deliana", "Coif of Elements, Vest of Elements", "<b>Chain</b> + Face", True)]
def chain_table():
    out = ['<table class="chain">', "<tr><th>#</th><th>Quest</th><th>Where</th><th>Bring or do</th><th>You get</th></tr>"]
    for n, q, wh, do, get, hand in CHAIN:
        out.append('<tr%s><td class="n">%s</td><td class="q">%s</td><td class="w">%s</td><td>%s</td><td class="get">%s</td></tr>' % (' class="hand"' if hand else "", n, q, wh, do, get))
    out.append("</table>"); return NL.join(out)
ad_line = "Honored for step 19 (the Hallowed Brazier). You: %s" % STANDING.get(AD, "?") + (", %s reputation to go" % format(REP_TO_HONORED[AD], ",") if AD in REP_TO_HONORED else "") + "."
P6 = NL.join(['<!-- ============ PAGE 6 : AT 60, THE TIER 0.5 CHAIN ============ -->', '<section class="page" id="p6">', "<header>",
  "  <h1>Dogg &middot; At 60 <small>the Tier 0.5 chain</small></h1>", '  <ul class="rules">',
  "    <li><b>Six pieces to get:</b> Bands, Fists, Girdle, Treads, Spaulders, Chain. At every hand-in take the pack named <b>Impact&#39;s</b> (Enhancement).</li>",
  "  </ul>", "</header>",
  '<div class="panel" style="padding:3px 8px">', chain_table(), "</div>",
  '<div class="strip">',
  '  <div class="panel"><p><b class="y">Level</b> &middot; 58 for every quest. You: %d on %s.</p></div>' % (LEVEL, dmy(SAVE_DAY)),
  '  <div class="panel"><p><b class="y">Argent Dawn</b> &middot; %s</p></div>' % ad_line,
  '  <div class="panel"><p><b class="y">Gold</b> &middot; about <b>%s</b> for the whole chain at your scan of %s (page 10). You held %s at %d.</p></div>' % (g(GRAND, short=True), dmy(SCAN_DAY), g(MONEY, short=True), LEVEL),
  '  <div class="panel"><p><b class="y">Guide</b> &middot; Guidelime chapter &quot;60 Tier 0.5: The Five Thunders&quot;. Raid spec and Pawn: page 9.</p></div>',
  "</div>",
  foot(6, "At 60", "Chain: QuestieDB Forever 1.1.13, Wowhead Forever quest pages and pack tooltips of 10 Dec. Not settled: whether Deliana sells a piece before its hand-in, the Baron timer, Lord Valthalak&#39;s group size."),
  "</section>", ""])

# --- page 10
def buy_table():
    out = ['<table class="shop">', "<tr><th>Stage</th><th>Buy</th><th>Need</th><th>Each</th><th>Total</th><th>Listed</th></tr>"]
    last = None
    for r in bill_rows:
        st = r["stage"]
        out.append('<tr%s><td class="st">%s</td><td class="nw">%s</td><td class="num">%s</td><td class="num">%s</td><td class="num">%s</td><td class="num m">%s</td></tr>' % (
            ' class="first"' if st != last else "", STAGE[st] if st != last else "", e(r["name"]), r["cnt"] if r["kind"] == "ah" else "",
            g(r["each"]) if r["kind"] == "ah" and r["each"] else "", g(r["total"]) if r["total"] else "?", format(r["listed"], ",") if r["listed"] else ""))
        last = st
    out.append("</table>"); return NL.join(out)
def stage_line():
    run = 0; parts = []
    for st in (1, 2, 3, 4, 5):
        run += stage_tot.get(st, 0); parts.append("%s <b>%s</b>" % (STAGE_LONG[st], g(run, short=True)))
    return " &rarr; ".join(parts)
FARM_X = {21928: ("Winterspring, frostsabers and bears", 2, ""), 22338: ("Burning Steppes, ash piles", 0, "every pile on the ground gives ash"),
          21937: ("Silithus (Distiller set down)", 2, ""), 21936: ("Winterspring (Distiller set down)", 2, ""), 21935: ("Eastern Plaguelands (Distiller set down)", 2, ""),
          21938: ("Burning Steppes 35,58", 1, " (60, not elite)"), 21982: ("Dire Maul North", 2, "; lower spire ogres ~3%"), 22224: ("Dire Maul West", 2, ""),
          21987: ("Blackrock Depths", 1, ""), 21988: ("upper spire", 1, ""), 279415: ("Burning Steppes 72,70", 1, " (62 elite)"),
          22229: ("Purgation Isle, Hillsbrad (elite)", 2, ""), 22094: ("Alcaz Island (elite naga)", 2, "; baskets always"),
          22226: ("Silithus, Hive'Regal (elite)", 2, ""), 22138: ("upper spire orcs", 2, "; lower spire under 1%")}
def farm_rows():
    rows = []
    for st, name, iid, cnt, wh, note in FARM:
        wh2, k, extra = FARM_X[iid]
        ch = (drop_txt(iid, k) if k else "") + extra
        rows.append((st, 1, name, cnt, wh2, ch.lstrip("; "), False))
    for st, name, iid, wh in ELEM:
        dr = droppers(iid, 2)
        a = aucdb.price(adb, aday, iid)
        if len(droppers(iid, 3)) == 1:
            r = dr[0]; where_ = "%s, %s" % (r["name"], wh); ch = "%s, about %d runs" % (pct(r["count"], r["outof"]), round(r["outof"] / r["count"]))
        else:
            where_ = wh; ch = ", ".join("%s %s" % (r["name"], pct(r["count"], r["outof"])) for r in dr)
        ch += "; or buy it" if a else "; binds on pickup"
        rows.append((st, 0, name, 1, where_, ch, True))
    rows.sort(key=lambda r: (r[0], r[1]))
    return rows
def farm_table():
    out = ['<table class="shop">', "<tr><th>Stage</th><th>Farm</th><th>Need</th><th>Where</th><th>Chance (Wowhead, counted over all kills)</th></tr>"]
    last = None
    for st, _o, name, cnt, wh, ch, el in farm_rows():
        out.append('<tr%s><td class="st">%s</td><td class="%s">%s</td><td class="num">%d</td><td class="nw">%s</td><td>%s</td></tr>' % (' class="first"' if st != last else "", str(st) if st != last else "", "nw el" if el else "nw", e(name), cnt, e(wh), e(ch)))
        last = st
    out.append("</table>"); return NL.join(out)
P10 = NL.join(['<!-- ============ PAGE 10 : TIER 0.5 SHOPPING ============ -->', '<section class="page" id="p10">', "<header>",
  "  <h1>Dogg &middot; Tier 0.5 shopping <small>what to buy, what to farm</small></h1>", '  <ul class="rules">',
  "    <li><b>Whole chain:</b> about %s (%s auction house, %s fees and vendors). You held %s at %d.</li>" % (g(GRAND, short=True), g(AH_TOTAL, short=True), g(FEE_TOTAL, short=True), g(MONEY, short=True), LEVEL),
  "  </ul>", "</header>", '<div style="display:grid;grid-template-columns:440px 1fr;gap:10px;min-height:0;align-items:start">',
  '<div class="panel" style="padding:4px 8px">', '<h2>Buy <span class="m">(lowest listing in your Auctionator scan of %s)</span></h2>' % dmy(SCAN_DAY), buy_table(),
  '<p class="legend">Spent by the end of each stage: %s.</p>' % stage_line(),
  '<p class="legend">Rod: the quest text says forty gold; Wowhead lists %s. Brazier: Wowhead lists %s.</p>' % (
      " to ".join(g(x, short=True) for x in sorted(set([min(ROD_WH), max(ROD_WH)]))), " to ".join(g(x, short=True) for x in sorted(set([min(BRAZ_WH), max(BRAZ_WH)])))),
  "</div>",
  '<div class="panel" style="padding:4px 8px">', '<h2>Farm <span class="m">(green = an Elements piece you hand in; upper and lower spire = Blackrock Spire)</span></h2>', farm_table(), "</div>", "</div>",
  foot(10, "Shopping", "Prices: Auctionator scan of %s (flask recipes got cheaper on 11 Dec). Chances: Wowhead Forever, %s; quest items should drop more often with the quest held (Classic, unverified). Steps: page 6." % (dmy(SCAN_DAY), dmy(PULL_DAY))),
  "</section>", ""])

P7 = page_gear(7, "p7", 1, ["Two-hander", "Head", "Neck", "Shoulders", "Cloak", "Chest"])
P8 = page_gear(8, "p8", 2, ["Wrists", "Hands", "Waist", "Legs", "Feet", "Rings"])
P9 = page_gear(9, "p9", 3, ["Trinkets", "Totem"], P9_EXTRA, small="trinkets, totem &middot; raid spec &middot; Pawn")

CSS = NL.join([
 "/* pages 6-10 */",
 "table.gear td{font-size:12.5px;padding:1px 6px;line-height:1.2}",
 "table.gear td.sl{font-weight:700;color:var(--yellow);width:80px;white-space:nowrap}",
 "table.gear td.it{width:232px}",
 "table.gear td.d{width:62px;white-space:nowrap;color:var(--muted)}",
 "table.gear td.ch{white-space:nowrap}",
 "table.gear td.wh{width:318px}",
 "table.gear td.nt{color:var(--muted)}",
 "table.gear tr.best td.it{color:var(--green);font-weight:600}",
 "table.gear tr.best td.d{color:var(--green)}",
 "table.gear tr.first td{border-top:1px solid var(--gold)}",
 "table.chain td{font-size:12.5px;padding:1px 6px;line-height:1.2}",
 "table.chain td.n{width:46px;color:var(--yellow);font-weight:700;white-space:nowrap}",
 "table.chain td.q{width:330px}",
 "table.chain td.w{width:262px;color:var(--muted)}",
 "table.chain td.get{width:186px;color:var(--green)}",
 "table.chain tr.hand td{background:#2a2218}",
 "table.shop td{font-size:12.5px;padding:1px 6px;line-height:1.2}",
 "table.shop td.num{text-align:right;white-space:nowrap}",
 "table.shop td.st{color:var(--yellow);font-weight:700;white-space:nowrap}",
 "table.shop td.el{color:var(--green)}",
 "table.shop td.nw{white-space:nowrap}",
 "table.shop tr.first td{border-top:1px solid var(--line)}"])

# ---------------------------------------------------------------- write
raw = open(src_in, "rb").read()
assert raw.count(b"\r") == 0 and all(x < 128 for x in raw)
t = raw.decode("ascii")
def once(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:60])
    t = t.replace(a, b)
for n in range(1, 6): once("Page %d of 5" % n, "Page %d of 10" % n)
once(".foot{margin-top:auto", CSS + NL + ".foot{margin-top:auto")
once('<td class="note">At 60: 34 / 6 / 11.</td>', '<td class="note">At 60: 34 / 6 / 11. Raid spec: page 9.</td>')
once("Copy-paste lines: docs/forever-addons.md.</p>", "Copy-paste lines: docs/forever-addons.md. Raids at 60: page 9.</p>")
tail = "</section>" + NL + NL + "</body>"
once(tail, "</section>" + NL + NL + NL.join([P6, P7, P8, P9, P10]) + NL + "</body>")
out = t.encode("ascii")   # fails on any non-ASCII character
open(src_out, "wb").write(out)
print("wrote", src_out, len(out), "bytes; lines", out.count(b"\n"), "| gear rows", len(ROWS_A), "| pages", t.count('<section class="page"'))
