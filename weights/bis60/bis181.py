"""31 Dec 2026: the level-60 gear search of 21 Dec (bis.py) run again on simulator v1.0.181.

Run from the repo root, isolated because it reads downloaded files:
    python -I weights/bis60/bis181.py probe                   parse one setup, time one sim
    python -I weights/bis60/bis181.py reqcheck                live tooltips of the pool (reqcheck.py) for this version
    python -I weights/bis60/bis181.py pooldiff                the pools against the v1.0.115 pools
    python -I weights/bis60/bis181.py <step> A|B pre3|raid    any step of bis.py (screen, ascend, enchants, final, ...)
    python -I weights/bis60/bis181.py packs A|B pre3|raid     gloves and belt together, after the enchants step
    sh weights/bis60/run_181.sh A|B                           one build's whole run

bis.py itself is not changed; this script points it at v1.0.181 and changes these things:

  setup   v1.0.181's defaults.siml names another race and writes its "extra" consumables over several lines.
          The setup is bis.setup_text with the race set to Dwarf and the Goblin Sapper Charge taken out of that
          list (no Engineering). The weapon imbue is the file's own, the Elemental Sharpening Stone; "imbue" names
          another for a single sim.
  pre3    the pre-raid search is run for the Tier 0.5 chain as he plays it since 23 Dec: stopped after stage 3.
          It is bis.py's "pre" mode (raid drops out, one round) started from the stop-after-stage-3 list of
          23 Dec (results-v1.0.115/pre3/enchants_<build>.json) and written to results-v1.0.181/pre3/.
          bis.py prints that start as "9dec-final".
  pre     added later on 31 Dec, on his yes: the full-chain pre-raid list (all five stages) searched again.
          bis.py's "pre" mode started from the finished list of 21 Dec (results-v1.0.115/pre/enchants_<build>.json),
          written to results-v1.0.181/pre/. All Five Thunders pieces are candidates and the one-pack rule holds for
          every hand-in. A 21 Dec list that mixes packs in one hand-in (the standard build's) is first put into
          one pack, whichever sims best. Its "packs" step tries the pieces of hand-ins 2, 3 and 4 together.
  raid    the first screening and the search start from the finished raid list of 21 Dec, not from the simulator's
          default set. bis.py prints that start as "default". The other three starts are as on 21 Dec: the best of
          each slot, this run's pre-raid list (pre3; bis.py prints "the 9 Dec finished set"), and the six tier
          pieces on the 21 Dec list.
  chain   in pre3 and raid the Five Thunders pieces of stages 4 and 5 (shoulders, feet, legs, chest, head, all three
          packs) are out of the pools, and a set may not wear gloves and a belt of two different packs (one
          hand-in gives one pack; found 23 Dec). Because the screening skips a piece that breaks that rule beside
          the worn one, the "packs" step tries gloves and belt as a pair.
  out     Moonshadow Hood has no source in the simulator's data and none on Wowhead (23 Dec); it is left out.
  where   results go to results-v1.0.181/. DO_NOT_TRACK is set, so the program sends no crash reports.
"""
import itertools
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

os.environ["DO_NOT_TRACK"] = "1"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bis  # noqa: E402

TAG = "v1.0.181"
NL = chr(10)
LISTS = HERE / "results-v1.0.115"          # the finished lists of 21 and 23 Dec
PRE3 = False                               # set by main() when the mode on the command line is pre3
FULL = False                               # set by main() when the mode is pre: the whole chain, five stages
SEED_CHECK = 20261231

FIVE_THUNDERS = "The Five Thunders"
# Item type -> hand-in of the chain: wrists; gloves and belt; shoulders, feet and legs; chest and head.
HAND_IN = {6: 1, 7: 2, 8: 2, 3: 3, 10: 3, 9: 3, 5: 4, 1: 4}
PACK_GLOVES = [227006, 227014, 227022]
PACK_BELTS = [227008, 227010, 227018]


def pack_of(item_id):
    """0, 1 or 2: the reward pack of a Five Thunders piece (ids 227001-227024, eight slots a pack; 2 is Enhancement)."""
    return (item_id - 227001) // 8


_orig_setup = bis.setup_text
_orig_valid = bis.valid
_orig_set_mode = bis.set_mode
_orig_load_pools = bis.load_pools


def setup_text(build, gear, iterations, imbue=None, **kw):
    lines = _orig_setup(build, gear, iterations, **kw).split(NL)
    out, join_next = [], False
    for ln in lines:
        s = ln.strip()
        if join_next:
            ln, join_next = "  extra " + s, False
        elif s.startswith("race "):
            ln = "  race dwarf"
        elif s.startswith("mh_imbue ") and imbue:
            ln = "  mh_imbue " + imbue
        elif s == "extra goblin_sapper_charge,":
            join_next = True
            continue
        out.append(ln)
    text = NL.join(out)
    if "goblin_sapper_charge" in text or "race dwarf" not in text or "item_swap" in text.split("apl:")[0]:
        raise SystemExit("setup rules did not hold")
    if kw.get("consumables", True) and imbue and ("mh_imbue " + imbue) not in text:
        raise SystemExit("imbue not set")
    return text


def valid(gear):
    """bis.valid, and: the Five Thunders pieces of one hand-in come from one pack."""
    if not _orig_valid(gear):
        return False
    items = bis.db()["_items"]
    seen = {}
    for spec in gear.values():
        it = items[spec["id"]]
        if it.get("setName") == FIVE_THUNDERS:
            if seen.setdefault(HAND_IN[it["type"]], pack_of(spec["id"])) != pack_of(spec["id"]):
                return False
    return True


def set_mode(mode):
    _orig_set_mode(mode)
    if PRE3:
        bis.OUT = bis.BASE / "pre3"


def stages_4_5():
    return {i["id"] for i in bis.db()["items"] if i.get("setName") == FIVE_THUNDERS and HAND_IN[i["type"]] >= 3}


def load_pools():
    pools = _orig_load_pools()
    if FULL:
        return pools
    gone = stages_4_5()
    for g in bis.GROUP_ORDER:
        for which in ("pool", "left_out"):
            pools[g][which] = [c for c in pools[g][which] if c["id"] not in gone]
    return pools


def run_mode():
    return "pre3" if PRE3 else bis.MODE


def finished(mode, build):
    """A finished list of 21 Dec (raid) or 23 Dec (pre3), enchants included. Every id must be in this database."""
    gear = json.load(open(LISTS / mode / f"enchants_{build}.json", encoding="utf-8"))["gear"]
    missing = [s["id"] for s in gear.values() if s["id"] not in bis.db()["_items"]]
    if missing:
        raise SystemExit(f"{mode} list of build {build}: ids not in the {TAG} database: {missing}")
    return {slot: dict(spec) for slot, spec in gear.items()}


def chain_pieces():
    """{hand-in: {slot: {pack: item id}}} of the Five Thunders set."""
    out = {}
    for i in bis.db()["items"]:
        if i.get("setName") == FIVE_THUNDERS:
            out.setdefault(HAND_IN[i["type"]], {}).setdefault(bis.GROUPS[i["type"]], {})[pack_of(i["id"])] = i["id"]
    return out


def one_pack(build, gear, n=12500):
    """A list that wears two packs in one hand-in: the worn set pieces of that hand-in all from one pack, the pack
    that sims best."""
    items = bis.db()["_items"]
    for h, groups in sorted(chain_pieces().items()):
        worn = [g for g in groups if items[gear[g]["id"]].get("setName") == FIVE_THUNDERS]
        if len({pack_of(gear[g]["id"]) for g in worn}) <= 1:
            continue
        best = None
        for p in (0, 1, 2):
            g2 = dict(gear)
            for g in worn:
                g2[g] = bis.spec_of(dict(id=groups[g][p], suffix=0), g, gear)
            r = bis.sim(build, g2, n)
            print(f"start list, hand-in {h} in one pack: " + " + ".join(bis.name_of(g2[g]) for g in worn) + f"  {bis.fmt(r)}")
            if best is None or r["dps"] > best[0]:
                best = (r["dps"], g2)
        gear = best[1]
    return gear


def first(build, pools):
    gear = finished(run_mode(), build)
    if FULL and not valid(gear):
        gear = one_pack(build, gear)
    return gear


def pre_raid_list(build):
    """The pre-raid start of the raid search: this run's stop-after-stage-3 list when it is finished."""
    f = bis.BASE / "pre3" / f"enchants_{build}.json"
    if f.exists():
        return json.load(open(f, encoding="utf-8"))["gear"]
    return finished("pre3", build)


def use():
    bis.TAG = TAG
    bis.SIMDIR = bis.ROOT / "tooling" / "wowsims" / TAG
    bis.EXE = bis.SIMDIR / "bin" / "wowsimcli.exe"
    bis.DB = bis.SIMDIR / "repo" / "assets" / "database" / "db.json"
    bis.DEFAULTS = bis.SIMDIR / "repo" / "ui" / "specs" / "shaman" / "enhancement" / "defaults.siml"
    bis.BASE = HERE / ("results-" + TAG)
    bis.CACHE = bis.BASE / "cache.jsonl"
    bis.BASE.mkdir(parents=True, exist_ok=True)
    bis._db = None
    bis._cache = None
    for p in (bis.EXE, bis.DB, bis.DEFAULTS):
        if not p.exists():
            raise SystemExit(f"{TAG}: missing {p}")
    bis.EXCLUDE[22273] = "Moonshadow Hood: no source in the simulator's data and no source tab on its Wowhead Forever page (23 Dec 2026)"
    if bis.db()["_items"][22273].get("sources"):
        raise SystemExit("Moonshadow Hood has a source in this database: read it before leaving the item out")
    bis.setup_text = setup_text
    bis.valid = valid
    bis.set_mode = set_mode
    bis.load_pools = load_pools
    bis.first_gear = first
    bis.prev_final = pre_raid_list
    bis.set_mode("raid")


def probe():
    gear = finished("pre3", "A")
    text = bis.setup_text("A", gear, 4000)
    bis.WORK.mkdir(parents=True, exist_ok=True)
    f = bis.WORK / "probe181.siml"
    open(f, "w", encoding="utf-8", newline=NL).write(text)
    p = subprocess.run([str(bis.EXE), "siml", "parse", "-json", str(f)], capture_output=True, text=True, encoding="utf-8")
    print("parse exit", p.returncode, p.stderr[:600])
    pl = json.loads(p.stdout)["player"]
    print("race:", pl.get("race"), " professions:", pl.get("profession1"), pl.get("profession2"))
    print("consumables:", json.dumps(pl.get("consumables"))[:900])
    print("talents:", pl.get("talentsString"))
    print("item swap:", json.dumps(pl.get("itemSwap"))[:200], " enable:", pl.get("enableItemSwap"))
    for n in (3000, 4000, 8000, 12500):
        t0 = time.time()
        r = bis.sim("A", gear, n, seed=SEED_CHECK)
        print(f"one sim of {n} fights: {time.time() - t0:.2f} s   {bis.fmt(r)}   warn: {r.get('warn')!r}")


def pooldiff():
    old = json.load(open(LISTS / "pools.json", encoding="utf-8"))
    new = bis.load_pools()
    tips = {}
    f = bis.BASE / "tooltip_requirements.json"
    if f.exists():
        tips = json.load(open(f, encoding="utf-8"))["items"]
    gone = stages_4_5()
    for g in bis.GROUP_ORDER:
        for which in ("pool", "left_out"):
            a = {(c["id"], c.get("suffix", 0)): c for c in old[g][which] if c["id"] not in gone}
            b = {(c["id"], c.get("suffix", 0)): c for c in new[g][which]}
            for k in sorted(set(b) - set(a)):
                c = b[k]
                print(f"NEW  {g:10s} {which:8s} {c['name']} {c['suffix_name']} (id {c['id']}, ilvl {c['ilvl']}) [{c['cls']}] {c['src'][:70]}"
                      f"  tooltip read: {'yes' if str(c['id']) in tips else 'no'}")
            for k in sorted(set(a) - set(b)):
                c = a[k]
                print(f"GONE {g:10s} {which:8s} {c['name']} {c['suffix_name']} (id {c['id']}, ilvl {c['ilvl']}) [{c['cls']}] {c['src'][:70]}")
            for k in sorted(set(a) & set(b)):
                if a[k]["cls"] != b[k]["cls"] or a[k]["ep"] != b[k]["ep"]:
                    print(f"CHG  {g:10s} {which:8s} {b[k]['name']} (id {k[0]}): [{a[k]['cls']}] ep {a[k]['ep']} {a[k]['src'][:50]}"
                          f" -> [{b[k]['cls']}] ep {b[k]['ep']} {b[k]['src'][:50]}")
    print("blocked then:", len(old["_blocked"]), " now:", len(new["_blocked"]))
    for row in new["_blocked"]:
        if list(row) not in [list(r) for r in old["_blocked"]]:
            print("   newly blocked:", row)
    for row in old["_blocked"]:
        if list(row) not in [list(r) for r in new["_blocked"]]:
            print("   no longer blocked:", row)
    pool_ids = {g: {c["id"] for c in new[g]["pool"]} for g in bis.GROUP_ORDER}
    for mode in ("pre3", "raid"):
        for build in ("A", "B"):
            gear = finished(mode, build)
            print(f"21/23 Dec {mode} {build}: wear rules hold: {bis.valid(gear)}")
            for slot, spec in gear.items():
                g = bis.GROUPS[bis.db()["_items"][spec["id"]]["type"]]
                if spec["id"] not in pool_ids[g]:
                    print(f"NOT IN POOL: {mode} {build} {slot} {bis.name_of(spec)}")


def packs(build, n=12500, n_check=50000, top=4):
    """Gloves and belt as a pair on the finished set (after the enchants step). The screening and the search move one
    slot at a time and skip a piece that breaks the one-pack rule beside the worn one, so a change of pack, or a
    glove of another pack with a belt outside the set, is tried here. The best pair is simmed again on another
    seed with 50,000 fights against the set; when it wins by more than the error it is written into
    enchants_<build>.json and the row is saved in packs_<build>.json."""
    enc = bis.load(f"enchants_{build}.json")
    gear = enc["gear"]
    scr = bis.latest(build, "screen")
    allow = bis.allowed_ids(bis.load_pools())
    items = bis.db()["_items"]
    cands = {}
    for g, pack_ids in (("hands", PACK_GLOVES), ("waist", PACK_BELTS)):
        rows = [x for x in scr["slots"][g] if x["which"] == "pool" and (bis.MODE == "raid" or x["cls"] != "raid")
                and (x["id"], x.get("suffix", 0)) in allow[g] and items[x["id"]].get("setName") != FIVE_THUNDERS][:top]
        c = [dict(id=x["id"], suffix=x.get("suffix", 0)) for x in rows] + [dict(id=i, suffix=0) for i in pack_ids]
        worn = dict(id=gear[g]["id"], suffix=gear[g].get("randomSuffix", 0))
        if worn not in c:
            c.append(worn)
        cands[g] = c
    base = bis.sim(build, gear, n)
    print(f"build {build} [{run_mode()}] finished set before the pair step: {bis.fmt(base)}")
    rows = []
    for a, b in itertools.product(cands["hands"], cands["waist"]):
        g2 = dict(gear)
        g2["hands"] = bis.spec_of(a, "hands", gear)
        g2["waist"] = bis.spec_of(b, "waist", gear)
        if not bis.valid(g2):
            continue
        if g2["hands"] == gear["hands"] and g2["waist"] == gear["waist"]:
            continue
        r = bis.sim(build, g2, n)
        rows.append(dict(hands=bis.name_of(g2["hands"]), waist=bis.name_of(g2["waist"]), delta=r["dps"] - base["dps"],
                         ci95=1.96 * math.hypot(r["se"], base["se"]), gear=g2))
    rows.sort(key=lambda x: -x["delta"])
    print(f"   worn: {bis.name_of(gear['hands'])} + {bis.name_of(gear['waist'])}; {len(rows)} other pairs")
    for x in rows[:8]:
        print(f"   {x['delta']:+7.1f} +-{x['ci95']:3.1f}  {x['hands']} + {x['waist']}")
    out = dict(worn=[bis.name_of(gear["hands"]), bis.name_of(gear["waist"])],
               rows=[dict(hands=x["hands"], waist=x["waist"], delta=round(x["delta"], 1), ci95=round(x["ci95"], 1)) for x in rows],
               swapped=None)
    if rows and rows[0]["delta"] > rows[0]["ci95"]:
        top_row = rows[0]
        b2 = bis.sim(build, gear, n_check, seed=SEED_CHECK)
        r2 = bis.sim(build, top_row["gear"], n_check, seed=SEED_CHECK)
        d2, ci2 = r2["dps"] - b2["dps"], 1.96 * math.hypot(r2["se"], b2["se"])
        print(f"   best pair on the check seed at n={n_check}: {d2:+.1f} +-{ci2:.1f}")
        out["check"] = dict(delta=round(d2, 1), ci95=round(ci2, 1))
        if d2 > ci2:
            print(f"   swapped in: {top_row['hands']} + {top_row['waist']}")
            out["swapped"] = [top_row["hands"], top_row["waist"]]
            r = bis.sim(build, top_row["gear"], 8000)
            enc.update(gear=top_row["gear"], dps=r["dps"], se=r["se"])
            bis.save(f"enchants_{build}.json", enc)
    if not out["swapped"]:
        print("   no pair beats the worn one beyond the error")
    bis.save(f"packs_{build}.json", out)


def packs_chain(build, n=12500, n_check=50000):
    """The full-chain list: the pieces of one hand-in tried together, for hand-ins 2 (gloves, belt), 3 (shoulders,
    legs, feet) and 4 (head, chest). Candidates a slot: the best pieces outside the set from the screening (three,
    two for hand-in 3), the three pack pieces and the worn one. The best combination of a hand-in is simmed again
    on another seed with 50,000 fights and swapped in when it wins by more than the error."""
    enc = bis.load(f"enchants_{build}.json")
    gear = enc["gear"]
    scr = bis.latest(build, "screen")
    allow = bis.allowed_ids(bis.load_pools())
    items = bis.db()["_items"]
    chain = chain_pieces()
    out, changed = dict(hand_ins=[]), False
    for h in (2, 3, 4):
        groups = sorted(chain[h], key=bis.GROUP_ORDER.index)
        top = 2 if len(groups) > 2 else 3
        cands = {}
        for g in groups:
            rows = [x for x in scr["slots"][g] if x["which"] == "pool" and x["cls"] != "raid"
                    and (x["id"], x.get("suffix", 0)) in allow[g] and items[x["id"]].get("setName") != FIVE_THUNDERS][:top]
            c = [dict(id=x["id"], suffix=x.get("suffix", 0)) for x in rows] + [dict(id=chain[h][g][p], suffix=0) for p in (0, 1, 2)]
            worn = dict(id=gear[g]["id"], suffix=gear[g].get("randomSuffix", 0))
            if worn not in c:
                c.append(worn)
            cands[g] = c
        base = bis.sim(build, gear, n)
        rows = []
        for combo in itertools.product(*[cands[g] for g in groups]):
            g2 = dict(gear)
            for g, c in zip(groups, combo):
                g2[g] = bis.spec_of(c, g, gear)
            if not bis.valid(g2) or all(g2[g] == gear[g] for g in groups):
                continue
            r = bis.sim(build, g2, n)
            rows.append(dict(pieces=[bis.name_of(g2[g]) for g in groups], delta=r["dps"] - base["dps"],
                             ci95=1.96 * math.hypot(r["se"], base["se"]), gear=g2))
        rows.sort(key=lambda x: -x["delta"])
        print(f"build {build} [pre] hand-in {h} ({', '.join(groups)}), set before: {bis.fmt(base)}")
        print("   worn: " + " + ".join(bis.name_of(gear[g]) for g in groups) + f"; {len(rows)} other combinations")
        for x in rows[:8]:
            print(f"   {x['delta']:+7.1f} +-{x['ci95']:3.1f}  " + " + ".join(x["pieces"]))
        entry = dict(hand_in=h, slots=groups, worn=[bis.name_of(gear[g]) for g in groups],
                     rows=[dict(pieces=x["pieces"], delta=round(x["delta"], 1), ci95=round(x["ci95"], 1)) for x in rows],
                     swapped=None)
        if rows and rows[0]["delta"] > rows[0]["ci95"]:
            b2 = bis.sim(build, gear, n_check, seed=SEED_CHECK)
            r2 = bis.sim(build, rows[0]["gear"], n_check, seed=SEED_CHECK)
            d2, ci2 = r2["dps"] - b2["dps"], 1.96 * math.hypot(r2["se"], b2["se"])
            print(f"   best combination on the check seed at n={n_check}: {d2:+.1f} +-{ci2:.1f}")
            entry["check"] = dict(delta=round(d2, 1), ci95=round(ci2, 1))
            if d2 > ci2:
                print("   swapped in: " + " + ".join(rows[0]["pieces"]))
                entry["swapped"] = rows[0]["pieces"]
                gear, changed = rows[0]["gear"], True
        if not entry["swapped"]:
            print("   nothing beats the worn pieces beyond the error")
        out["hand_ins"].append(entry)
    if changed:
        r = bis.sim(build, gear, 8000)
        enc.update(gear=gear, dps=r["dps"], se=r["se"])
        bis.save(f"enchants_{build}.json", enc)
    bis.save(f"packs_{build}.json", out)


def main():
    global PRE3, FULL
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    if len(a) >= 3:
        if a[2] == "pre":
            FULL = True
        if a[2] == "pre3":
            PRE3 = True
            sys.argv[3] = "pre"
    use()
    if a[0] == "probe":
        probe()
    elif a[0] == "pooldiff":
        pooldiff()
    elif a[0] == "reqcheck":
        import reqcheck
        reqcheck.OUT = bis.BASE
        sys.argv = [sys.argv[0]] + a[1:]
        reqcheck.main()
    elif a[0] == "packs":
        bis.set_mode(sys.argv[3])
        (packs_chain if FULL else packs)(a[1])
    else:
        bis.main()


if __name__ == "__main__":
    main()
