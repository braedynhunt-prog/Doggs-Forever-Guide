"""Chapter 78 after wave 5 (30 Nov 2026, main session): chapters 72 and 75 accept Unsealing Blackthorne Pact 96676 and
the two Praise quests (93551, 92102) as plain steps, so their hand-ins in chapter 78, and Ends Meet 93567 behind
Praise 92102, become plain steps too. Exact-match byte edits; run once.  Usage: python wire_78_carried.py <repo root>"""
import sys, os
p = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman", "78_MountHyjalIII.lua")
b = open(p, "rb").read()
E = [
 ("[O]Only if you hold Unsealing Blackthorne Pact: at [TAR249234",
  "Unsealing Blackthorne Pact (from Master Mathias Shaw in chapter 72): at [TAR249234"),
 ("[O]Only if you hold Praise (92102, from the Great Lift): at the [TAR265375",
  "Praise (92102, from the Great Lift in chapter 75): at the [TAR265375"),
 ("[O]Only if you hold Praise (93551, from Lake Everstill): at the [TAR265375",
  "Praise (93551, from Lake Everstill in chapter 72): at the [TAR265375"),
 ("[O]Only with Ends Meet: stay by the Veteran", "Ends Meet: stay by the Veteran"),
 ("[O]Only with Ends Meet: at the [TAR265375", "Ends Meet: at the [TAR265375"),
 ("Twenty plain quests: 67,770 XP and 10g 12s 56c of quest money.",
  "Twenty-four plain quests: 91,320 XP and 10g 57s 56c of quest money, four of them carried in from the Eastern Kingdoms and the Great Lift (Unsealing Blackthorne Pact, the two Praise quests and Ends Meet, 23,550 XP)."),
 (" Only if you hold them: Unsealing Blackthorne Pact, the two Praise quests with Ends Meet, Demon Hunter's Hunter and Hol'anyee's Big Book of Big Lizards (24,670 XP together).", ""),
 ("Only if you hold them: Unsealing Blackthorne Pact (96676, from Master Mathias Shaw in Stormwind after A Shaw Deal) to Johun; Praise (92102, from the Great Lift in Thousand Needles) and Praise (93551, from Lake Everstill in Redridge) to the Veteran at Mourning's Rest",
  "From chapter 72: Unsealing Blackthorne Pact (96676, from Master Mathias Shaw in Stormwind) goes to Johun and Praise (93551, from Lake Everstill in Redridge) to the Veteran at Mourning's Rest; from chapter 75: Praise (92102, from the Great Lift in Thousand Needles) to the same Veteran, who then gives Ends Meet"),
 (" Only if you held them: Unsealing Blackthorne Pact (96676), Praise (92102, 93551), Ends Meet (93567).",
  " Carried in and handed in as well: Unsealing Blackthorne Pact (96676) and Praise (93551) from chapter 72, Praise (92102) from chapter 75, and Ends Meet (93567) behind it."),
 ("Quest money this chapter: 10g 12s 56c on the plain quests.", "Quest money this chapter: 10g 57s 56c on the plain quests."),
]
for old, new in E:
    assert b.count(old.encode("ascii")) == 1, old[:60]
    b = b.replace(old.encode("ascii"), new.encode("ascii"))
open(p, "wb").write(b)
print("edits applied:", len(E))
