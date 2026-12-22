"""Mana, shield casts and hit on the finished sets of 21 Dec 2026 (simulator v1.0.115).

    python -I weights/bis60/checks21.py        -> results-<TAG>/checks.json and a printout

The search keeps only the dps of each sim. This script sims the four finished sets (pre-raid and raid, both builds)
2,000 fights each, with and without consumables, and reads from the full result: seconds without mana, the casts
of the shields, and from the item data the hit and expertise rating the gear carries.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bis  # noqa: E402

N = 2000
NL = chr(10)


def full(build, gear, consumables):
    text = bis.setup_text(build, gear, N, consumables=consumables)
    bis.WORK.mkdir(parents=True, exist_ok=True)
    f_in, f_out = bis.WORK / "checks21.siml", bis.WORK / "checks21.json"
    open(f_in, "w", encoding="utf-8", newline=NL).write(text)
    if f_out.exists(): f_out.unlink()
    p = subprocess.run([str(bis.EXE), "sim", "--infile", str(f_in), "--outfile", str(f_out)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode != 0 or not f_out.exists(): raise SystemExit("sim failed: " + p.stderr[:800])
    res = json.load(open(f_out, encoding="utf-8"))
    f_out.unlink()
    return res


def walk(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o: walk(v, key, out)
    return out


def main():
    out = {"note": "wowsims/forever %s, the four finished sets of results-%s, %d fights each" % (bis.TAG, bis.TAG, N), "runs": {}}
    d = bis.db()
    stat_names = None
    for mode in ("pre", "raid"):
        bis.set_mode(mode)
        for build in ("A", "B"):
            gear = bis.load(f"enchants_{build}.json")["gear"]
            hit = sum(bis.item_stats(d["_items"][s["id"]], s.get("randomSuffix", 0)).get(bis_stat("hit"), 0) for s in gear.values())
            exp = sum(bis.item_stats(d["_items"][s["id"]], s.get("randomSuffix", 0)).get(bis_stat("expertise"), 0) for s in gear.values())
            for cons in (True, False):
                res = full(build, gear, cons)
                player = res["raidMetrics"]["parties"][0]["players"][0]
                iters = res.get("iterationsDone", N)
                casts = {}
                for a in player.get("actions", []):
                    name = (a.get("id") or {})
                    label = "spell %s" % name["spellId"] if name.get("spellId") else json.dumps(name, sort_keys=True)
                    n = sum(t.get("casts", 0) for t in a.get("targets", []))
                    if n: casts[label] = round(casts.get(label, 0) + n / iters, 2)
                tag = f"{mode}_{build}_{'cons' if cons else 'nocons'}"
                out["runs"][tag] = dict(dps=res["raidMetrics"]["dps"]["avg"], secondsOomAvg=player.get("secondsOomAvg", 0),
                                        iterations=iters, hit_rating_on_gear=hit, expertise_rating_on_gear=exp, casts_per_fight=casts)
                print(f"{tag:16s} dps {out['runs'][tag]['dps']:7.1f}  seconds without mana {out['runs'][tag]['secondsOomAvg']:5.1f}  "
                      f"hit rating on gear {hit:.0f}  expertise rating on gear {exp:.0f}")
    bis.save("checks.json", out, folder=bis.BASE)


def bis_stat(which):
    # Stat enum of proto/common.proto at the tag (read 21 Dec 2026); the search script's EP table uses the same indexes
    return STAT[which]


STAT = {"hit": 17, "expertise": 21}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "probe":
        bis.set_mode("pre")
        gear = bis.load("enchants_A.json")["gear"]
        res = full("A", gear, False)
        pl = res["raidMetrics"]["parties"][0]["players"][0]
        print(list(res)); print(list(pl))
        print(json.dumps(pl.get("actions", [])[:2])[:1500])
        print("oom", pl.get("secondsOomAvg"))
    else:
        main()
