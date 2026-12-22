"""
Read the live Wowhead Forever tooltip of every crafted, raid, no-source and trinket candidate, and of the ids given on
the command line, and record what the simulator's database does not hold or may hold wrongly: a profession the item
needs to be worn or used, how it binds, and a "Classes:" line.

    python -I weights/bis60/reqcheck.py [extra item ids ...]   -> results-<TAG>/tooltip_requirements.json

One request per second to nether.wowhead.com (the endpoint tooling/fetch_tooltips.py uses). Writes no tooltip cache.
"""
import sys, json, re, time, html, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bis  # noqa: E402
OUT = bis.BASE
NL = chr(10)
PROFS = "Engineering|Blacksmithing|Leatherworking|Tailoring|Alchemy|Enchanting|Mining|Skinning|Herbalism"

def fetch(item_id):
    req = urllib.request.Request("https://nether.wowhead.com/forever/tooltip/item/%d" % item_id, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.loads(r.read().decode("utf-8"))
    t = d.get("tooltip", "")
    t = re.sub("<br ?/?>|</tr>|</div>|</td>", " | ", t)
    t = html.unescape(re.sub("<[^>]+>", "", t))
    return d.get("name", ""), re.sub("[ ]+", " ", t)

def main():
    pools = json.load(open(OUT / "pools.json", encoding="utf-8"))
    ids = {}
    for g, p in pools.items():
        if g.startswith("_"): continue
        for c in p["pool"]:
            if c["cls"] in ("crafted", "raid", "unknown", "vendor-unknown") or g == "trinket": ids[c["id"]] = c["name"]
    for a in sys.argv[1:]:
        ids[int(a)] = ids.get(int(a), "")
    res = {}
    for n, (item_id, name) in enumerate(sorted(ids.items())):
        try:
            nm, tip = fetch(item_id)
        except Exception as e:
            res[str(item_id)] = dict(name=name, error=str(e)[:100]); print(item_id, name, "ERROR", str(e)[:80]); continue
        req = re.findall("Requires ((?:%s) [(]?[0-9]+[)]?)" % PROFS, tip)
        bind = (re.search("Binds when (picked up|equipped|used)", tip) or [None, ""])[1]
        lvl = (re.search("Requires Level ([0-9]+)", tip) or [None, ""])[1]
        classes = (re.search("Classes: ([A-Za-z, ]+?) *[|]", tip) or [None, ""])[1]
        res[str(item_id)] = dict(name=nm or name, requires=req, binds=bind, req_level=lvl, classes=classes)
        if req or (classes and "Shaman" not in classes):
            print("%7d %-36s requires %-28s binds when %-10s classes %s" % (item_id, nm or name, ", ".join(req) or "-", bind or "?", classes or "-"), flush=True)
        time.sleep(1.0)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "tooltip_requirements.json", "w", encoding="utf-8", newline=NL) as fh:
        json.dump(dict(pulled=time.strftime("%Y-%m-%d"), source="nether.wowhead.com/forever/tooltip/item/<id>", items=res), fh, indent=1); fh.write(NL)
    print("checked", len(res), "items;", sum(1 for v in res.values() if v.get("requires")), "need a profession;",
          sum(1 for v in res.values() if v.get("binds") == "picked up"), "bind when picked up;",
          sum(1 for v in res.values() if v.get("classes") and "Shaman" not in v["classes"]), "are for other classes;",
          sum(1 for v in res.values() if v.get("error")), "errors")

if __name__ == "__main__":
    main()
