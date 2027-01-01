"""31 Dec 2026: the close rows of a finished list on simulator v1.0.181, simmed again at the list's own 50,000 fights.

    python -I weights/bis60/close181.py pre3|pre|raid A|B [margin]

The final tables of bis.py rank runners-up at 12,500 fights (error 1.4 to 1.7 dps), which cannot tell a 2 dps lead
from a tie (found 31 Dec on the totems). This reads final_<build>.json of the mode and sims every runner-up row whose
delta is above -margin (default 1.0) again at 50,000 fights against the list. Rings and trinkets are tried in both
slots. Writes close_<build>.json beside the final file and prints the rows; it changes no list.
"""
import json
import math
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bis      # noqa: E402
import bis181   # noqa: E402

N = 50000


def main():
    mode, build = sys.argv[1], sys.argv[2]
    margin = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    bis181.FULL = mode == "pre"
    bis181.PRE3 = mode == "pre3"
    bis181.use()
    bis.set_mode("raid" if mode == "raid" else "pre")
    folder = bis.BASE / mode
    fin = json.load(open(folder / f"final_{build}.json", encoding="utf-8"))
    gear = fin["gear"]
    base = bis.sim(build, gear, N)
    print(f"{mode} {build}: the list {bis.fmt(base)} at n={N}; rows above {-margin:+.1f} in the final table:")
    rows = []
    pools = bis.load_pools()
    for g in bis.GROUP_ORDER:
        info = fin["slots"][g]
        # a final row keeps the item id and the full name, not the random suffix: find it in the pool again
        suffix = {(c["id"], (c["name"] + " " + c["suffix_name"]).strip()): c.get("suffix", 0)
                  for which in ("pool", "left_out") for c in pools[g][which]}
        for kind in ("runners", "nonraid"):
            for r in info.get(kind, []):
                if r["delta"] <= -margin:
                    continue
                for slot in bis.GROUP_SLOTS.get(g, [g]):
                    g2 = dict(gear)
                    g2[slot] = bis.spec_of(dict(id=r["id"], suffix=suffix[(r["id"], r["name"])]), slot, gear)
                    if g2[slot] == gear[slot] or not bis.valid(g2):
                        continue
                    x = bis.sim(build, g2, N)
                    d, ci = x["dps"] - base["dps"], 1.96 * math.hypot(x["se"], base["se"])
                    rows.append(dict(slot=slot, item=r["name"], instead_of=bis.name_of(gear[slot]), at_12500=r["delta"],
                                     delta=round(d, 1), ci95=round(ci, 1)))
                    print(f"   {d:+5.1f} +-{ci:.1f}  {r['name']} for {bis.name_of(gear[slot])} ({slot}); the table had {r['delta']:+.1f}")
    beat = [r for r in rows if r["delta"] > r["ci95"]]
    print("   beats the list beyond the error: " + ("; ".join(f"{r['item']} for {r['instead_of']} {r['delta']:+.1f}" for r in beat) or "nothing"))
    with open(folder / f"close_{build}.json", "w", encoding="utf-8", newline=chr(10)) as fh:
        json.dump(dict(list_dps=base["dps"], n=N, margin=margin, rows=rows), fh, indent=1)
        fh.write(chr(10))


if __name__ == "__main__":
    main()
