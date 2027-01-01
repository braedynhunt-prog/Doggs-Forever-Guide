"""31 Dec 2026: tables for the 31 Dec section of docs/bis-60-2026-12-21.md, from the search on simulator v1.0.181.

    python -I weights/bis60/report181.py      -> results-v1.0.181/tables_181.md and a printout
    python -I weights/bis60/report181.py pre  -> results-v1.0.181/tables_181_pre.md, the full-chain pre-raid lists

For each list (pre3 and raid, both builds) it reads results-v1.0.181/<mode>/final_<build>.json, weights_<build>.json
and packs_<build>.json, sims the list of 21 or 23 Dec (results-v1.0.115/<mode>/enchants_<build>.json) on v1.0.181
with 50,000 fights, and prints slot by slot what is worn now, what was worn then, and the runners-up.
Sources are the simulator's own (boss and zone); drop rates are not in its data.
"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bis      # noqa: E402
import bis181   # noqa: E402

NL = chr(10)
SLOT_NAMES = {"main_hand": "Two-hander", "head": "Head", "neck": "Neck", "shoulder": "Shoulders", "back": "Cloak",
              "chest": "Chest", "wrist": "Wrists", "hands": "Hands", "waist": "Waist", "legs": "Legs", "feet": "Feet",
              "finger": "Rings", "trinket": "Trinkets", "ranged": "Totem"}
TITLES = {("pre3", "A"): "Pre-raid, chain stopped after stage 3, build A (your sheet's talents)",
          ("pre3", "B"): "Pre-raid, chain stopped after stage 3, build B (the simulator's standard talents)",
          ("pre", "A"): "Pre-raid, the whole chain, build A (your sheet's talents)",
          ("pre", "B"): "Pre-raid, the whole chain, build B (the simulator's standard talents)",
          ("raid", "A"): "Raid, build A (your sheet's talents)",
          ("raid", "B"): "Raid, build B (the simulator's standard talents)"}


def J(p):
    return json.load(open(p, encoding="utf-8"))


def label(spec):
    e = bis.enchant_name(spec)
    return bis.name_of(spec) + (" [" + e + "]" if e else "")


def main():
    bis181.use()
    out = []
    summary = []
    modes = sys.argv[1:] or ["pre3", "raid"]
    for mode in modes:
        for build in ("A", "B"):
            bis.set_mode("raid" if mode == "raid" else "pre")
            folder = bis.BASE / mode
            bis.OUT = folder
            fin = J(folder / f"final_{build}.json")
            old = bis181.finished(mode, build)
            new = fin["gear"]
            r_old = bis.sim(build, old, 50000)
            r_new = bis.sim(build, new, 50000)
            d = r_new["dps"] - r_old["dps"]
            ci = 1.96 * (r_new["se"] ** 2 + r_old["se"] ** 2) ** 0.5
            summary.append((TITLES[(mode, build)], r_old["dps"], r_new["dps"], d, ci))
            out.append(f"### {TITLES[(mode, build)]}: {r_new['dps']:,.1f} dps (+-{1.96 * r_new['se']:.1f})")
            out.append("")
            out.append(f"The list of {'23' if mode == 'pre3' else '21'} Dec reads {r_old['dps']:,.1f} on v1.0.181; this one is {d:+.1f} (+-{ci:.1f}). "
                       f"Without consumables: {fin['no_consumables']:,.1f}.")
            out.append("")
            out.append("| Slot | Pick now | Pick then | Where (simulator's data) | Runners-up (dps against the pick) |")
            out.append("|---|---|---|---|---|")
            for g in bis.GROUP_ORDER:
                slots = bis.GROUP_SLOTS.get(g, [g])
                now = [label(new[s]) for s in slots if new.get(s)]
                then = [label(old[s]) for s in slots if old.get(s)]
                same = sorted(now) == sorted(then)
                info = fin["slots"][g]
                src = "; ".join(w["src"] for w in info["worn"])
                run = "; ".join(f"{r['name']} {r['delta']:+.1f} (+-{r['ci95']:.1f})" for r in info["runners"]) or "-"
                if info.get("nonraid"):
                    run += "; not a raid drop: " + "; ".join(f"{r['name']} {r['delta']:+.1f}" for r in info["nonraid"])
                mark = "" if same else "**"
                out.append(f"| {SLOT_NAMES[g]} | {mark}{' + '.join(now)}{mark} | {'same' if same else ' + '.join(then)} | {src} | {run} |")
            out.append("")
            f = folder / f"packs_{build}.json"
            if f.exists():
                p = J(f)
                for e in p.get("hand_ins", []):     # the full-chain list: each hand-in tried as a whole
                    best = e["rows"][0] if e["rows"] else None
                    if e.get("swapped"):
                        out.append(f"Hand-in {e['hand_in']} ({', '.join(e['slots'])}) as a whole: {' + '.join(e['swapped'])} replaced "
                                   f"{' + '.join(e['worn'])} ({e['check']['delta']:+.1f} +-{e['check']['ci95']:.1f} at 50,000 fights).")
                    elif best:
                        out.append(f"Hand-in {e['hand_in']} ({', '.join(e['slots'])}) as a whole: nothing beats {' + '.join(e['worn'])} beyond the "
                                   f"error; the best other combination is {' + '.join(best['pieces'])} at {best['delta']:+.1f} (+-{best['ci95']:.1f}).")
                    out.append("")
                top = p["rows"][0] if p.get("rows") else None
                if p.get("swapped"):
                    out.append(f"Gloves and belt as a pair: {p['swapped'][0]} + {p['swapped'][1]} replaced {p['worn'][0]} + {p['worn'][1]} "
                               f"({p['check']['delta']:+.1f} +-{p['check']['ci95']:.1f} at 50,000 fights).")
                elif top:
                    out.append(f"Gloves and belt as a pair: nothing beats the worn pair beyond the error; the best other pair is "
                               f"{top['hands']} + {top['waist']} at {top['delta']:+.1f} (+-{top['ci95']:.1f}).")
                out.append("")
            f = folder / f"weights_{build}.json"
            if f.exists():
                w = J(f)["weights"]
                out.append("Stat weights at this list (attack power = 1): " +
                           ", ".join(f"{k} {v['rel']:.2f}" for k, v in w.items()) + ".")
                out.append("")
            beaten = [(g, r) for g, info in fin["slots"].items() for r in info["runners"] if r["delta"] > r["ci95"]]
            for g, r in beaten:
                out.append(f"NOTE: in {SLOT_NAMES[g]} the runner-up {r['name']} reads {r['delta']:+.1f} (+-{r['ci95']:.1f}) above the pick.")
            if beaten:
                out.append("")
    head = ["| List | 21 / 23 Dec list on v1.0.181 | This search | Gain |", "|---|---|---|---|"]
    for t, a, b, d, ci in summary:
        head.append(f"| {t} | {a:,.1f} | {b:,.1f} | {d:+.1f} (+-{ci:.1f}) |")
    text = NL.join(head + [""] + out) + NL
    name = "tables_181.md" if modes == ["pre3", "raid"] else "tables_181_" + "_".join(modes) + ".md"
    with open(bis.BASE / name, "w", encoding="utf-8", newline=NL) as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
