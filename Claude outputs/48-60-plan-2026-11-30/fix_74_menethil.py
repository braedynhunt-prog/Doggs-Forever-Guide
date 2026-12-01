"""Chapter 74 (Stratholme, undead side), 30 Nov 2026, main session: Menethil's Gift 5463 > 5464 cannot open here (it
needs The Dying, Ras Frostwhisper 5462, which follows Scholomance); chapter 80 makes its own Stratholme visit for it.
The five optional lines go and the notes say where the quest is done. Run once.  Usage: python fix_74_menethil.py <repo root>"""
import sys, os
p = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman", "74_StratholmeUndead.lua")
L = open(p, "rb").read().split(b"\n")
DROP = [b"[O]Only if Leonid offers it: at [TAR11036", b"[OC]|cffffcc00?|r Only with Menethil's Gift: the Menethil's Gift object starts",
        b"[O]Only with Menethil's Gift: at Menethil's Gift, place the Keepsake", b"[O]Menethil's Gift not found: abandon Menethil's Gift [QS5463]",
        b"[O]Only with Menethil's Gift: at [TAR11036"]
for d in DROP:
    hit = [i for i, l in enumerate(L) if l.startswith(d)]
    assert len(hit) == 1, d
    del L[hit[0]]
b = b"\n".join(L)
E = [
 ("The route runs Scholomance after this chapter, so expect it closed and skip its lines; the second Scholomance visit takes it with its own trip into Stratholme",
  "The route runs Scholomance after this chapter, so it is closed here and has no lines; chapter 80, the second Scholomance visit, takes it with its own trip into Stratholme"),
 ("The Great Ezra Grimm), Menethil's Gift only if the Scholomance chain reached it, and the In Dreams chain,",
  "The Great Ezra Grimm) and the In Dreams chain,"),
 ("each handed in or abandoned; Menethil's Gift (5463 at the object, 5464 at Leonid) only if Leonid offered it; Find Myranda",
  "each handed in or abandoned; Find Myranda"),
]
for old, new in E:
    assert b.count(old.encode("ascii")) == 1, old[:50]
    b = b.replace(old.encode("ascii"), new.encode("ascii"))
assert b"[QA5463" not in b and b"[QT5464" not in b
open(p, "wb").write(b)
print("lines now:", b.count(b"\n"))
