"""Set comparison on the finished lists of 21 Dec 2026 (simulator v1.0.115, both modes, both builds).

Each variant replaces the named slots of a finished set (results-<TAG>/<mode>/enchants_<build>.json) and keeps the
rest, enchants included. The sims go through bis.sim, so they land in the same cache as every other sim.

  pre   the 9 Dec rows again (Five Thunders 8, Black Dragon Mail, Devilsaur, The Elements), and the crafted
        Spiritcaller's Rage pieces two at a time. The live tooltip reads "Unique-Equipped: Artisan's Tier (1)",
        the simulator's data says two may be worn; the two-piece rows are what the second reading would give.
  raid  how many raid pieces of The Spiritcaller's Rage are worth wearing: the named slots wear the tier piece,
        the other tier slots wear the best piece of the second screening that is no Spiritcaller item.

Run from the repo root:  python -I weights/bis60/sets21.py
Writes results-<TAG>/sets.json and prints the table.
"""
import copy
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bis  # noqa: E402

N = 12500
PRE = {
    "finished set": {},
    "8 Five Thunders (Face + Legplates)": {"head": 227021, "legs": 227020},
    "Black Dragon Mail 3 (chest, shoulders, legs)": {"chest": 15050, "shoulder": 15051, "legs": 15052},
    "Black Dragon Mail 2 (chest, legs)": {"chest": 15050, "legs": 15052},
    "Devilsaur 2 (hands, legs)": {"hands": 15063, "legs": 15062},
    "The Elements 8 (dungeon set 1)": {"head": 16667, "shoulder": 16669, "chest": 16666, "wrist": 16671,
                                       "hands": 16672, "waist": 16673, "legs": 16668, "feet": 16670},
    "crafted Spiritcaller: legs": {"legs": 273932},
    "crafted Spiritcaller: feet": {"feet": 273935},
    "crafted Spiritcaller: shoulders": {"shoulder": 273934},
    "crafted Spiritcaller: hands": {"hands": 273933},
    "crafted Spiritcaller x2: legs + feet": {"legs": 273932, "feet": 273935},
    "crafted Spiritcaller x2: legs + shoulders": {"legs": 273932, "shoulder": 273934},
    "crafted Spiritcaller x2: legs + hands": {"legs": 273932, "hands": 273933},
    "crafted Spiritcaller x2: shoulders + feet": {"shoulder": 273934, "feet": 273935},
}
TIER = {"head": 280957, "shoulder": 280956, "chest": 280955, "hands": 280952, "legs": 280954, "feet": 280953}
RAID = {
    "no tier piece": (),
    "2: shoulders, feet": ("shoulder", "feet"),
    "3: + legs": ("shoulder", "feet", "legs"),
    "4: + hands": ("shoulder", "feet", "legs", "hands"),
    "4: + chest": ("shoulder", "feet", "legs", "chest"),
    "5: all but the head": ("shoulder", "feet", "legs", "hands", "chest"),
    "5: all but the hands": ("shoulder", "feet", "legs", "chest", "head"),
    "6: all": ("shoulder", "feet", "legs", "hands", "chest", "head"),
}


def swap(gear, slot, iid):
    spec = {"id": iid}
    if gear[slot].get("enchant"):
        spec["enchant"] = gear[slot]["enchant"]
    gear[slot] = spec


def run(build, base_gear, variants, rows):
    base = bis.sim(build, base_gear, N)
    for name, gear in variants:
        r = bis.sim(build, gear, N)
        delta = r["dps"] - base["dps"]
        ci95 = 1.96 * (r["se"] ** 2 + base["se"] ** 2) ** 0.5
        rows.append(dict(variant=name, dps=r["dps"], delta=delta, ci95=ci95, n=r["n"],
                         gear={s: g["id"] for s, g in gear.items()}))
        print(f"{build} | {name:46s} | {r['dps']:7.1f} | {delta:+6.1f} +-{ci95:.1f}", flush=True)


def main():
    out = {"pre": {}, "raid": {}}
    names = bis.db()["_items"]
    for build in ("A", "B"):
        bis.set_mode("pre")
        gear0 = bis.load(f"enchants_{build}.json")["gear"]
        variants = []
        for name, swaps in PRE.items():
            gear = copy.deepcopy(gear0)
            for slot, iid in swaps.items():
                swap(gear, slot, iid)
            variants.append((name, gear))
        print(f"-- build {build}, pre-raid")
        out["pre"][build] = []
        run(build, gear0, variants, out["pre"][build])

        bis.set_mode("raid")
        gear0 = bis.load(f"enchants_{build}.json")["gear"]
        scr = bis.load(f"screen2_{build}.json")["slots"]
        alt = {}
        for slot in TIER:
            x = next(x for x in scr[slot] if x["which"] == "pool" and "Spiritcaller" not in x["name"])
            alt[slot] = x["id"]
        print(f"-- build {build}, raid; the other tier slots wear: "
              + ", ".join(f"{s} {names[i]['name']}" for s, i in alt.items()))
        variants = []
        for name, keep in RAID.items():
            gear = copy.deepcopy(gear0)
            for slot in TIER:
                if slot in keep:
                    swap(gear, slot, TIER[slot])
                elif gear[slot]["id"] == TIER[slot] or "Spiritcaller" in names[gear[slot]["id"]]["name"]:
                    swap(gear, slot, alt[slot])
            variants.append((name, gear))
        out["raid"][build] = []
        run(build, gear0, variants, out["raid"][build])
        out["raid"][build + "_alt"] = alt
    bis.save("sets.json", out, folder=bis.BASE)


if __name__ == "__main__":
    main()
