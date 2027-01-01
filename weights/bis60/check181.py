"""31 Dec 2026: small check of the finished level-60 lists (21 Dec, v1.0.115) on simulator v1.0.181.

Scratch only: the sim cache, the setup files and the result go under the scratch folder, nothing in the repo is
written. The finished gear is read from weights/bis60/results-v1.0.115/<mode>/final_<build>.json.

  python -I check181.py <repo root> <scratch folder> probe      parse one setup, time one sim
  python -I check181.py <repo root> <scratch folder> dbdiff     item rows of the lists, v1.0.115 against v1.0.181
  python -I check181.py <repo root> <scratch folder> run        the check

The setup is bis.setup_text (the version's defaults.siml with his talents and professions, no swap set, no
explosives) with three more rules, because the v1.0.181 defaults changed: the race is Dwarf (the file now says
Windshaper Skyborne), the Goblin Sapper Charge leaves the "extra" list although that list now runs over several
lines, and the weapon imbue can be named.
"""
import copy
import json
import os
import subprocess
import sys
import time
from pathlib import Path

os.environ["DO_NOT_TRACK"] = "1"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
REPO, SCRATCH, CMD = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sys.path.insert(0, str(REPO / "weights" / "bis60"))
import bis  # noqa: E402

NL = chr(10)
LISTS = REPO / "weights" / "bis60" / "results-v1.0.115"
N, SEED_CHECK = 50000, 20261231
TOTEMS = {"pre": [272432, 23199, 272433, 22395, 23200, 228176],
          "raid": [272432, 23199, 272433, 22395, 23200, 228176, 278963, 278440]}
IMBUES = ["elemental_sharpening_stone", "shadow_oil", "frost_oil", "dense_sharpening_stone", "dense_weightstone"]

_orig_setup = bis.setup_text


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


bis.setup_text = setup_text


def use(tag):
    bis.TAG = tag
    bis.SIMDIR = REPO / "tooling" / "wowsims" / tag
    bis.EXE = bis.SIMDIR / "bin" / "wowsimcli.exe"
    bis.DB = bis.SIMDIR / "repo" / "assets" / "database" / "db.json"
    bis.DEFAULTS = bis.SIMDIR / "repo" / "ui" / "specs" / "shaman" / "enhancement" / "defaults.siml"
    bis.BASE = SCRATCH / ("results-" + tag)
    bis.CACHE = bis.BASE / "cache.jsonl"
    bis.WORK = SCRATCH / "work"
    bis.BASE.mkdir(parents=True, exist_ok=True)
    bis.WORK.mkdir(parents=True, exist_ok=True)
    bis._db = None
    bis._cache = None
    for p in (bis.EXE, bis.DB, bis.DEFAULTS):
        if not p.exists():
            raise SystemExit(f"{tag}: missing {p}")


def finished(mode, build):
    return json.load(open(LISTS / mode / f"final_{build}.json", encoding="utf-8"))


def probe():
    use("v1.0.181")
    gear = finished("pre", "A")["gear"]
    text = bis.setup_text("A", gear, 50000)
    f = SCRATCH / "probe.siml"
    open(f, "w", encoding="utf-8", newline=NL).write(text)
    p = subprocess.run([str(bis.EXE), "siml", "parse", "-json", str(f)], capture_output=True, text=True, encoding="utf-8")
    print("parse exit", p.returncode, p.stderr[:600])
    js = json.loads(p.stdout)
    pl = js["player"]
    print("race:", pl.get("race"), " professions:", pl.get("profession1"), pl.get("profession2"))
    print("consumables:", json.dumps(pl.get("consumables"))[:900])
    print("talents:", pl.get("talentsString"))
    print("item swap:", json.dumps(pl.get("itemSwap"))[:200], " enable:", pl.get("enableItemSwap"))
    t0 = time.time()
    r = bis.sim("A", gear, 50000)
    print(f"one sim of 50,000 fights: {time.time() - t0:.1f} s   {bis.fmt(r)}   warn: {r.get('warn')!r}")


def dbdiff():
    old = {i["id"]: i for i in json.load(open(REPO / "tooling/wowsims/v1.0.115/repo/assets/database/db.json", encoding="utf-8"))["items"]}
    new = {i["id"]: i for i in json.load(open(REPO / "tooling/wowsims/v1.0.181/repo/assets/database/db.json", encoding="utf-8"))["items"]}
    ids = set(TOTEMS["raid"])
    for mode in ("pre", "raid"):
        for build in ("A", "B"):
            ids |= {s["id"] for s in finished(mode, build)["gear"].values()}
    same = 0
    for i in sorted(ids):
        a, b = old.get(i), new.get(i)
        if a is None or b is None:
            print(i, "missing in", "v1.0.115" if a is None else "v1.0.181")
            continue
        keys = [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
        if not keys:
            same += 1
            continue
        print(i, a["name"])
        for k in keys:
            print("    ", k, ":", json.dumps(a.get(k))[:300], "->", json.dumps(b.get(k))[:300])
    print(f"{len(ids)} items compared, {same} identical")
    print(f"items in the database: {len(old)} -> {len(new)}")


def delta(r, base):
    return r["dps"] - base["dps"], 1.96 * (r["se"] ** 2 + base["se"] ** 2) ** 0.5


def run():
    out = {}
    # The harness on the version of the lists: these should read as the 21 Dec write-up does.
    use("v1.0.115")
    for mode in ("pre", "raid"):
        for build in ("A", "B"):
            fin = finished(mode, build)
            r = bis.sim(build, fin["gear"], N)
            print(f"v1.0.115 {mode:4s} {build}: {bis.fmt(r)}   (21 Dec file: {fin['dps']:.1f})")
            out[f"v1.0.115 {mode} {build}"] = r["dps"]
    use("v1.0.181")
    d = bis.db()
    items = d["_items"]
    for mode in ("pre", "raid"):
        for build in ("A", "B"):
            fin = finished(mode, build)
            gear0 = fin["gear"]
            miss = [s["id"] for s in gear0.values() if s["id"] not in items]
            if miss:
                raise SystemExit(f"{mode} {build}: not in the v1.0.181 database: {miss}")
            base = bis.sim(build, gear0, N)
            print(f"{NL}== v1.0.181 {mode} build {build}: the finished list {bis.fmt(base)}")
            res = dict(base=base["dps"], se=base["se"], totem=[], enchant=[], imbue=[])
            best = {}
            # Totems
            worn_t = gear0["ranged"]["id"]
            rows = []
            for t in TOTEMS[mode]:
                if t == worn_t:
                    continue
                g = copy.deepcopy(gear0)
                g["ranged"] = {"id": t}
                r = bis.sim(build, g, N)
                rows.append((delta(r, base), items[t]["name"], g["ranged"]))
            rows.sort(key=lambda x: -x[0][0])
            print(f"   totem worn: {items[worn_t]['name']}")
            for (dv, ci), name, spec in rows:
                print(f"     {dv:+6.1f} +-{ci:.1f}  {name}")
                res["totem"].append((round(dv, 2), round(ci, 2), name))
            if rows and rows[0][0][0] > rows[0][0][1]:
                best["ranged"] = rows[0][2]
            # Weapon enchants
            wspec = gear0["main_hand"]
            rows = []
            for e in bis.enchant_options(items[wspec["id"]]):
                if e["effectId"] == wspec.get("enchant"):
                    continue
                g = copy.deepcopy(gear0)
                g["main_hand"] = dict(wspec, enchant=e["effectId"])
                r = bis.sim(build, g, N)
                rows.append((delta(r, base), e["name"], g["main_hand"]))
            rows.sort(key=lambda x: -x[0][0])
            print(f"   weapon: {bis.name_of(wspec)}, enchant worn: {bis.enchant_name(wspec)}")
            for (dv, ci), name, spec in rows:
                print(f"     {dv:+6.1f} +-{ci:.1f}  {name}")
                res["enchant"].append((round(dv, 2), round(ci, 2), name))
            if rows and rows[0][0][0] > rows[0][0][1]:
                best["main_hand"] = rows[0][2]
            # Weapon imbue (the default of this version is the Elemental Sharpening Stone)
            rows = []
            for im in IMBUES[1:]:
                r = bis.sim(build, gear0, N, imbue=im)
                rows.append((delta(r, base), im))
            rows.sort(key=lambda x: -x[0][0])
            print(f"   imbue in the setup: {IMBUES[0]}")
            best_imbue = None
            for (dv, ci), im in rows:
                print(f"     {dv:+6.1f} +-{ci:.1f}  {im}")
                res["imbue"].append((round(dv, 2), round(ci, 2), im))
            if rows and rows[0][0][0] > rows[0][0][1]:
                best_imbue = rows[0][1]
            # The winners together, on another seed, against the list on that seed.
            if best or best_imbue:
                g = copy.deepcopy(gear0)
                g.update(best)
                b2 = bis.sim(build, gear0, N, seed=SEED_CHECK)
                r2 = bis.sim(build, g, N, seed=SEED_CHECK, imbue=best_imbue)
                dv, ci = delta(r2, b2)
                what = ", ".join([bis.name_of(s) + (" + " + bis.enchant_name(s) if k == "main_hand" else "") for k, s in best.items()]
                                 + ([best_imbue] if best_imbue else []))
                print(f"   winners together on the check seed: {r2['dps']:.1f} against {b2['dps']:.1f}  ({dv:+.1f} +-{ci:.1f})  {what}")
                res["together"] = dict(dps=r2["dps"], base=b2["dps"], delta=dv, ci=ci, what=what)
            else:
                print("   nothing beats the list beyond the error")
            out[f"v1.0.181 {mode} {build}"] = res
    with open(SCRATCH / "check181.json", "w", encoding="utf-8", newline=NL) as fh:
        json.dump(out, fh, indent=1)
        fh.write(NL)


if __name__ == "__main__":
    {"probe": probe, "dbdiff": dbdiff, "run": run}[CMD]()
