"""23 Dec 2026: the pre-raid lists again, for a Tier 0.5 chain that stops after stage 3 (guide chapter 83 since
v2026.12.23). For the leveling sheet's pages 7 to 9.

The finished lists of 21 Dec (results-v1.0.115/pre/) wear six Five Thunders pieces. Here the shoulders, chest and
feet of stages 4 and 5 are replaced by the best one-crafted-piece row of stages23.py (stages.json), and for build A
Don Mauricio's Band by Magni's Will (a tie, and a quest ring instead of a 12% drop). Then, per slot, the pick and
its runners-up are simmed again against the new list with bis.cmd_final, the stat weights with bis.cmd_weights,
and mana and hit as checks21.py does.

  - The Spaulders, Treads and Chain of The Five Thunders stay in the screening, so they show as rows with what they
    would add. Every other Five Thunders piece of hand-ins 3 and 4 leaves it.
  - If a runner-up other than those (and the Band) beats its pick by more than the error, it is swapped in and the
    ranking runs again, three rounds at most; what was swapped is printed and saved.

Simulator v1.0.115, the version of the sheet's other gear pages. Enchants stay as the 21 Dec lists carry them.

Run from the repo root:  python -I weights/bis60/final_stage3.py
Writes results-v1.0.115/pre3/: enchants_<b>.json, screen_<b>.json, final_<b>.json, weights_<b>.json, checks.json.
"""
import copy
import json
import os
import sys
from pathlib import Path

os.environ["DO_NOT_TRACK"] = "1"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bis  # noqa: E402
import checks21  # noqa: E402

assert bis.TAG == "v1.0.115", bis.TAG
PRE = bis.BASE / "pre"
OUT3 = bis.BASE / "pre3"
SWAP = {"A": {"shoulder": 19050, "chest": 252484, "feet": 273935},      # Mantle of the Timbermaw, Timbermaw Tunic,
        "B": {"shoulder": 19050, "chest": 252484, "feet": 273935}}      # crafted Spiritcaller Treads; legs as they were
RING = {"A": {"finger2": (22433, 12548)}, "B": {}}                       # Don Mauricio's Band -> Magni's Will
STAGE_GROUP = "stop after stage 3, 1 crafted tier"
FIVE_THUNDERS = "The Five Thunders"
STAGES_1_TO_3 = {227017, 227001, 227009, 227022, 227018, 227006, 227008, 227014, 227010}   # hand-ins 1 and 2, all packs
GIVEN_UP = {227019, 227023, 227024}        # Spaulders, Treads, Chain: shown with what they would add
OTHER_PACKS = {227006, 227008, 227014, 227010}   # hand-in 2, the Elemental and Restoration packs (gloves and belts)
BAND = 22433
NO_SOURCE = {22273: "Moonshadow Hood: no source in the simulator's data and no source tab on its Wowhead Forever page (23 Dec)"}
ARTISANS_TIER = 708                        # limit category of the crafted tier pieces
TREADS = 273935
SEED_CHECK = 20261223


def J(p):
    return json.load(open(p, encoding="utf-8"))


def prepare(build, items, gone):
    gear = J(PRE / f"enchants_{build}.json")["gear"]
    for slot, iid in SWAP[build].items():
        gear[slot] = bis.spec_of(dict(id=iid), slot, gear)
    # the set as stages23.py simmed it must come back from the cache at the same figure
    st = J(bis.BASE / "stages.json")[build]["groups"][STAGE_GROUP]["top"][0]
    assert {s: g["id"] for s, g in gear.items()} == st["gear"], (build, "not the stages.json row")
    r = bis.sim(build, gear, 50000, seed=SEED_CHECK)
    assert abs(r["dps"] - st["dps"]) < 0.05, (build, r["dps"], st["dps"])
    print(f"build {build}: the stages.json row again {r['dps']:.1f} (stages.json {st['dps']:.1f})")
    for slot, (old, new) in RING[build].items():
        assert gear[slot]["id"] == old, (slot, gear[slot])
        gear[slot] = bis.spec_of(dict(id=new), slot, gear)
    scr = J(PRE / f"screen_{build}.json")
    dropped = []
    for g, rows in scr["slots"].items():
        keep = [x for x in rows if x["id"] not in gone]
        dropped += [x["name"] for x in rows if x["id"] in gone]
        scr["slots"][g] = keep
    scr["note"] = "pre/screen_%s.json of 21 Dec without the Five Thunders pieces of hand-ins 3 and 4 other than the Spaulders, Treads and Chain" % build
    print(f"build {build}: left the screening: " + ", ".join(sorted(set(dropped))))
    bis.save(f"screen_{build}.json", scr)
    return gear


def beaten(build):
    """Runners-up that beat their pick by more than the error and are not the pieces given up on purpose."""
    f = bis.load(f"final_{build}.json")
    out = []
    for g, info in f["slots"].items():
        for r in info["runners"]:
            if r["id"] in GIVEN_UP or r["id"] == BAND:
                continue
            if r["delta"] > r["ci95"] and r["id"] in OTHER_PACKS:
                # hand-in 2 gives one pack: gloves and belt of one spec. A glove of another pack cannot be worn
                # with the Girdle, so it is no swap (the first run of 23 Dec made it for build B, +6.1 dps).
                print(f"build {build}: {r['name']} reads {r['delta']:+.1f} in {g} but comes in another pack than the Girdle: not swapped")
                continue
            if r["delta"] > r["ci95"]:
                out.append((g, r))
    return out


def checks(build, gear, items, runs):
    hit = sum(bis.item_stats(items[s["id"]], s.get("randomSuffix", 0)).get(checks21.STAT["hit"], 0) for s in gear.values())
    exp = sum(bis.item_stats(items[s["id"]], s.get("randomSuffix", 0)).get(checks21.STAT["expertise"], 0) for s in gear.values())
    for cons in (True, False):
        res = checks21.full(build, gear, cons)
        player = res["raidMetrics"]["parties"][0]["players"][0]
        tag = f"pre_{build}_{'cons' if cons else 'nocons'}"
        runs[tag] = dict(dps=res["raidMetrics"]["dps"]["avg"], secondsOomAvg=player.get("secondsOomAvg", 0),
                         iterations=res.get("iterationsDone", checks21.N), hit_rating_on_gear=hit, expertise_rating_on_gear=exp)
        print(f"{tag:16s} dps {runs[tag]['dps']:7.1f}  seconds without mana {runs[tag]['secondsOomAvg']:5.1f}  "
              f"hit rating on gear {hit:.0f}  expertise rating on gear {exp:.0f}")


def main():
    bis.set_mode("pre")
    bis.OUT = OUT3                      # cmd_final, cmd_weights, load and save now read and write pre3/
    OUT3.mkdir(parents=True, exist_ok=True)
    d = bis.db()
    items = d["_items"]
    gone = {i["id"] for i in d["items"] if i.get("setName") == FIVE_THUNDERS} - STAGES_1_TO_3 - GIVEN_UP
    print("Five Thunders pieces out of the screening:", ", ".join(sorted(items[i]["name"] for i in gone)))
    # One crafted Artisan's Tier piece may be worn (the live tooltip) and the Treads are it: the others cannot be
    # ranked beside them, and left in the screening they would only use up runner-up places.
    tier = {i["id"] for i in d["items"] if i.get("limitCategory") == ARTISANS_TIER} - {TREADS}
    print("Artisan's Tier pieces out of the screening:", len(tier), "items, the Treads stay")
    gone |= tier
    gone |= set(NO_SOURCE)
    runs = {}
    for build in ("A", "B"):
        gear = prepare(build, items, gone)
        swapped = []
        for rnd in range(1, 4):
            bis.save(f"enchants_{build}.json", dict(gear=gear, swapped=swapped, note="the 21 Dec list with the chain stopped after "
                     "stage 3: shoulders, chest and feet from stages.json, enchants as on 21 Dec"))
            print(f"{bis.NL}== build {build}, ranking round {rnd}")
            bis.cmd_final(build)
            better = beaten(build)
            if not better:
                break
            # one swap a round, the largest gain first; rings and trinkets go into the slot that sims best
            g, r = max(better, key=lambda x: x[1]["delta"])
            row = next(x for x in bis.load(f"screen_{build}.json")["slots"][g]
                       if x["id"] == r["id"] and (x["name"] + " " + x["suffix_name"]).strip() == r["name"])
            cand = dict(id=row["id"], suffix=row.get("suffix", 0))       # a world drop carries its random suffix
            best_slot, best_dps = None, None
            for slot in bis.GROUP_SLOTS.get(g, [g]):
                g2 = copy.deepcopy(gear)
                g2[slot] = bis.spec_of(cand, slot, gear)
                if not bis.valid(g2):
                    continue
                x = bis.sim(build, g2, 12500)
                if best_dps is None or x["dps"] > best_dps:
                    best_slot, best_dps = slot, x["dps"]
            print(f"build {build}: {r['name']} beats the pick in {g} by {r['delta']:+.1f} +-{r['ci95']:.1f}: swapped into {best_slot}")
            swapped.append(dict(group=g, slot=best_slot, id=r["id"], name=r["name"], delta=r["delta"], ci95=r["ci95"]))
            gear[best_slot] = bis.spec_of(cand, best_slot, gear)
        else:
            print(f"build {build}: still beaten after three rounds: {[(g, r['name'], r['delta']) for g, r in beaten(build)]}")
        bis.cmd_weights(build)
        checks(build, gear, items, runs)
    bis.save("checks.json", dict(note="wowsims/forever %s, the two stop-after-stage-3 lists of pre3/, %d fights each" % (bis.TAG, checks21.N),
                                 runs=runs))


if __name__ == "__main__":
    main()
