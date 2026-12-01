"""Chapter money totals and two level figures in chapters 46-57 after the 30 Nov data (main session, after the edit agent).
Each fragment must match exactly the stated number of times; nothing is written unless every file passes."""
import sys, os
G = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman")
EDITS = {
 "46_TanarisI.lua": [("(~12% - budget ~25 kills; plain Rocs only, Fire Rocs drop it at ~5%)", "(~16% - budget ~19 kills; Rocs and Fire Rocs drop it alike)", 1)],
 "52_SearingGorge.lua": [("60,540 XP and 9g of quest money", "60,540 XP and 8g 65s of quest money", 1)],
 "53_TanarisII.lua": [("and 1g 95s of quest money", "and 4g 55s of quest money", 1), ("Quest money this chapter: 1g 95s", "Quest money this chapter: 4g 55s", 1)],
 "55_Azshara.lua": [
  ("on quest XP alone you are about 7,300 XP short of 47 when the level-45 quests are done: kill",
   "on the required quests alone you are about 45,000 XP short of 47 when the level-45 quests are done (the optional dungeon quests of chapters 43, 51, 52 and 54 are worth about twice that, so you may well be 47 by now). If you are not: kill", 1),
  ("and 5g 3s of quest money", "and 10g 49s of quest money", 1),
  ("required quests pay 5g 3s, plus 1g for Korsa", "required quests pay 10g 49s, plus 2g 83s for Korsa", 1)],
 "56_UnGoro.lua": [
  ("you end Tier A at about 47.8 and may not reach 48", "you end Tier A at about 47.3 and will not reach 48", 1),
  ("Tier A done|r  -  about 47.8 on quest XP", "Tier A done|r  -  about 47.3 on quest XP", 1),
  ("2g 45s", "11g 26s", None),
  ("(23,500 XP, 80s)", "(23,500 XP, 4g 64s)", 1),
  ("(14,100 XP, 85s)", "(14,100 XP, 1g 68s)", 1)],
 "57_Ironforge.lua": [("and 2g 20s of quest money", "and 1g 46s of quest money", 1)],
}
out = {}
for fn, eds in EDITS.items():
    b = open(os.path.join(G, fn), "rb").read()
    assert b.count(b"\r") == 0, fn
    for old, new, n in eds:
        c = b.count(old.encode("ascii"))
        if n is None:
            assert c >= 1, (fn, old, c); print(fn, repr(old), "x", c)
        else:
            assert c == n, (fn, old, c)
        b = b.replace(old.encode("ascii"), new.encode("ascii"))
    out[fn] = b
for fn, b in out.items(): open(os.path.join(G, fn), "wb").write(b)
print("written", len(out), "files")
