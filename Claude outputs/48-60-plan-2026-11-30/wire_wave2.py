"""Wire chapters 62-65 after the second writer wave (30 Nov 2026, main session): [NX] links, hearth notes, the Felnok
Steelspring hand-in carried from chapter 63 to Everlook, chapter 59's reference to the second Felwood chapter,
chapter 64's title range (its last gate needs 52), TOC file lists.
Exact-match replacements; nothing is written unless every fragment matches once.  Usage: python wire_wave2.py <repo root>"""
import sys, os
G = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman")
END = "\n]], \"Forever Shaman 30-60\")"
E = {
 "61_UnGoroII.lua": [("with the hearth bound in Gadgetzan" + END, "with the hearth bound in Gadgetzan\n\n[NX 49-50 Alcaz Prison]" + END)],
 "62_AlcazPrison.lua": [("with the hearth bound at Theramore" + END, "with the hearth bound at Theramore\n\n[NX 49-50 Blackrock Depths I]" + END)],
 "63_BurningSteppesBRD.lua": [
  ("you start in Stormwind where chapter 62 ended. Do not use the hearthstone until you bind Ironforge in this chapter.",
   "you start in Stormwind where chapter 62 ended, with the hearth at Theramore: do not use the hearthstone until you bind Ironforge in this chapter."),
  ("with the hearth bound in Ironforge" + END, "with the hearth bound in Ironforge\n\n[NX 50-52 Western Plaguelands]" + END)],
 "64_WesternPlaguelandsI.lua": [
  ("[N 50-51 Western Plaguelands]", "[N 50-52 Western Plaguelands]"),
  ("hearth stays where chapter 63 left it", "hearth stays at Ironforge, where chapter 63 bound it"),
  ("where chapter 63 left it (not bound or used here)", "at Ironforge (not bound or used here)"),
  ("the hearth is still where chapter 63 bound it (Chillwind Camp has no inn)" + END,
   "the hearth is still at Ironforge (Chillwind Camp has no inn)\n\n[NX 51-52 Felwood and Winterspring]" + END)],
 "65_FelwoodWinterspring.lua": [
  ("hearth stays where chapter 64 left it and is not used here", "hearth stays at Ironforge (bound in chapter 63) until you bind Everlook and is not used before that"),
  ("Whatever chapters 62-64 carry on rides through", "Felnok Steelspring (4808, from Tinkee Steelspring in chapter 63) is handed in at Everlook. Whatever else chapters 62-64 carry on rides through"),
  ("At [TAR11118 Innkeeper Vizzie], bind your Hearthstone to [S Everlook] [G61.4,38.8 Winterspring]\n",
   "At [TAR10468 Felnok Steelspring], [QT4808] (2,700 XP; carried from chapter 63) [G61.6,38.6 Winterspring]\n"
   "At [TAR11118 Innkeeper Vizzie], bind your Hearthstone to [S Everlook] [G61.4,38.8 Winterspring]\n"),
  ("handed in here: Seeking Spiritual Aid (5158),", "handed in here: Felnok Steelspring (4808, carried from chapter 63), Seeking Spiritual Aid (5158),")],
 "59_FelwoodI.lua": [
  ("is picked up and carried to chapter 66.", "is picked up and carried to chapter 65."),
  ("to Islen Waterseer in the Barrens, chapter 66, which goes on", "to Islen Waterseer in the Barrens, chapter 65, which goes on")],
 "Guidelime_ForeverShaman.toc": [("61_UnGoroII.lua\n", "61_UnGoroII.lua\n62_AlcazPrison.lua\n63_BurningSteppesBRD.lua\n64_WesternPlaguelandsI.lua\n65_FelwoodWinterspring.lua\n")],
 "Guidelime_ForeverShaman_Forever.toc": [("61_UnGoroII.lua\n", "61_UnGoroII.lua\n62_AlcazPrison.lua\n63_BurningSteppesBRD.lua\n64_WesternPlaguelandsI.lua\n65_FelwoodWinterspring.lua\n")],
}
out = {}
for fn, eds in E.items():
    b = open(os.path.join(G, fn), "rb").read()
    for old, new in eds:
        c = b.count(old.encode("ascii"))
        assert c == 1, (fn, old[:60], c)
        b = b.replace(old.encode("ascii"), new.encode("ascii"))
    out[fn] = b
for fn, b in out.items(): open(os.path.join(G, fn), "wb").write(b)
print("written", len(out), "files")
