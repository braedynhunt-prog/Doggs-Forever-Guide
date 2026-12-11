"""Set comparison on the finished level-60 lists (10 Dec 2026, asked by Braedyn: "what about sets?").

Each variant replaces the named slots of a build's finished set (results/final_<build>.json) and keeps the rest,
enchants included. Results go through bis.sim, so they are cached in results/cache.jsonl like every other sim.

Run from the repo root:  python -I weights/bis60/sets.py
Writes results/sets.json and prints the table.
"""
import copy
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bis  # noqa: E402

N = 12500
VARIANTS = {
    "final set (6 Five Thunders)": {},
    "8 Five Thunders (Face + Legplates)": {"head": 227021, "legs": 227020},
    "Black Dragon Mail 3 (chest, shoulders, legs)": {"chest": 15050, "shoulder": 15051, "legs": 15052},
    "Black Dragon Mail 2 (chest, legs)": {"chest": 15050, "legs": 15052},
    "Devilsaur 2 (hands, legs)": {"hands": 15063, "legs": 15062},
    "The Elements 8 (dungeon set 1)": {"head": 16667, "shoulder": 16669, "chest": 16666, "wrist": 16671,
                                       "hands": 16672, "waist": 16673, "legs": 16668, "feet": 16670},
}


def main():
    out = {}
    for build in ("A", "B"):
        gear0 = bis.load(f"final_{build}.json")["gear"]
        base, rows = None, []
        for name, swaps in VARIANTS.items():
            gear = copy.deepcopy(gear0)
            for slot, iid in swaps.items():
                gear[slot] = dict(gear[slot], id=iid)      # the slot's enchant is kept
            r = bis.sim(build, gear, N)
            if base is None:
                base = r
            delta = r["dps"] - base["dps"]
            ci95 = 1.96 * (r["se"] ** 2 + base["se"] ** 2) ** 0.5
            rows.append(dict(variant=name, swaps=swaps, dps=r["dps"], delta=delta, ci95=ci95, n=r["n"]))
            print(f"{build} | {name:46s} | {r['dps']:7.1f} | {delta:+6.1f} +-{ci95:.1f}", flush=True)
        out[build] = rows
    bis.save("sets.json", out)


if __name__ == "__main__":
    main()
