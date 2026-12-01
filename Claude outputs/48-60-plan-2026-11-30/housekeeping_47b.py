"""After chapter 47b: TOC file lists, tarcheck zone name, check_guide baseline line numbers for chapter 54,
chapter 54 money total, the round-2 route file. Exact-match replacements; nothing is written unless all match."""
import sys, os
R = sys.argv[1]
def rep(path, pairs):
    p = os.path.join(R, path); b = open(p, "rb").read()
    for old, new, n in pairs:
        c = b.count(old.encode("ascii"))
        assert c == n, (path, old[:50], c)
        b = b.replace(old.encode("ascii"), new.encode("ascii"))
    return p, b
todo = []
for toc in ("Guidelime_ForeverShaman.toc", "Guidelime_ForeverShaman_Forever.toc"):
    todo.append(rep("guide/Guidelime_ForeverShaman/" + toc, [("47_FeralasI.lua\n", "47_FeralasI.lua\n47b_Shendralas.lua\n", 1)]))
todo.append(rep("tooling/tarcheck.py", [("'Thousand Needles': 400, 'Riverglades': 16591,", "'Thousand Needles': 400, 'Riverglades': 16591, \"Shen'dralas\": 16651,", 1)]))
todo.append(rep("tooling/check_guide_baseline.txt", [
    ("54_Maraudon.lua:44: optional quest step without [G]", "54_Maraudon.lua:45: optional quest step without [G]", 1),
    ("54_Maraudon.lua:66: optional quest step without [G]", "54_Maraudon.lua:68: optional quest step without [G]", 1),
    ("54_Maraudon.lua:66: [QA7066] Seed of Life", "54_Maraudon.lua:68: [QA7066] Seed of Life", 1)]))
todo.append(rep("guide/Guidelime_ForeverShaman/54_Maraudon.lua", [("Six normal quests, 31,600 XP and 1g 40s,", "Six normal quests, 31,600 XP and 1g 95s,", 1)]))
todo.append(rep("docs/40-50-route-2026-11-12.txt", [
    ("== 48 The Hinterlands |", "== 47b Shen'dralas (new hub) | wants 43 | zones 405 16651\n92914 96010 96018 93016 93394 93341 93362 93594 93450 93546 96060 93568\n== 48 The Hinterlands |", 1),
    ("| wants 48 | zones 440 405 2100\n7067 7041 7044 7046 7065\n", "| wants 48 | zones 440 405 2100 16651\n7067 7041 7044 7046 7065 93404\n", 1)]))
for p, b in todo: open(p, "wb").write(b)
print("written", len(todo), "files")
