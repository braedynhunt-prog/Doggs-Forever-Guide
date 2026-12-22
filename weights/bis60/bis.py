"""
Level-60 gear search for the 2H Enhancement shaman on the wowsims/forever simulator (9 Dec 2026).

Run from the repo root, isolated because it reads downloaded files:
    python -I weights/bis60/bis.py pool                     candidate pools per slot -> results-<TAG>/pools.json
    python -I weights/bis60/bis.py base A|B pre|raid        sim the build's starting set
    python -I weights/bis60/bis.py screen A|B pre|raid      every candidate swapped into the starting set
    python -I weights/bis60/bis.py ascend A|B pre|raid      slot-by-slot improvement from the mode's starts
    python -I weights/bis60/bis.py screen2 A|B raid         the whole pool again, on the best set of that search
    python -I weights/bis60/bis.py ascend2 A|B raid         a second improvement round from that set
    python -I weights/bis60/bis.py enchants A|B pre|raid    enchant alternatives on the best set
    python -I weights/bis60/bis.py final A|B pre|raid       best set at a high count, runners-up, left-out items
    python -I weights/bis60/bis.py weights A|B pre|raid     stat weights at the best set

Two modes since 21 Dec 2026 (the simulator holds raid loot since v1.0.37):
    pre    raid drops stay out of the search. It starts from the finished set of the 9 Dec run (results/final_<build>.json,
           v1.0.36): the whole pool is screened on that set and searched once from it.
    raid   raid drops count. Three starts and a full-set start, a second screening and a second round, as on 9 Dec.
Results go to results-<TAG>/<mode>/; the pools, the tooltip check and the sim cache are shared in results-<TAG>/.
The 9 Dec results (results/, v1.0.36) are not written to.

The simulator (program, item database, default setup) is pinned under tooling/wowsims/<TAG>/ (not committed;
tag and checksum in tooling/sources.json). Records: docs/bis-60-2026-12-09.md, docs/bis-60-2026-12-21.md.
"""
import sys, json, os, re, subprocess, hashlib, itertools, math
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TAG = "v1.0.115"
ROOT = Path(__file__).resolve().parents[2]
SIMDIR = ROOT / "tooling" / "wowsims" / TAG
EXE = SIMDIR / "bin" / "wowsimcli.exe"
DB = SIMDIR / "repo" / "assets" / "database" / "db.json"
DEFAULTS = SIMDIR / "repo" / "ui" / "specs" / "shaman" / "enhancement" / "defaults.siml"
HERE = Path(__file__).resolve().parent
PREV = HERE / "results"                 # the 9 Dec run on v1.0.36; read for the pre-raid start, never written
BASE = HERE / ("results-" + TAG)        # shared by both modes: pools.json, tooltip_requirements.json, cache.jsonl
MODE = "raid"
OUT = BASE / MODE                       # set_mode() moves it
WORK = PREV / "work"                    # the generated setup files (ignored by git)
CACHE = BASE / "cache.jsonl"

def set_mode(mode):
    global MODE, OUT
    if mode not in ("pre", "raid"): raise SystemExit("mode is pre or raid, not " + repr(mode))
    MODE, OUT = mode, BASE / mode
NL = chr(10)
BT = chr(96)

SLOTS = ["head", "neck", "shoulder", "back", "chest", "wrist", "hands", "waist", "legs", "feet",
         "finger1", "finger2", "trinket1", "trinket2", "main_hand", "off_hand", "ranged"]
GROUPS = {1: "head", 2: "neck", 3: "shoulder", 4: "back", 5: "chest", 6: "wrist", 7: "hands", 8: "waist",
          9: "legs", 10: "feet", 11: "finger", 12: "trinket", 13: "main_hand", 14: "ranged"}
GROUP_SLOTS = {"finger": ["finger1", "finger2"], "trinket": ["trinket1", "trinket2"]}
GROUP_ORDER = ["main_hand", "head", "neck", "shoulder", "back", "chest", "wrist", "hands", "waist", "legs", "feet",
               "finger", "trinket", "ranged"]

# Talents. A = Braedyn's sheet at 60 (34 / 6 / 11: Convection 5, Elemental Devastation 1; Thundering Strikes 5,
# Ancestral Knowledge 2, Mental Dexterity 3, Elemental Weapons 3, Shamanistic Focus, Anticipation 1, Flurry 5,
# Stormstrike, Improved Ghost Wolf 2, Spirit Weapons, Mental Quickness 2, Improved Stormstrike 2, Maelstrom Weapon 5,
# Rage of the Farseer; Improved Healing Wave 2, Tidal Focus 5, Mindfulness 3, Water Shield), written in the order of
# ui/sim/talents/trees/shaman.json. B = the simulator's standard build, as defaults.siml has it.
TALENTS = {"A": "501-052030311051212251-253000001", "B": "053303102-055030110051212151-01"}

# The simulator's own "Pre-BiS" stat weights (ui/specs/shaman/enhancement/presets.ts), by Stat index. Used only to
# cut a slot's pool to a size worth simming; nothing is ranked by them.
EP = {0: 2.2, 1: 1.54, 3: 2.21, 13: 0.28, 14: 1.0, 17: 7.7, 18: 2.91, 19: 2.52, 21: 5.02, 20: 0.39, 5: 1.38,
      7: 0.69, 10: 0.69, 12: 3.09}
EP_MH_DPS = 14.44

# Vendors whose items carry no pvp/rep tag in the database. Prices read on the Wowhead Forever NPC pages, 9 Dec 2026.
VENDORS = {
    230319: ("vendor-gold", "Deliana, Ironforge (gold)"),
    227853: ("vendor-reals", "Pix Xizzix, Stranglethorn (Tarnished Undermine Reals)"),
    256629: ("vendor-beads", "Dala Fairmaw, Mount Hyjal (Deadwood Tribal Beads)"),
    14846: ("vendor-darkmoon", "Lhara, Darkmoon Faire"),
    13216: ("out", "Alterac Valley reputation vendor"), 13217: ("out", "Alterac Valley reputation vendor"),
    13218: ("out", "Alterac Valley reputation vendor"), 13219: ("out", "Alterac Valley reputation vendor"),
    14753: ("out", "Warsong Gulch reputation vendor"),
    230317: ("horde", "Mokvar, Orgrimmar"), 14754: ("horde", "Kelm Hargunth"),
}
RAID_QUESTS = {7496, 7491}   # the Onyxia head hand-ins
# Raid epics of v1.0.115 that carry no source in the simulator's data (item level 65 to 75, ids 266151-286014, none of
# them in the v1.0.36 data). Live tooltips read 21 Dec 2026: all bind when picked up, level 60, no profession.
RAID_NO_SOURCE = {279503, 279499, 280573, 278990, 278987, 278978, 278972, 278948, 278946, 278925, 278924, 278923, 278922,
                  278917, 278913, 278655, 278608, 278476, 278448, 278444, 278441, 278408, 266153, 278975, 278971, 278945,
                  278943, 278941, 278940, 278937, 278671, 266152, 266151}
# Wear limits the search keeps (db.json limitCategory / limitQuantity). Category 708 is "Artisan's Tier", the crafted
# Spiritcaller pieces: the data says 2 at once, the live tooltip of 21 Dec says "Unique-Equipped: Artisan's Tier (1)".
# The search keeps the tooltip's 1; the two-piece case is tested by itself (sets21.py).
LIMIT_OVERRIDE = {708: 1}
PROFESSIONS = {1: "Alchemy", 2: "Blacksmithing", 3: "Enchanting", 4: "Engineering", 8: "Leatherworking", 11: "Tailoring"}
HAS_PROFESSIONS = {8, 10}    # Leatherworking, Skinning (his save file, 9 Dec 2026)

_db = None
def db():
    global _db
    if _db is None:
        _db = json.load(open(DB, encoding="utf-8"))
        _db["_items"] = {i["id"]: i for i in _db["items"]}
        _db["_zones"] = {z["id"]: z["name"] for z in _db["zones"]}
        _db["_npcs"] = {n["id"]: n["name"] for n in _db["npcs"]}
        _db["_suffix"] = {s["id"]: s for s in _db["randomSuffixes"]}
    return _db

def scaling(i):
    opts = i.get("scalingOptions", {})
    return opts.get("0") or (next(iter(opts.values())) if opts else {})

def ilvl(i): return scaling(i).get("ilvl", 0)

def item_stats(i, suffix=0):
    sc = scaling(i)
    st = {int(k): float(v) for k, v in sc.get("stats", {}).items()}
    if suffix:
        pts = sc.get("randPropPoints", 0)
        row = db()["_suffix"][suffix]
        for idx, v in enumerate(row["stats"] if "stats" in row else row["unitStats"]["stats"]):   # v1.0.36 / v1.0.115
            if v: st[idx] = st.get(idx, 0.0) + math.floor(pts * v / 10000.0)
    return st

def ep_of(i, suffix=0):
    st = item_stats(i, suffix)
    e = sum(EP.get(k, 0.0) * v for k, v in st.items())
    if i.get("type") == 13: e += EP_MH_DPS * scaling(i).get("unroundedDps", 0.0)
    return e

def usable(i):
    ca = i.get("classAllowlist")
    if ca and 7 not in ca: return False
    if i.get("reqLvl", 0) > 60: return False
    t = i.get("type")
    if t in (1, 3, 5, 6, 7, 8, 9, 10): return i.get("armorType") in (1, 2, 3)
    if t in (2, 4, 11, 12): return True
    if t == 13: return i.get("handType") == 4 and i.get("weaponType") in (1, 4, 8)   # 2H axe, 2H mace, staff
    if t == 14: return i.get("rangedWeaponType") == 8                                 # totem
    return False

def classify(i):
    """(class, label). class: dungeon quest crafted world vendor-* raid unknown | out horde."""
    d = db()
    srcs = i.get("sources", [])
    kinds = set(k for s in srcs for k in s)
    if "pvp" in kinds or "rep" in kinds:
        return "out", "PvP or reputation reward"
    found = []
    for s in srcs:
        if "drop" in s:
            dr = s["drop"]
            zone = d["_zones"].get(dr.get("zoneId"), "?")
            who = d["_npcs"].get(dr.get("npcId")) or dr.get("otherName") or "?"
            diff = dr.get("difficulty")
            cls = "raid" if diff == 2 else ("dungeon" if diff == 1 else "world")
            found.append((cls, f"{who}, {zone}"))
        elif "quest" in s:
            q = s["quest"]
            if q.get("faction") == 2: found.append(("horde", "Horde quest")); continue
            cls = "raid" if q.get("id") in RAID_QUESTS else "quest"
            found.append((cls, f"quest {q.get('name')} ({q.get('id')})"))
        elif "crafted" in s:
            p = s["crafted"].get("profession")
            found.append(("crafted", f"crafted, {PROFESSIONS.get(p, 'profession ' + str(p))}"))
        elif "soldBy" in s:
            sb = s["soldBy"]
            cls, lab = VENDORS.get(sb["npcId"], ("vendor-unknown", f"{sb.get('npcName')} ({sb['npcId']})"))
            found.append((cls, lab))
    if not found:
        if i["id"] in RAID_NO_SOURCE: return "raid", "raid drop (boss not in the simulator's data)"
        if i.get("randomSuffixOptions"): return "world", "world drop (random suffix; no source in the simulator's data)"
        return "unknown", "no source in the simulator's data"
    order = ["dungeon", "quest", "crafted", "world", "vendor-gold", "vendor-reals", "vendor-beads", "vendor-darkmoon",
             "vendor-unknown", "raid", "out", "horde"]
    found.sort(key=lambda f: order.index(f[0]))
    best = found[0][0]
    labels = []
    for c, l in found:
        if c == best and l not in labels: labels.append(l)
    return best, "; ".join(labels[:3]) + (" ..." if len(labels) > 3 else "")

# Items the simulator's data would let through but he cannot get, found while vetting the screening (9 Dec 2026).
EXCLUDE = {284716: "Band of the Better Half: no source in the simulator's data and none on its Wowhead Forever page",
           286014: "Ravenlock's War Horn: its only effect summons a helper against one boss (live tooltip, 21 Dec 2026)"}

def tooltip_block(i):
    """A reason the live tooltip gives against the item (weights/bis60/reqcheck.py), or ''. The database holds no
    'Requires Engineering' for trinkets such as the Gnomish Battle Chicken, and does not say how an item binds."""
    f = BASE / "tooltip_requirements.json"
    if not f.exists(): return ""
    global _tips
    try: _tips
    except NameError: _tips = json.load(open(f, encoding="utf-8"))["items"]
    t = _tips.get(str(i["id"]))
    if not t: return ""
    mine = ("Leatherworking", "Skinning")
    need = [r for r in t.get("requires", []) if not r.startswith(mine)]
    if need: return "requires " + ", ".join(need)
    if t.get("classes") and "Shaman" not in t["classes"]: return "classes: " + t["classes"]
    profs = [s["crafted"].get("profession") for s in i.get("sources", []) if "crafted" in s]
    if t.get("binds") == "picked up" and profs and not any(p in HAS_PROFESSIONS for p in profs):
        return "binds when picked up and is made with " + ", ".join(PROFESSIONS.get(p, str(p)) for p in profs)
    return ""

def build_pools(min_ilvl=50, top_n=25):
    d = db()
    pools = {g: [] for g in GROUP_ORDER}
    left_out = {g: [] for g in GROUP_ORDER}
    blocked = []
    for i in d["items"]:
        if i.get("phase") != 1 or not usable(i): continue
        if i["id"] in EXCLUDE:
            blocked.append((i["name"], EXCLUDE[i["id"]])); continue
        why = tooltip_block(i)
        if why:
            if ilvl(i) >= 40: blocked.append((i["name"], why))
            continue
        g = GROUPS[i["type"]]
        floor = 40 if g in ("trinket", "ranged") else min_ilvl
        if ilvl(i) < floor: continue
        cls, label = classify(i)
        if cls == "horde": continue
        rp = i.get("requiredProfession")
        if rp and rp not in HAS_PROFESSIONS: continue
        sufs = i.get("randomSuffixOptions") or [0]
        cands = []
        for sfx in sufs:
            cands.append(dict(id=i["id"], name=i["name"], suffix=sfx,
                              suffix_name=(d["_suffix"][sfx]["name"] if sfx else ""), ilvl=ilvl(i), ep=round(ep_of(i, sfx), 1),
                              cls=cls, src=label, unique=bool(i.get("unique")), set=i.get("setName", ""),
                              bind=i.get("bindType", 0),
                              effect=bool(i.get("itemEffects")), req_prof=rp or 0, quality=i.get("quality", 0)))
        cands.sort(key=lambda c: -c["ep"])
        cands = cands[:2]           # the two best suffixes of a random-suffix item
        (left_out if cls == "out" else pools)[g].extend(cands)
    out = {}
    for g in GROUP_ORDER:
        for name, src in (("pool", pools), ("left_out", left_out)):
            c = sorted(src[g], key=lambda c: -c["ep"])
            if g in ("main_hand", "trinket", "ranged"):
                keep = c if name == "pool" else c[:12]
            elif name == "left_out":
                keep = c[:8]
            else:
                # raid drops and the rest are cut apart, so that neither crowds the other out of the slot
                keep = []
                for part in ([x for x in c if x["cls"] != "raid"], [x for x in c if x["cls"] == "raid"]):
                    keep += part[:top_n] + [x for x in part[top_n:] if (x["effect"] or x["set"]) and x["ilvl"] >= 55]
                keep.sort(key=lambda c: -c["ep"])
            out.setdefault(g, {})[name] = keep
            out[g][name + "_total"] = len(c)
    out["_blocked"] = sorted(set(blocked))
    return out

# ------------------------------------------------------------------------------------------------------------------
# Setup files and sims
# ------------------------------------------------------------------------------------------------------------------
def default_gear():
    """slot -> spec dict, from the simulator's default setup (item ids read through `siml parse -json`)."""
    p = subprocess.run([str(EXE), "siml", "parse", "-json", str(DEFAULTS)], capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0: raise SystemExit("siml parse failed: " + p.stderr[:400])
    items = json.loads(p.stdout)["player"]["equipment"]["items"]
    return {slot: dict(spec) for slot, spec in zip(SLOTS, items) if spec}

def setup_text(build, gear, iterations, seed=20261209, bonus=None, consumables=True):
    """defaults.siml with: the build's talents, his professions, no weapon-swap set, no Engineering explosives,
    the given gear by item id, a fixed count and seed."""
    src = open(DEFAULTS, encoding="utf-8").read().replace(chr(13), "")
    lines = src.split(NL)
    out, section = [], ""
    for ln in lines:
        m = re.match(r"^([a-z_]+):\s*$", ln) or re.match(r'^(group) ".*":\s*$', ln)
        if m:
            section = m.group(1)
            if section == "item_swap": continue
            out.append(ln)
            if section == "gear":
                for slot in SLOTS:
                    spec = gear.get(slot)
                    if not spec: continue
                    js = {"id": spec["id"]}
                    if spec.get("randomSuffix"): js["randomSuffix"] = spec["randomSuffix"]
                    if spec.get("enchant"): js["enchant"] = spec["enchant"]
                    out.append(f"  {slot:10s} {BT}{json.dumps(js)}{BT}")
                if bonus:
                    out.append("  bonus_stats(" + bonus + ")")
                else:
                    out.append("  bonus_stats()")
            continue
        if section == "gear": continue          # the shipped rows, bonus_stats() and enable_item_swap
        if section == "item_swap": continue
        if ln.startswith("talents "):
            out.append(f'talents "{TALENTS[build]}"'); continue
        if section == "settings" and ln.strip().startswith("profession1"):
            out.append("  profession1 skinning"); continue
        if section == "settings" and ln.strip().startswith("profession2"):
            out.append("  profession2 leatherworking"); continue
        if section == "consumables":
            if not consumables:
                continue
            if ln.strip().startswith("explosive "): continue
            if ln.strip().startswith("extra "):
                ln = ln.replace("goblin_sapper_charge, ", "")
        out.append(ln)
    text = NL.join(out).rstrip() + NL + NL + "sim:" + NL + f"  iterations {iterations}" + NL + f"  fixed_rng_seed {seed}" + NL
    return text

_cache = None
def cache():
    global _cache
    if _cache is None:
        _cache = {}
        if CACHE.exists():
            for ln in open(CACHE, encoding="utf-8"):
                if ln.strip():
                    try: r = json.loads(ln)
                    except ValueError: continue      # a line cut by two runs writing at once; that sim is run again
                    _cache[r["key"]] = r
    return _cache

def sim(build, gear, iterations, **kw):
    """-> dict(dps, stdev, n, se). Cached by the setup text."""
    text = setup_text(build, gear, iterations, **kw)
    key = hashlib.sha1((TAG + text).encode("utf-8")).hexdigest()
    c = cache()
    if key in c: return c[key]
    WORK.mkdir(parents=True, exist_ok=True)
    f_in, f_out = WORK / (key[:16] + ".siml"), WORK / (key[:16] + ".json")
    open(f_in, "w", encoding="utf-8", newline=NL).write(text)
    p = subprocess.run([str(EXE), "sim", "--infile", str(f_in), "--outfile", str(f_out)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode != 0 or not f_out.exists():
        raise SystemExit(f"sim failed ({p.returncode}) for {f_in}:{NL}{p.stderr[:1500]}")
    res = json.load(open(f_out, encoding="utf-8"))
    # An item id the database does not hold gives exit code 0 and a result with no metrics (checked 9 Dec 2026).
    if res is None or res.get("error") or not res.get("raidMetrics"):
        raise SystemExit(f"sim gave no result for {f_in} (an unknown item id does this): {json.dumps((res or {}).get('error'))[:800]}")
    m = res["raidMetrics"]["dps"]
    n = res.get("iterationsDone", iterations)
    r = dict(key=key, dps=m["avg"], stdev=m["stdev"], n=n, se=m["stdev"] / math.sqrt(max(1, n)), warn=p.stderr.strip()[:300])
    with open(CACHE, "a", encoding="utf-8", newline=NL) as fh: fh.write(json.dumps(r) + NL)
    c[key] = r
    f_out.unlink()   # the full result is large; the setup file stays as the record of what was simmed
    return r

def spec_of(cand, slot, base_gear):
    """A candidate in a slot, keeping the enchant the slot carries in base_gear."""
    s = {"id": cand["id"]}
    if cand.get("suffix"): s["randomSuffix"] = cand["suffix"]
    ench = (base_gear.get(slot) or {}).get("enchant")
    if ench: s["enchant"] = ench
    return s

def load(name):
    return json.load(open(OUT / name, encoding="utf-8"))

def save(name, obj, folder=None):
    folder = folder or OUT
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / name, "w", encoding="utf-8", newline=NL) as fh:
        json.dump(obj, fh, indent=1); fh.write(NL)

def load_pools():
    return json.load(open(BASE / "pools.json", encoding="utf-8"))

def prev_final(build):
    """The finished set of the 9 Dec run (v1.0.36), enchants included. Every id must still be in the database."""
    gear = json.load(open(PREV / f"final_{build}.json", encoding="utf-8"))["gear"]
    missing = [s["id"] for s in gear.values() if s["id"] not in db()["_items"]]
    if missing: raise SystemExit(f"9 Dec set of build {build}: ids not in the {TAG} database: {missing}")
    return {slot: dict(spec) for slot, spec in gear.items()}

def valid(gear):
    """False when the set wears a unique item twice or more pieces of a limit category than may be worn at once."""
    d = db()["_items"]
    for slots in GROUP_SLOTS.values():
        a, b = gear.get(slots[0]), gear.get(slots[1])
        if a and b and a["id"] == b["id"]:
            if d[a["id"]].get("unique") or a.get("randomSuffix", 0) == b.get("randomSuffix", 0): return False
    count = {}
    for spec in gear.values():
        it = d[spec["id"]]
        cat = it.get("limitCategory")
        if cat:
            count[cat] = count.get(cat, 0) + 1
            if count[cat] > LIMIT_OVERRIDE.get(cat, it.get("limitQuantity") or 1): return False
    return True

def name_of(spec):
    if not spec: return "-"
    d = db()
    n = d["_items"][spec["id"]]["name"]
    if spec.get("randomSuffix"): n += " " + d["_suffix"][spec["randomSuffix"]]["name"]
    return n

def start_gear(pools):
    """The simulator's default set, with the pieces that are left out by his choice replaced by the best allowed
    candidate of the slot (by the pre-filter weights; the search then replaces them properly)."""
    gear = default_gear()
    d = db()
    used = set()
    for slot in SLOTS:
        spec = gear.get(slot)
        if not spec: continue
        cls, _ = classify(d["_items"][spec["id"]])
        g = GROUPS[d["_items"][spec["id"]]["type"]]
        if cls in ("out", "horde") or (cls == "raid" and MODE == "pre"):
            for c in pools[g]["pool"]:
                if c["cls"] == "raid" and MODE == "pre": continue
                if c["id"] in used or (c["unique"] and any((gear.get(s) or {}).get("id") == c["id"] for s in SLOTS)): continue
                g2 = dict(gear); g2[slot] = spec_of(c, slot, gear)
                if not valid(g2): continue
                gear = g2; used.add(c["id"]); break
        used.add(gear[slot]["id"])
    return gear

def spiritcaller_gear(gear):
    """gear with the six raid pieces of The Spiritcaller's Rage (the Enhancement tier set) in their slots."""
    out = dict(gear)
    for i in db()["items"]:
        if i.get("setName") == "The Spiritcaller's Rage" and classify(i)[0] == "raid":
            slot = GROUPS[i["type"]]
            out[slot] = spec_of(dict(id=i["id"], suffix=0), slot, out)
    return out

def allowed_ids(pools):
    return {g: {(c["id"], c.get("suffix", 0)) for c in pools[g]["pool"]} for g in GROUP_ORDER}

def conflicts(gear, slot, cand):
    """cand in slot would break a wear rule: a unique item worn twice, or a limit category over its count."""
    g2 = dict(gear); g2[slot] = spec_of(cand, slot, gear)
    return not valid(g2)

def fmt(r): return f"{r['dps']:8.1f} +-{1.96 * r['se']:4.1f}"

# ------------------------------------------------------------------------------------------------------------------
# Commands
# ------------------------------------------------------------------------------------------------------------------
def cmd_pool():
    pools = build_pools()
    save("pools.json", pools, BASE)
    print("slot        simmed  of allowed | left out (pvp/rep) kept of")
    for g in GROUP_ORDER:
        p = pools[g]
        print(f"{g:10s} {len(p['pool']):6d}  {p['pool_total']:6d}     | {len(p['left_out']):4d} {p['left_out_total']:5d}")
    d = db()
    for g in GROUP_ORDER:
        raid = sum(1 for c in pools[g]["pool"] if c["cls"] == "raid")
        print(f"   {g:10s} raid drops {raid:4d}, other {len(pools[g]['pool']) - raid:4d}")
    print(NL + "The simulator's default set:")
    for slot, spec in default_gear().items():
        cls, lab = classify(d["_items"][spec["id"]])
        g = GROUPS[d["_items"][spec["id"]]["type"]]
        where = "in pool" if any(c["id"] == spec["id"] for c in pools[g]["pool"]) else ("left out" if cls == "out" else "NOT IN POOL")
        print(f"  {slot:10s} {name_of(spec):38s} {cls:14s} {where:12s} {lab}")
    kinds = {}
    for g in GROUP_ORDER:
        for c in pools[g]["pool"]: kinds[c["cls"]] = kinds.get(c["cls"], 0) + 1
    print(NL + "simmed candidates by source class:", kinds)
    print(NL + "kept out by a tooltip requirement or a missing source:")
    for name, why in pools["_blocked"]: print(f"  {name}: {why}")

def first_gear(build, pools):
    """The set the first screening and search of the mode start from."""
    return prev_final(build) if MODE == "pre" else start_gear(pools)

def cmd_base(build, iterations=12500):
    pools = load_pools()
    gear = first_gear(build, pools)
    if not valid(gear): raise SystemExit("the start set breaks a wear limit")
    r = sim(build, gear, iterations)
    print(f"build {build} start set: {fmt(r)} dps  (n {r['n']})  {r['warn']}")
    for slot in SLOTS:
        if gear.get(slot): print(f"  {slot:10s} {name_of(gear[slot])}")
    save(f"start_{build}.json", gear)

def cmd_screen(build, iterations=4000, second=False):
    if second: iterations = 3000
    """second=True: screen the whole pool again on the first search's best set, so the candidates the second
    search tries do not depend on the set the first screening happened to start from."""
    pools = load_pools()
    if second:
        asc = load(f"ascend_{build}.json")
        gear = dict(asc["results"][asc["best"]]["gear"])
    else:
        gear = first_gear(build, pools)
    out_name = f"screen2_{build}.json" if second else f"screen_{build}.json"
    base = sim(build, gear, iterations)
    print(f"build {build} [{MODE}] {'best set of the first search' if second else 'start set'} at n={iterations}: {fmt(base)}")
    res = {}
    for g in GROUP_ORDER:
        slot = GROUP_SLOTS.get(g, [g])[-1]      # rings and trinkets are screened in the second slot
        rows = []
        for which in ("pool", "left_out"):
            for c in pools[g][which]:
                if MODE == "pre" and c["cls"] == "raid": continue
                if conflicts(gear, slot, c): continue
                g2 = dict(gear); g2[slot] = spec_of(c, slot, gear)
                r = sim(build, g2, iterations)
                rows.append(dict(c, dps=r["dps"], se=r["se"], delta=r["dps"] - base["dps"], which=which))
        rows.sort(key=lambda x: -x["dps"])
        res[g] = rows
        cur = name_of(gear[slot])
        print(f"{NL}{g} (start: {cur}) - top 8 of {len(rows)}")
        for x in rows[:8]:
            tag = "  LEFT OUT" if x["which"] == "left_out" else ""
            print(f"   {x['delta']:+7.1f}  {x['name']} {x['suffix_name']:16s} ilvl {x['ilvl']}  [{x['cls']}] {x['src'][:60]}{tag}")
        save(out_name, dict(base=base, gear=gear, slots=res))

def best_in_slot(build, gear, g, cands, iterations, cur_r):
    """Try candidates in group g on gear. -> (gear, result, changed)."""
    best_gear, best_r, changed = gear, cur_r, False
    slots = GROUP_SLOTS.get(g, [g])
    if len(slots) == 1:
        slot = slots[0]
        for c in cands:
            if (gear.get(slot) or {}).get("id") == c["id"] and (gear.get(slot) or {}).get("randomSuffix", 0) == c.get("suffix", 0): continue
            g2 = dict(gear); g2[slot] = spec_of(c, slot, gear)
            if not valid(g2): continue
            r = sim(build, g2, iterations)
            if r["dps"] - best_r["dps"] > 2.0 * math.hypot(r["se"], best_r["se"]):
                best_gear, best_r, changed = g2, r, True
    else:
        for a, b in itertools.combinations_with_replacement(cands, 2):
            if a["id"] == b["id"] and (a["unique"] or a.get("suffix", 0) == b.get("suffix", 0)): continue
            g2 = dict(gear); g2[slots[0]] = spec_of(a, slots[0], gear); g2[slots[1]] = spec_of(b, slots[1], gear)
            if not valid(g2): continue
            if {(g2[s]["id"], g2[s].get("randomSuffix", 0)) for s in slots} == {(gear[s]["id"], gear[s].get("randomSuffix", 0)) for s in slots}: continue
            r = sim(build, g2, iterations)
            if r["dps"] - best_r["dps"] > 2.0 * math.hypot(r["se"], best_r["se"]):
                best_gear, best_r, changed = g2, r, True
    return best_gear, best_r, changed

# The Strength pieces of the set (db.json, 9 Dec 2026): Face, Spaulders, Chain, Bands, Fists, Girdle, Legplates, Treads.
# The Intellect and healing pieces (227001-227016) carry the same set name and count toward the same bonuses.
FIVE_THUNDERS_8 = {"head": 227021, "shoulder": 227019, "chest": 227024, "wrist": 227017, "hands": 227022, "waist": 227018,
                   "legs": 227020, "feet": 227023}

def latest(build, stem):
    """The second-round file when it exists (screen2_, ascend2_), else the first."""
    return load(f"{stem}2_{build}.json") if (OUT / f"{stem}2_{build}.json").exists() else load(f"{stem}_{build}.json")

def cmd_ascend(build, iterations=12500, top_k=6, second=False):
    scr = load(f"screen2_{build}.json" if second else f"screen_{build}.json")
    pools = load_pools()
    allow = allowed_ids(pools)
    by_key = {g: {(x["id"], x.get("suffix", 0)): x for x in pools[g]["pool"]} for g in GROUP_ORDER}
    # pre mode: raid drops stay out of the search. Rings and trinkets get two more candidates, they are tried as pairs.
    tops = {g: [x for x in rows if x["which"] == "pool" and (MODE == "raid" or x["cls"] != "raid")
                and (x["id"], x.get("suffix", 0)) in allow[g]][:top_k + (2 if g in GROUP_SLOTS else 0)]
            for g, rows in scr["slots"].items()}
    d = db()
    # the screening's start set, minus pieces that were ruled out after it ran
    start = dict(scr["gear"])
    for g in GROUP_ORDER:
        for slot in GROUP_SLOTS.get(g, [g]):
            spec = start.get(slot)
            if spec and (spec["id"], spec.get("randomSuffix", 0)) not in allow[g]:
                worn = {s["id"] for s in start.values()}
                repl = next(x for x in tops[g] if x["id"] not in worn)
                print(f"start set: {name_of(spec)} is ruled out, {repl['name']} takes its place")
                start[slot] = spec_of(repl, slot, start)
    scr["gear"] = start
    starts = {"default": dict(scr["gear"])}
    greedy = dict(scr["gear"])
    for g in GROUP_ORDER:
        slots = GROUP_SLOTS.get(g, [g])
        picks = tops[g]
        if not picks: continue
        if len(slots) == 1:
            greedy[slots[0]] = spec_of(picks[0], slots[0], greedy)
        else:
            a = picks[0]
            b = next((x for x in picks[1:] if x["id"] != a["id"] or not a["unique"]), None)
            greedy[slots[0]] = spec_of(a, slots[0], greedy)
            if b: greedy[slots[1]] = spec_of(b, slots[1], greedy)
    if MODE == "pre":
        # one round from the 9 Dec finished set, which the screening ran on
        starts = {"9dec-final": dict(scr["gear"])}
    elif second:
        starts = {"first-best": dict(scr["gear"])}
    else:
        if valid(greedy): starts["greedy"] = greedy
        else: print("the best-of-each-slot set breaks a wear limit and is not used as a start")
        # the pre-raid set: this run's when it is finished, else the 9 Dec one
        f = BASE / "pre" / f"enchants_{build}.json"
        starts["pre-raid"] = json.load(open(f, encoding="utf-8"))["gear"] if f.exists() else prev_final(build)
        print("pre-raid start: " + ("this run's finished pre-raid set" if f.exists() else "the 9 Dec finished set"))
        # the tier set whole: a slot-by-slot search cannot walk into a five-piece bonus
        starts["spiritcaller-6"] = spiritcaller_gear(scr["gear"])
    results = {}
    for sname, gear in starts.items():
        if not valid(gear): raise SystemExit(f"start {sname} breaks a wear limit")
        cur = sim(build, gear, iterations)
        print(f"{NL}== build {build} [{MODE}], start {sname}: {fmt(cur)}")
        for rnd in range(1, 6):
            any_change = False
            for g in GROUP_ORDER:
                cands = list(tops[g])
                if g in GROUP_SLOTS:
                    # The worn pair are candidates too. The screening puts each ring and trinket into the second slot,
                    # so the piece worn in the first slot is in no screening row; without this line the pair search
                    # could only drop it (found 21 Dec: a raid ring pair that a runner-up beat by 5.6).
                    have = {(c["id"], c.get("suffix", 0)) for c in cands}
                    for s in GROUP_SLOTS[g]:
                        k = (gear[s]["id"], gear[s].get("randomSuffix", 0))
                        if k not in have and k in by_key[g]: cands.append(by_key[g][k]); have.add(k)
                gear, cur, changed = best_in_slot(build, gear, g, cands, iterations, cur)
                if changed:
                    any_change = True
                    print(f"   pass {rnd} {g:10s} -> " + " + ".join(name_of(gear[s]) for s in GROUP_SLOTS.get(g, [g])) + f"   {fmt(cur)}")
            if not any_change: break
        results[sname] = dict(gear=gear, dps=cur["dps"], se=cur["se"])
        print(f"   end: {fmt(cur)}")
    best = max(results, key=lambda k: results[k]["dps"])
    print(f"{NL}best start for build {build}: {best}  {results[best]['dps']:.1f}")
    save(f"ascend2_{build}.json" if second else f"ascend_{build}.json", dict(results=results, best=best))

def enchant_options(item):
    """Phase-1 enchants that fit the item, PvP and reputation ones left out (EnchantType: 1 two-hand, 2 shield,
    4 staff, 5 off hand)."""
    t, out = item["type"], []
    for e in db()["enchants"]:
        if e.get("phase") != 1: continue
        if e.get("type") != t and t not in (e.get("extraTypes") or []): continue
        ca = e.get("classAllowlist")
        if ca and 7 not in ca: continue
        et = e.get("enchantType", 0)
        if t == 13:
            if et in (2, 5): continue
            if et == 4 and item.get("weaponType") != 8: continue
            if et == 1 and item.get("handType") != 4: continue
        kinds = set(k for s in e.get("sources", []) for k in s)
        if "rep" in kinds or "pvp" in kinds: continue
        out.append(e)
    return out

def enchant_name(spec):
    """The enchant on a worn piece, by the row that fits the piece: one effect id can stand under several names
    (necklace, bracer and two-hander rows share ids)."""
    if not spec or not spec.get("enchant"): return ""
    it = db()["_items"][spec["id"]]
    rows = [e for e in db()["enchants"] if e["effectId"] == spec["enchant"]]
    if not rows: return str(spec["enchant"])
    return next((e for e in rows if e.get("type") == it["type"] or it["type"] in (e.get("extraTypes") or [])), rows[0])["name"]

def cmd_enchants(build, iterations=8000):
    asc = latest(build, "ascend")
    gear = dict(asc["results"][asc["best"]]["gear"])
    d = db()
    cur = sim(build, gear, iterations)
    print(f"build {build}, best set before the enchant pass: {fmt(cur)}")
    table = {}
    for rnd in (1, 2):
        changed = False
        for slot in SLOTS:
            spec = gear.get(slot)
            if not spec or slot.startswith("finger"): continue      # ring enchants need Enchanting
            opts = enchant_options(d["_items"][spec["id"]])
            rows = []
            for e in opts:
                if e["effectId"] == spec.get("enchant"): continue
                g2 = dict(gear); g2[slot] = dict(spec, enchant=e["effectId"])
                r = sim(build, g2, iterations)
                rows.append((r["dps"] - cur["dps"], e["effectId"], e["name"], r))
            rows.sort(key=lambda x: -x[0])
            table[slot] = dict(current=spec.get("enchant", 0), options=[(round(x[0], 1), x[1], x[2]) for x in rows[:6]])
            if rows and rows[0][0] > 2.0 * math.hypot(rows[0][3]["se"], cur["se"]):
                gear[slot] = dict(spec, enchant=rows[0][1]); cur = rows[0][3]; changed = True
                print(f"   pass {rnd} {slot:10s} -> {rows[0][2]}  ({rows[0][0]:+.1f})   {fmt(cur)}")
        if not changed: break
    print(NL + "enchants on the finished set:")
    for slot in SLOTS:
        if gear.get(slot): print(f"  {slot:10s} {name_of(gear[slot]):40s} {enchant_name(gear[slot]) or '-'}")
    save(f"enchants_{build}.json", dict(gear=gear, dps=cur["dps"], se=cur["se"], table=table))

def swap_delta(build, gear, g, cand, iterations, base, **kw):
    """Best result of putting cand into group g of gear (either slot for rings and trinkets) minus base."""
    best = None
    for slot in GROUP_SLOTS.get(g, [g]):
        if conflicts(gear, slot, cand): continue
        g2 = dict(gear); g2[slot] = spec_of(cand, slot, gear)
        r = sim(build, g2, iterations, **kw)
        if best is None or r["dps"] > best["dps"]: best = r
    return None if best is None else (best["dps"] - base["dps"], best["se"])

def cmd_final(build, n_final=50000, n_alt=12500, runners=3):
    gear = load(f"enchants_{build}.json")["gear"]
    scr = latest(build, "screen")
    allow = allowed_ids(load_pools())
    final = sim(build, gear, n_final)
    base = sim(build, gear, n_alt)
    base_nc = sim(build, gear, n_alt, consumables=False)
    print(f"build {build} finished set: {fmt(final)} dps at n={final['n']}; without consumables {fmt(base_nc)}")
    worn = {(s["id"], s.get("randomSuffix", 0)) for s in gear.values()}
    out = dict(gear=gear, dps=final["dps"], ci95=1.96 * final["se"], n=final["n"], no_consumables=base_nc["dps"], slots={})
    d = db()
    for g in GROUP_ORDER:
        rows = scr["slots"][g]
        cur = [gear[s] for s in GROUP_SLOTS.get(g, [g]) if gear.get(s)]
        info = dict(worn=[dict(name=name_of(s), id=s["id"], enchant=enchant_name(s),
                               cls=classify(d["_items"][s["id"]])[0], src=classify(d["_items"][s["id"]])[1]) for s in cur],
                    runners=[], nonraid=[], left_out=[])
        def not_worn(x): return (x["id"], x.get("suffix", 0)) not in worn and (x["which"] != "pool" or (x["id"], x.get("suffix", 0)) in allow[g])
        # pre mode: runners-up without raid drops (the raid list is the other mode). raid mode: any source, and the
        # two best pieces that are no raid drop as a second list, for the slots where the raid piece is far off.
        picks = [x for x in rows if x["which"] == "pool" and (MODE == "raid" or x["cls"] != "raid") and not_worn(x)][:runners]
        nonraid = [] if MODE == "pre" else [x for x in rows if x["which"] == "pool" and x["cls"] != "raid" and not_worn(x)
                                            and x not in picks][:2]
        for kind, lst in (("runners", picks),
                          ("nonraid", nonraid),
                          ("left_out", [x for x in rows if x["which"] == "left_out"][:2])):
            for x in lst:
                r = swap_delta(build, gear, g, x, n_alt, base)
                if r is None: continue
                row = dict(name=(x["name"] + " " + x["suffix_name"]).strip(), id=x["id"], ilvl=x["ilvl"], cls=x["cls"], src=x["src"],
                           delta=round(r[0], 1), ci95=round(1.96 * math.hypot(r[1], base["se"]), 1))
                info[kind].append(row)
            info[kind].sort(key=lambda r: -r["delta"])
        if info["runners"]:
            top = info["runners"][0]
            x = next(x for x in picks if x["id"] == top["id"])
            r = swap_delta(build, gear, g, x, n_alt, base_nc, consumables=False)
            if r: info["no_consumables_best_runner"] = dict(name=top["name"], delta=round(r[0], 1), ci95=round(1.96 * math.hypot(r[1], base_nc["se"]), 1))
        out["slots"][g] = info
        print(f"{NL}{g}: " + " + ".join(w["name"] + (" [" + w["enchant"] + "]" if w["enchant"] else "") for w in info["worn"]))
        for kind in ("runners", "nonraid", "left_out"):
            for r in info[kind]:
                print(f"   {kind:8s} {r['delta']:+7.1f} +-{r['ci95']:3.1f}  {r['name']} (ilvl {r['ilvl']}) [{r['cls']}] {r['src'][:70]}")
        nc = info.get("no_consumables_best_runner")
        if nc and nc["delta"] > nc["ci95"]: print(f"   NOTE without consumables {nc['name']} is ahead by {nc['delta']:+.1f}")
    save(f"final_{build}.json", out)

def cmd_weights(build, n=50000):
    gear = load(f"enchants_{build}.json")["gear"]
    base = sim(build, gear, n)
    tests = [("attack_power", "stats(attack_power=80)", 80), ("strength", "stats(strength=40)", 40), ("agility", "stats(agility=40)", 40),
             ("intellect", "stats(intellect=40)", 40), ("spirit", "stats(spirit=40)", 40), ("stamina", "stats(stamina=40)", 40),
             ("spell_damage", "stats(spell_damage=40)", 40),
             ("hit_rating +10", "stats(hit_rating=10)", 10), ("hit_rating -10", "stats(hit_rating=-10)", -10),
             ("crit_rating +28", "stats(crit_rating=28)", 28), ("haste_rating +20", "stats(haste_rating=20)", 20),
             ("expertise_rating +10", "stats(expertise_rating=10)", 10), ("expertise_rating -10", "stats(expertise_rating=-10)", -10),
             ("main_hand_dps +4", "pseudo_stats(main_hand_dps=4)", 4)]
    res = {}
    for label, bonus, amt in tests:
        r = sim(build, gear, n, bonus=bonus)
        res[label] = dict(per_point=(r["dps"] - base["dps"]) / amt, ci95=1.96 * math.hypot(r["se"], base["se"]) / abs(amt))
    ap = res["attack_power"]["per_point"]
    print(f"build {build} stat weights at the finished set ({fmt(base)} dps), attack power = 1; dps per point in brackets")
    for label, v in res.items():
        print(f"   {label:22s} {v['per_point'] / ap:7.2f}  +-{v['ci95'] / ap:4.2f}   ({v['per_point']:.3f})")
    save(f"weights_{build}.json", dict(base=base["dps"], ap_dps_per_point=ap, weights={k: dict(v, rel=v["per_point"] / ap) for k, v in res.items()}))

def main():
    a = sys.argv[1:]
    if not a: raise SystemExit(__doc__)
    if a[0] == "pool": cmd_pool(); return
    if len(a) < 3: raise SystemExit("usage: bis.py <step> A|B pre|raid")
    set_mode(a[2])
    if a[0] in ("screen2", "ascend2") and MODE == "pre": raise SystemExit("the pre mode has one round")
    if a[0] == "base": cmd_base(a[1])
    elif a[0] == "screen": cmd_screen(a[1])
    elif a[0] == "ascend": cmd_ascend(a[1])
    elif a[0] == "screen2": cmd_screen(a[1], second=True)
    elif a[0] == "ascend2": cmd_ascend(a[1], second=True)
    elif a[0] == "enchants": cmd_enchants(a[1])
    elif a[0] == "final": cmd_final(a[1])
    elif a[0] == "weights": cmd_weights(a[1])
    else: raise SystemExit("unknown command " + a[0])

if __name__ == "__main__":
    main()
