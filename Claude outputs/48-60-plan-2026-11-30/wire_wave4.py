"""Wire chapters 68-71 (and register 78) after the fourth writer wave (30 Nov 2026, main session): [NX] links
67 > 68 > 69 > 70 > 71 and both TOC file lists. Run once.  Usage: python wire_wave4.py <repo root>"""
import sys, os
G = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman")
CLOSE = b']], "Forever Shaman 30-60")'
NX = {"67_PlaguelandsII.lua": "54-55 Mount Hyjal", "68_MountHyjalI.lua": "55-56 Blackrock Depths II",
      "69_BlackrockDepthsII.lua": "55-56 Blackmaw Hold", "70_BlackmawHold.lua": "56-57 Mount Hyjal II"}
TITLES = {"68_MountHyjalI.lua": "54-55 Mount Hyjal", "69_BlackrockDepthsII.lua": "55-56 Blackrock Depths II",
          "70_BlackmawHold.lua": "55-56 Blackmaw Hold", "71_MountHyjalII.lua": "56-57 Mount Hyjal II"}
out = {}
for fn, t in TITLES.items():
    b = open(os.path.join(G, fn), "rb").read()
    assert b.count(("[N %s]" % t).encode("ascii")) == 1, (fn, "title")
for fn, nxt in NX.items():
    b = open(os.path.join(G, fn), "rb").read()
    assert b"[NX " not in b, (fn, "has an NX already")
    body = b.rstrip(b"\n")
    assert body.endswith(CLOSE), fn
    head = body[:-len(CLOSE)].rstrip(b"\n")
    out[fn] = head + b"\n\n[NX " + nxt.encode("ascii") + b"]\n" + CLOSE + b"\n"
for toc in ("Guidelime_ForeverShaman.toc", "Guidelime_ForeverShaman_Forever.toc"):
    b = open(os.path.join(G, toc), "rb").read()
    old = b"67_PlaguelandsII.lua\n"
    assert b.count(old) == 1 and b"68_MountHyjalI.lua" not in b
    out[toc] = b.replace(old, old + b"68_MountHyjalI.lua\n69_BlackrockDepthsII.lua\n70_BlackmawHold.lua\n71_MountHyjalII.lua\n78_MountHyjalIII.lua\n")
for fn, b in out.items(): open(os.path.join(G, fn), "wb").write(b)
print("written", len(out), "files")
