"""Wire chapters 66 and 67 after the third writer wave (30 Nov 2026, main session): [NX] links 65 > 66 > 67,
chapter 67's title range (its last gates need 53), TOC file lists, baselines for the carried quests.
Exact-match replacements; nothing is written unless every fragment matches once.  Usage: python wire_wave3.py <repo root>"""
import sys, os, subprocess
R = sys.argv[1]; G = os.path.join(R, "guide", "Guidelime_ForeverShaman")
END = "\n]], \"Forever Shaman 30-60\")"
E = {
 "65_FelwoodWinterspring.lua": [("with the hearth bound in Everlook" + END, "with the hearth bound in Everlook\n\n[NX 50-51 Blasted Lands]" + END)],
 "66_BlastedLands.lua": [("the hearth is still at Everlook" + END, "the hearth is still at Everlook\n\n[NX 51-53 The Plaguelands]" + END)],
 "67_PlaguelandsII.lua": [("[N 51-52 The Plaguelands]", "[N 51-53 The Plaguelands]")],
 "Guidelime_ForeverShaman.toc": [("65_FelwoodWinterspring.lua\n", "65_FelwoodWinterspring.lua\n66_BlastedLands.lua\n67_PlaguelandsII.lua\n")],
 "Guidelime_ForeverShaman_Forever.toc": [("65_FelwoodWinterspring.lua\n", "65_FelwoodWinterspring.lua\n66_BlastedLands.lua\n67_PlaguelandsII.lua\n")],
}
out = {}
for fn, eds in E.items():
    b = open(os.path.join(G, fn), "rb").read()
    for old, new in eds:
        c = b.count(old.encode("ascii"))
        assert c == 1, (fn, old[:60], c)
        b = b.replace(old.encode("ascii"), new.encode("ascii"))
    out[fn] = b
for fn, b in out.items(): open(os.path.join(G, fn), "wb").write(b)   # run once: a second run fails its asserts
print("written", len(out), "files")
run = lambda a: subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.splitlines()
p = os.path.join(R, "tooling", "check_guide_baseline.txt")
lines = open(p, "rb").read().decode("utf-8").split("\n")
cg = [l for l in run([os.path.join(R, "tooling", "check_guide.py")]) if l.strip() and "quest events across" not in l]
key = lambda l: l[:110]
have = set(key(l) for l in lines if l.strip()); now = set(key(l) for l in cg)
new = [l for l in cg if key(l) not in have]; gone = [l for l in lines if l.strip() and key(l) not in now]
print("check_guide new:"); [print("   " + l[:170]) for l in new]
print("check_guide gone:"); [print("   " + l[:170]) for l in gone]
ok_new = ("[QA96812]", "[QA3512]", "[QA4986]")
if "--apply" in sys.argv:
    assert all(any(w in l for w in ok_new) for l in new), "unexpected new finding: fix first"
    keep = [l for l in lines if l not in gone]
    i = max(k for k, l in enumerate(keep) if "is never turned in or skipped" in l)
    keep[i + 1:i + 1] = new
    open(p, "wb").write("\n".join(keep).encode("utf-8"))
    print("baseline rows:", len([l for l in lines if l.strip()]), "->", len([l for l in keep if l.strip()]))
