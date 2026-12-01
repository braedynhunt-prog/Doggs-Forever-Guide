"""Wire chapters 58-60 together after the first writer wave: chapter 59 ends at the Emerald Sanctuary (no ride back north),
chapter 60 starts there and flies from Astranaar, hearth notes, chapter 57 links to 58, TOC file lists.
Exact-match replacements; nothing is written unless every fragment matches once."""
import sys, os
G = os.path.join(sys.argv[1], "guide", "Guidelime_ForeverShaman")
E = {
 "59_FelwoodI.lua": [
  ("back south for the last hand-ins and north again to the Talonbranch flight master, where the Sunken Temple chapter starts.]",
   "back south for the last hand-ins at the Emerald Sanctuary, where the Sunken Temple chapter starts.]"),
  ("The hearth stays where chapter 58 left it: this chapter neither binds nor uses it",
   "The hearth stays at Gadgetzan, bound in chapter 58: this chapter neither binds nor uses it"),
  ("The chapter ends at the Talonbranch Glade flight master with that flight point taken",
   "The chapter takes the Talonbranch Glade flight point and ends at the Emerald Sanctuary"),
  ("nothing for Felwood. The quests chapter 58's Check line carries on ride through untouched",
   "nothing for Felwood. Into the Depths (3446) and Secret of the Circle (3447), from Marvon in chapter 58, ride through to chapter 60"),
  ("Ride back north on the main road to Talonbranch Glade and its flight master, about 60 units (the next chapter starts here) [G62.5,24.2 Felwood]\n", ""),
  ("the Sunken Temple: chapter 60 starts at Mishellena, the Talonbranch Glade flight master",
   "the Sunken Temple: chapter 60 starts here at the Emerald Sanctuary with the ride south to Astranaar"),
 ],
 "60_SunkenTemple.lua": [
  ("you start at the Talonbranch Glade flight master where chapter 59 ended; the hearth is wherever chapter 59 left it, and you bind Aerie Peak here",
   "you start at the Emerald Sanctuary in Felwood where chapter 59 ended, with the hearth at Gadgetzan, and you bind Aerie Peak here"),
  ("At [TAR12578 Mishellena], |cFFfff8a3Fly to [F Auberdine]|r (which flight points the game routes it through is |cffffcc00unverified|r) [G62.5,24.2 Felwood]\n",
   "Ride south out of Felwood and back to Astranaar, the way chapter 59 came in (the road is not in the data, |cffffcc00unverified|r) [G34.4,48.0 Ashenvale]\n"
   "At [TAR4267 Daelyshia], |cFFfff8a3Fly to [F Auberdine]|r [G34.4,48.0 Ashenvale]\n"),
  ("(the bind chapter 59 left ends here;", "(the Gadgetzan bind from chapter 58 ends here;"),
 ],
 "57_Ironforge.lua": [
  ("the Temple of Atal'Hakkar and the carried hand-ins\n]], \"Forever Shaman 30-60\")",
   "the Temple of Atal'Hakkar and the carried hand-ins\n\n[NX 47-48 Loose Ends]\n]], \"Forever Shaman 30-60\")"),
 ],
 "Guidelime_ForeverShaman.toc": [("57_Ironforge.lua\n", "57_Ironforge.lua\n58_LooseEnds.lua\n59_FelwoodI.lua\n60_SunkenTemple.lua\n")],
 "Guidelime_ForeverShaman_Forever.toc": [("57_Ironforge.lua\n", "57_Ironforge.lua\n58_LooseEnds.lua\n59_FelwoodI.lua\n60_SunkenTemple.lua\n")],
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
