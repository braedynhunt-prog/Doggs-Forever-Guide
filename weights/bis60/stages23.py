"""23 Dec 2026: what the pre-raid list is worth when the Tier 0.5 chain stops early, with the crafted pieces instead.

The finished pre-raid lists of 21 Dec (results-v1.0.115/pre/enchants_<build>.json) wear six Five Thunders pieces.
Stage 4 of the chain gives the shoulders and feet, stage 5 the chest, and stage 5 cannot be had without stage 4.

  all five stages   the finished list
  stop after 4      the chest is replaced (3 candidates), the legs tried over 3 candidates
  stop after 3      shoulders, chest and feet are replaced; every combination of the candidates below, legs too

Each combination is labelled by how many Artisan's Tier pieces it wears (the crafted Spiritcaller pieces, limit
category 708). The live tooltip says one may be worn, the simulator's data says two; the table shows every count.
The best row of each group is simmed again on another seed with 50,000 fights, with the finished list beside it,
so the figure quoted is not the luckiest of many.

Runs on each simulator version named on the command line (default: v1.0.115 and v1.0.130); bis.py is pointed at one
version at a time. The finished gear is always the 21 Dec one. DO_NOT_TRACK is set, so a version that reports
crashes to its authors (v1.0.130 on) sends nothing.

Run from the repo root:  python -I weights/bis60/stages23.py [tag ...]
Writes results-<tag>/stages.json and prints the tables.
"""
import copy
import itertools
import json
import os
import sys
from pathlib import Path

os.environ["DO_NOT_TRACK"] = "1"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bis  # noqa: E402

HERE = Path(__file__).resolve().parent
LISTS = HERE / "results-v1.0.115" / "pre"      # the finished lists and the screening of 21 Dec
N, N_CHECK, SEED_CHECK = 12500, 50000, 20261223
TIER_LIMIT = 708
FIVE_THUNDERS = "The Five Thunders"
SHOULDER = [273934, 19050, 18720]      # crafted Spiritcaller Spaulders, Mantle of the Timbermaw, Shroud of the Nathrezim
CHEST = [252484, 15141, 11726]         # Timbermaw Tunic, Onyxia Scale Breastplate, Savage Gladiator Chain
LEGS = [252606, 252486, 273932]        # Pristine Scorpid Leggings, Ironfeather Leggings, crafted Spiritcaller Leggings
TREADS = 273935                        # crafted Spiritcaller Treads
N_OTHER_FEET = 3                       # plus the best boots of the screening that are not Five Thunders


def use(tag):
    """Point bis at one simulator version."""
    bis.TAG = tag
    bis.SIMDIR = bis.ROOT / "tooling" / "wowsims" / tag
    bis.EXE = bis.SIMDIR / "bin" / "wowsimcli.exe"
    bis.DB = bis.SIMDIR / "repo" / "assets" / "database" / "db.json"
    bis.DEFAULTS = bis.SIMDIR / "repo" / "ui" / "specs" / "shaman" / "enhancement" / "defaults.siml"
    bis.BASE = HERE / ("results-" + tag)
    bis.CACHE = bis.BASE / "cache.jsonl"
    bis.BASE.mkdir(parents=True, exist_ok=True)     # bis.sim appends to the cache and expects its folder
    bis._db = None
    bis._cache = None
    bis.set_mode("pre")
    for p in (bis.EXE, bis.DB, bis.DEFAULTS):
        if not p.exists():
            raise SystemExit(f"{tag}: missing {p}")


def feet_candidates(build, items):
    """Spiritcaller Treads and the first boots of the 21 Dec screening that are in the pool and not Five Thunders."""
    scr = json.load(open(LISTS / f"screen_{build}.json", encoding="utf-8"))["slots"]["feet"]
    out = [dict(id=TREADS, suffix=0)]
    for x in scr:
        if len(out) == 1 + N_OTHER_FEET:
            break
        if x["which"] != "pool" or x["id"] == TREADS or items[x["id"]].get("setName") == FIVE_THUNDERS:
            continue
        out.append(dict(id=x["id"], suffix=x.get("suffix", 0)))
    return out


def put(gear, slot, cand):
    gear[slot] = bis.spec_of(cand, slot, gear)


def tier_count(gear, items):
    return sum(1 for s in gear.values() if items[s["id"]].get("limitCategory") == TIER_LIMIT)


def thunders(gear, items):
    return sum(1 for s in gear.values() if items[s["id"]].get("setName") == FIVE_THUNDERS)


def worn(gear, slots):
    return ", ".join(bis.name_of(gear[s]) for s in slots)


def run_build(build, items):
    gear0 = json.load(open(LISTS / f"enchants_{build}.json", encoding="utf-8"))["gear"]
    missing = [s["id"] for s in gear0.values() if s["id"] not in items]
    if missing:
        raise SystemExit(f"build {build}: ids of the finished list not in the {bis.TAG} database: {missing}")
    feet = feet_candidates(build, items)
    for i in SHOULDER + CHEST + LEGS + [c["id"] for c in feet]:
        if i not in items:
            raise SystemExit(f"candidate {i} is not in the {bis.TAG} database")
    base = bis.sim(build, gear0, N)
    print(f"-- {bis.TAG} build {build}: all five stages {bis.fmt(base)}  ({thunders(gear0, items)} Five Thunders)")
    print("   feet candidates: " + ", ".join(bis.name_of(dict(id=c["id"], randomSuffix=c["suffix"])) for c in feet))

    rows = []

    def add(group, gear, slots):
        r = bis.sim(build, gear, N)
        rows.append(dict(group=group, dps=r["dps"], se=r["se"], delta=r["dps"] - base["dps"],
                         tier=tier_count(gear, items), thunders=thunders(gear, items),
                         worn=worn(gear, slots), gear=gear))

    for ch, lg in itertools.product(CHEST, LEGS):
        gear = copy.deepcopy(gear0)
        put(gear, "chest", dict(id=ch)); put(gear, "legs", dict(id=lg))
        add("stop after stage 4", gear, ("chest", "legs"))
    for sh, ch, ft, lg in itertools.product(SHOULDER, CHEST, feet, LEGS):
        gear = copy.deepcopy(gear0)
        put(gear, "shoulder", dict(id=sh)); put(gear, "chest", dict(id=ch))
        put(gear, "feet", ft); put(gear, "legs", dict(id=lg))
        add(f"stop after stage 3, {tier_count(gear, items)} crafted tier", gear, ("shoulder", "chest", "feet", "legs"))

    # The winners again, on another seed and four times the fights, against the finished list on the same seed.
    base2 = bis.sim(build, gear0, N_CHECK, seed=SEED_CHECK)
    out = dict(base=base, base_check=base2, groups={})
    for group in sorted({r["group"] for r in rows}):
        top = sorted((r for r in rows if r["group"] == group), key=lambda r: -r["dps"])
        checks = []
        for r in top[:3]:
            c = bis.sim(build, r["gear"], N_CHECK, seed=SEED_CHECK)
            ci = 1.96 * (c["se"] ** 2 + base2["se"] ** 2) ** 0.5
            checks.append(dict(worn=r["worn"], tier=r["tier"], thunders=r["thunders"], dps_first=r["dps"],
                               delta_first=r["delta"], dps=c["dps"], delta=c["dps"] - base2["dps"], ci95=ci,
                               gear={s: g["id"] for s, g in r["gear"].items()}))
        checks.sort(key=lambda c: -c["dps"])
        out["groups"][group] = dict(count=len(top), top=checks)
        print(f"   {group} ({len(top)} combinations, {checks[0]['thunders']} Five Thunders)")
        for c in checks:
            print(f"     {c['dps']:7.1f}  {c['delta']:+6.1f} +-{c['ci95']:.1f}  (first pass {c['delta_first']:+6.1f})  {c['worn']}")
    print(f"   finished list on the check seed: {bis.fmt(base2)}")
    out["rows"] = [{k: v for k, v in r.items() if k != "gear"} | {"ids": {s: g["id"] for s, g in r["gear"].items()}}
                   for r in rows]
    return out


def main():
    tags = sys.argv[1:] or ["v1.0.115", "v1.0.130"]
    for tag in tags:
        use(tag)
        items = bis.db()["_items"]
        res = {build: run_build(build, items) for build in ("A", "B")}
        bis.save("stages.json", res, folder=bis.BASE)


if __name__ == "__main__":
    main()
