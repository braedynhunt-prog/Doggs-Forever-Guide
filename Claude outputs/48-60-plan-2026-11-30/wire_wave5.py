"""Wire chapters 71-82 after the fifth writer wave (30 Nov 2026, main session): [NX] links 71 > 72 > ... > 82 (82 is
the last chapter and gets none) and both TOC file lists. Run once.  Usage: python wire_wave5.py <repo root>"""
import sys, os
G = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman")
CLOSE = b']], "Forever Shaman 30-60")'
ORDER = [("71_MountHyjalII.lua", "56-57 Mount Hyjal II"), ("72_LowerBlackrockSpire.lua", "56-57 Lower Blackrock Spire"),
         ("73_StratholmeLive.lua", "57-58 Stratholme: the Live Side"), ("74_StratholmeUndead.lua", "58-59 Stratholme: the Undead Side"),
         ("75_DireMaulEast.lua", "57-58 Dire Maul East"), ("76_DireMaulNorth.lua", "58-59 Dire Maul North"),
         ("77_DireMaulWest.lua", "58-59 Dire Maul West"), ("78_MountHyjalIII.lua", "58-59 Mount Hyjal III"),
         ("79_Scholomance.lua", "59-60 Scholomance"), ("80_ScholomanceII.lua", "60-60 Scholomance: the Lich"),
         ("81_ShapersTerrace.lua", "59-60 The Shaper's Terrace"), ("82_UpperBlackrockSpire.lua", "59-60 Upper Blackrock Spire")]
out = {}
for i, (fn, title) in enumerate(ORDER):
    b = open(os.path.join(G, fn), "rb").read()
    assert b.count(("[N %s]" % title).encode("ascii")) == 1, (fn, "title")
    assert b"[NX " not in b, (fn, "has an NX already")
    assert b"\r" not in b and all(c < 128 for c in b), (fn, "bytes")
    if i + 1 == len(ORDER): continue
    body = b.rstrip(b"\n")
    assert body.endswith(CLOSE), fn
    head = body[:-len(CLOSE)].rstrip(b"\n")
    out[fn] = head + b"\n\n[NX " + ORDER[i + 1][1].encode("ascii") + b"]\n" + CLOSE + b"\n"
for toc in ("Guidelime_ForeverShaman.toc", "Guidelime_ForeverShaman_Forever.toc"):
    b = open(os.path.join(G, toc), "rb").read()
    old = b"71_MountHyjalII.lua\n78_MountHyjalIII.lua\n"
    assert b.count(old) == 1 and b"72_LowerBlackrockSpire.lua" not in b
    new = b"".join(fn.encode("ascii") + b"\n" for fn, _ in ORDER)
    out[toc] = b.replace(old, new)
for fn, b in out.items(): open(os.path.join(G, fn), "wb").write(b)
print("written", len(out), "files")
