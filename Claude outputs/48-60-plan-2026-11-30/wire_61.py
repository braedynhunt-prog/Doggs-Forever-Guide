"""Wire chapter 61: chapter 60 links to it, its arrival level becomes a range, TOC lists, baselines."""
import sys, os, subprocess
R = sys.argv[1]; G = os.path.join(R, "guide", "Guidelime_ForeverShaman")
E = {
 "60_SunkenTemple.lua": [("the Burning Steppes: the next chapter starts here in Stormwind, at Brohann Caskbelly\n]], \"Forever Shaman 30-60\")",
   "Un'Goro Crater again: chapter 61 starts here in Stormwind, at Brohann Caskbelly, with the hearth at Aerie Peak\n\n[NX 49-50 Un'Goro Crater II]\n]], \"Forever Shaman 30-60\")")],
 "61_UnGoroII.lua": [("this chapter wants level 51 and you arrive at about 49.0.",
   "this chapter wants level 51 and you arrive at about 48.2 on the required quests alone, about 48.9 with the optional dungeon quests of chapters 43-54. Under 49 on arrival, the Tier C quests (Roll the Bones, Beware of Pterrordax) and Shizzle's Flyer stay closed until you turn 49 in the crater: do the level-48 quests first.")],
 "Guidelime_ForeverShaman.toc": [("60_SunkenTemple.lua\n", "60_SunkenTemple.lua\n61_UnGoroII.lua\n")],
 "Guidelime_ForeverShaman_Forever.toc": [("60_SunkenTemple.lua\n", "60_SunkenTemple.lua\n61_UnGoroII.lua\n")],
}
out = {}
for fn, eds in E.items():
    b = open(os.path.join(G, fn), "rb").read()
    for old, new in eds:
        assert b.count(old.encode("ascii")) == 1, (fn, old[:50], b.count(old.encode("ascii")))
        b = b.replace(old.encode("ascii"), new.encode("ascii"))
    out[fn] = b
for fn, b in out.items(): open(os.path.join(G, fn), "wb").write(b)
# check_guide baseline: the carried Alcaz lead-in
cg = subprocess.run([sys.executable, os.path.join(R, "tooling", "check_guide.py")], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.splitlines()
new = [l for l in cg if l.startswith("61_UnGoroII.lua") and "[QA95194]" in l]
assert len(new) == 1, new
p = os.path.join(R, "tooling", "check_guide_baseline.txt")
lines = open(p, "rb").read().decode("utf-8").split("\n")
i = max(k for k, l in enumerate(lines) if "is never turned in or skipped" in l)
lines.insert(i + 1, new[0])
open(p, "wb").write("\n".join(lines).encode("utf-8"))
print("written", len(out), "files; baseline +1:", new[0][:90])
