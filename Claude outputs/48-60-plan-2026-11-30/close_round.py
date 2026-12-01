"""Close the 30 Nov 2026 round (main session): TOC version 2026.11.30 with a notes sentence in both TOCs, then the zip
rebuilt from the addon folder. Run once.  Usage: python close_round.py <repo root>"""
import sys, os, zipfile
ROOT = sys.argv[1]
G = os.path.join(ROOT, "guide", "Guidelime_ForeverShaman")
NOTE = (" 30 Nov: the guide now runs to 60. New chapters: 47b Shen'dralas (the new Desolace hub, twelve quests) and 58 to 82 - "
        "Loose Ends, Felwood, the Sunken Temple, Un'Goro Crater II, Alcaz Prison, the Burning Steppes with Blackrock Depths in two visits, "
        "the Western and Eastern Plaguelands, Winterspring, the Blasted Lands, Mount Hyjal (new, three chapters), Blackmaw Hold, "
        "Blackrock Spire lower and upper, Stratholme live and undead side, Dire Maul east, north and west, Scholomance in two visits "
        "and the Shaper's Terrace. Forever is short of quests from 48 to 54: every level-check line says how far under you arrive and "
        "names the dungeon to run (your choice, not a step), and chapter 68 does not open before 54. Chapters 46-57: level checks, "
        "quest money and drop chances corrected after the Wowhead refresh of 30 Nov; 47, 48 and 54 hand over to Shen'dralas; "
        "the Image of Archmage Modera stands at 68.6,45.1 in Silverpine (chapters 27, 28, 28d). Chapters 58-82 are unplayed: "
        "what the data does not hold is marked unverified in each chapter.")
assert all(ord(c) < 128 for c in NOTE)
for toc in ("Guidelime_ForeverShaman.toc", "Guidelime_ForeverShaman_Forever.toc"):
    p = os.path.join(G, toc); b = open(p, "rb").read(); L = b.split(b"\n")
    assert b"\r" not in b and L[2].startswith(b"## Notes: ") and L[4] == b"## Version: 2026.11.29.2", toc
    assert b"30 Nov: the guide now runs to 60" not in L[2]
    L[2] = L[2] + NOTE.encode("ascii"); L[4] = b"## Version: 2026.11.30"
    open(p, "wb").write(b"\n".join(L))
names = sorted(os.listdir(G))
assert all(n.endswith((".lua", ".toc")) for n in names), [n for n in names if not n.endswith((".lua", ".toc"))]
toc_list = [l.strip() for l in open(os.path.join(G, "Guidelime_ForeverShaman.toc"), encoding="ascii").read().split("\n") if l.strip().endswith(".lua")]
lua = [n for n in names if n.endswith(".lua")]
assert sorted(toc_list) == sorted(lua), (set(lua) ^ set(toc_list))
zp = os.path.join(ROOT, "guide", "Guidelime_ForeverShaman.zip")
tmp = zp + ".new"
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
    for n in names: z.write(os.path.join(G, n), "Guidelime_ForeverShaman/" + n)
with zipfile.ZipFile(tmp) as z:
    assert z.testzip() is None
    for n in names: assert z.read("Guidelime_ForeverShaman/" + n) == open(os.path.join(G, n), "rb").read(), n
os.replace(tmp, zp)
print("TOC 2026.11.30; zip rebuilt:", len(names), "files, contents equal the folder; lua files", len(lua), "= TOC list", len(toc_list))
