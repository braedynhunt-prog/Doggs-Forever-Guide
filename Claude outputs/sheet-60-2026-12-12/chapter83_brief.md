# Brief: write guide chapter 83, the shaman Tier 0.5 quest chain

You are carrying out a plan Braedyn approved on 12 Dec 2026. Do exactly what this brief says. If something is unclear, blocked or looks wrong, stop and report back; do not guess and do not widen scope.

Repo: `C:\Users\Braedyn\Documents\WoW Forever Atlas` (a git repo; do not commit, stash, checkout or restore anything).

## Goal

Create ONE new file: `guide/Guidelime_ForeverShaman/83_FiveThunders.lua`. It is a Guidelime chapter for Braedyn's Dwarf Shaman on WoW Forever (Alliance): the 29-quest Tier 0.5 chain that trades the Elements dungeon set for the Five Thunders set at Deliana in Ironforge.

Edit no other file. Not the TOC files, not chapter 82, not `tooling/`, not `docs/`, not `lessons.md`, not `CLAUDE.md`. The main session does those.

## Read first

1. `docs/RULES.md`, the section "Writing rules - how the Lua is written", and rules 6, 13 and 14 of "Content rules".
2. `guide/Guidelime_ForeverShaman/82_UpperBlackrockSpire.lua` (the whole file: it is the style to copy) and the travel lines of chapters `72`, `73`, `74`, `75`, `77`, `79` (flight masters with their `[TAR id Name]`, `[F ...]` names, the `[G x,y Zone]` forms, how Blackrock Mountain, Stratholme, Scholomance and Dire Maul entrances are written).
3. `tooling/README.txt` for the qdb row layout. `tooling/guidelib.py` `ZONES` for the zone names a `[G]` may use.

## Hard rules for the file

- First line `Guidelime.registerGuide([[`, last line `]], "Forever Shaman 30-60")`, exactly as chapter 82.
- Line 2: `[N 60 Tier 0.5: The Five Thunders]`. Line 3: a `[D Forever Shaman 30-60 (Braedyn)\\...]` description of two or three sentences. Line 4: `[GA Alliance]`. No `[NX]` line.
- ASCII only. LF line endings. No square brackets anywhere except Guidelime tags (Guidelime drops the whole chapter on a bracket it cannot read). Do not invent tags: use only tags that already occur in chapters 72-82.
- Every quest tag carries its title: `[QA97447 An Earnest Proposition]`. `[QT...]` as the other chapters write it.
- Every step line has an explicit `[G x,y Zone]`, and NPC and mob steps carry `[TAR<id> Name]`. Steps inside a dungeon follow chapter 82 (it uses the entrance point).
- Every step line carries `[A Shaman]` (see how chapter 82 places it on a line).
- Every id and coordinate is looked up in `tooling/qdb/*.json` in the same step it is typed. Names are searched case-insensitively. Anything taken from Classic knowledge is marked `|cffffcc00unverified|r` on the step it concerns.
- No XP or money quotes on quest lines (at 60 quest XP does not count; the chapter says so once in the level check).
- No gear advice: no stats, no scores, no "take the X". Two exceptions, both decided by Braedyn: the wrist choice line says the Enhancement wrists are the Bands of The Five Thunders, and the three pack choices say the Enhancement pack is the one named "Impact's" (the packs are closed boxes).
- Notes go in `[OC]` lines. The chapter opens with the level check only (rule 14), then a Danger or Supplies note if needed. No sources, recaps, "Next" or "Check" notes.
- Elites outside dungeons: label `|cFFFF0000GROUP n+|r`. Here they are required steps, not optional (the chain needs them).
- Kill lines for collections use the guide's form: `Kill [TAR...] for N <item> [QC...] (~rate - budget ~N kills)`. Hold a collected item with `[CI itemId,count]` (as chapter 82 does for the Forged Seal), not with a quest-objective index.
- No buying steps. Things bought on the auction house or from a vendor appear in ONE `[OC]` line per hand-in that starts with `Have:` and lists them with counts. No prices (they are on his sheet), except the two fixed fees and the two vendor prices given below.
- One line per dungeon objective. No interior walkthrough, no boss tactics.
- Do not run these scripts (they rewrite tracked files): `tooling/tip.py`, `tooling/fetch_tooltips.py`, `tooling/gear_calls.py`, `tooling/dungeon_loot.py`, `tooling/verify.py --update-baseline`.

## The level check line (content)

Wants level 58 to accept (every quest of the chain requires 58) and 60 for its dungeon steps: Stratholme (Baron Rivendare 62), Blackrock Depths (the Ring of the Law, Lord Incendius), Dire Maul, Scholomance, and both halves of Blackrock Spire. At 60 quest XP no longer counts. Stage 5 needs Argent Dawn Honored for the Hallowed Brazier: under Honored, stop after stage 4. Open the chapter by hand; it is played beside chapters 72-82, a stage at a time, when the pieces of a stage are in the bags.

## Structure: five stages

Each stage opens with an `[OC]` header in the style of chapter 82's white headers, then its steps in the order below. Quest facts are from QuestieDB Forever 1.1.11 (identical to 1.1.13 for these rows) and the Wowhead Forever pages of 10 Dec 2026.

NPCs: Deliana 230319, Ironforge 43.56,52.65. Mux Manascrambler 16014, Tanaris 52.47,27.23. Vi'el 16015, Winterspring 58.87,78.39. Anthion Harmon 16016, Eastern Plaguelands 26.11,11.3. Ysida Harmon 16031 (inside Stratholme). Falrin Treeshaper 16032 (the Athenaeum in Dire Maul, no coordinates in the data). Bodley 16033 (qdb: zone 10074 at 48.9,63.9; Wowhead draws him at Burning Steppes 32.2,25.4; write the `[G]` the way chapter 72 writes Blackrock Mountain positions and say in your report which you used and what tarcheck says).

### Stage 1 - the Bands (hand-in 1 of 4)

1. Farm step, any time: Bindings of Elements, item 16671, binds on equip. `Have` wording: auction house, or the Stratholme trash - Crimson Monk 11043 (6.4%), Crypt Beast 10413 (5.8%), Crypt Crawler 10412 (5.4%) - or the Splintered Skeleton 10478 of Scholomance (4.6%). Hold with `[CI16671,1]`. Budget: about 17 kills of those mobs per drop on average; it is a by-catch of chapters 73, 74 and 79, do not send him in only for it.
2. At Deliana `[QA97447 An Earnest Proposition]`.
3. Winterspring: kill Frostsabers and Shardtooth bears for 15 Winterspring Blood Samples, item 21928, `[CI21928,15]`. Rates: Shardtooth Mauler 7443 21%, Frostsaber 7431 20%, Elder Shardtooth 7445 18%, Frostsaber Stalker 7432 16%, Frostsaber Cub 7430 15%, Frostsaber Huntress 7433 14%, Shardtooth Bear 7444 7%. Budget about 85 kills (Wowhead counts every kill, with or without the quest). Pick the `[G]` from the qdb spawns of the best droppers.
4. `Have:` 20 gold (the quest takes it).
5. At Deliana `[QT97447]`: the reward is a choice of three wrists; the Enhancement ones are the Bands of The Five Thunders. Then `[QA8922 A Supernatural Device]` (she offers it after the hand-in).

### Stage 2 - the Ghost Revealer

6. Travel to Gadgetzan. At Mux `[QT8922]` `[QA8921 The Ectoplasmic Distiller]`.
7. Farm step: 25 Volcanic Ash, item 22338, from the ground objects "Volcanic Ash" (object 181098, 71 spawn points in the Burning Steppes; read them from `tooling/qdb/object.json` and name the densest area). `[CI22338,25]`.
8. `Have:` 1 Delicate Arcanite Converter, 4 Greater Eternal Essence, 10 Stonescale Oil, 40 gold (the quest takes it).
9. At Mux `[QT8921]` `[QA8924 Hunting for Ectoplasm]`.
10. Three farm steps, each with the Ectoplasmic Distiller (item 21946, `[UI21946 ...]` if chapters 72-82 use `[UI]` that way) set down beside incorporeal undead; the quest text says to place the distiller nearby before harvesting, how long it lasts is not in the data (unverified). 12 each:
    - Scorched Ectoplasm 21937, Silithus: Tortured Druid 12178, Tortured Sentinel 12179 (53%, budget ~23 kills). `[CI21937,12]`
    - Frozen Ectoplasm 21936, Winterspring: Suffering Highborne 7523, Anguished Highborne 7524 (55-57%, budget ~22). `[CI21936,12]`
    - Stable Ectoplasm 21935, Eastern Plaguelands: Death Singer 8542 (52%), Hate Shrieker 8541 (46%), Eyeless Watcher 8539 (43%), Torn Screamer 8540 (31%), Unseen Servant 8538 (25%); budget ~26 on the first three. `[CI21935,12]`
11. At Mux `[QT8924]` `[QA8925 A Portable Power Source]`.
12. Burning Steppes: kill Magma Lord Bokk 16043 (60, not elite; qdb spawn 35.4,57.8, Wowhead shows him walking x35.4-36.8, y55.2-58.8) for the Magma Core 21938 (100%). `[CI21938,1]`
13. At Mux `[QT8925]` `[QA8928 A Shifty Merchant]`.
14. Winterspring, the cave at the mouth of Darkwhisper Gorge: buy the Fel Elemental Rod 21939 from Vi'el (36 gold on his Wowhead vendor list; the quest text says forty). Wowhead types the quest Elite: the demons round the cave are elite, check their rank in qdb and label the step GROUP if they are. This is a vendor purchase the quest itself asks for, so it is a step, with the tag chapters use for a vendor (`[V]` if that is what chapters 72-82 use) or `[CI21939,1]`.
15. At Mux `[QT8928]` `[QA8977 Return to Deliana]`.
16. At Deliana `[QT8977]` `[QA97448 Just Compensation]`.

### Stage 3 - Fists and Girdle (hand-in 2 of 4)

17. Farm step: Cord of Elements 16673, binds on equip: auction house, or Blackrock Spire trash - Quartermaster Zigris 9736 (8.5%), Rage Talon Flamescale 10083 (5.8%), Smolderthorn Witch Doctor 9266 (4.1%), Firebrand Pyromancer 9264 (2.8%), Scarshield Warlock 9257 (2.1%). `[CI16673,1]`. Look Zigris's id up yourself; 9736 is from memory.
18. Farm step: Gauntlets of Elements 16672, binds on equip: auction house, or Pyroguard Emberseer 9816 in the upper spire, 19.0%, about 5 runs. `[CI16672,1]`
19. At Deliana `[QT97448]`: choose the pack named Impact's (the Enhancement one). Then `[QA8929 In Search of Anthion]`.

### Stage 4 - Anthion (hand-in 3 of 4)

20. Eastern Plaguelands, the Stratholme gate at 26.1,11.3: use the Extra-Dimensional Ghost Revealer 22115 and talk to Anthion Harmon's ghost. `[QT8929]` `[QA8945 Dead Man's Plea]`.
21. GROUP, Stratholme: free Ysida Harmon from Baron Rivendare `[QC8945]`. Classic: a 45-minute run to the Baron; the Forever quest text only says rescue (unverified). At Ysida `[QT8945]` `[QA8946 Proof of Life]`.
22. Farm step, same run: Kilt of Elements 16668 from Baron Rivendare 10440, 10.0%, about 10 runs, binds on pickup. `[CI16668,1]`
23. At Anthion `[QT8946]` `[QA8947 Anthion's Strange Request]`.
24. `Have:` 3 Dark Iron Bars, 20 Enchanted Leather, 3 Mooncloth, 4 Cured Rugged Hides.
25. At Anthion `[QT8947]` `[QA8948 Anthion's Old Friend]`.
26. Dire Maul, the Athenaeum: at Falrin Treeshaper `[QT8948]` `[QA8949 Falrin's Vendetta]`. Which door reaches the Athenaeum without a fight is Classic knowledge (unverified); chapters 76 and 77 say how the guide enters.
27. GROUP farm step: 25 Ogre Warbeads 21982 from ogres in Dire Maul or Blackrock Spire. Rates: Gordok Mage-Lord 27%, Gordok Brute 23%, Gordok Warlock 19%, Gordok Captain 19%, Gordok Reaver 15% (Dire Maul North); the Spirestone ogres of the lower spire about 3%. Counted over all kills. `[CI21982,25]`. Look the Gordok ids up.
28. At Falrin `[QT8949]` (the reward is a choice of two necklaces; no advice) `[QA8950 The Instigator's Enchantment]`.
29. GROUP farm step: 1 Jeering Spectre's Essence 22224 from the Eldreth ghosts of Dire Maul West (Eldreth Spectre 11473 2.3%, Eldreth Apparition 11471 2.9%, Eldreth Spirit 11472 1.7%; counted over all kills, with the quest it should come much sooner, unverified). `[CI22224,1]`
30. `Have:` 4 Dark Runes (auction house, or Scholomance: Scholomance Necromancer 34%, its bosses about 50%), 8 Large Brilliant Shards.
31. At Falrin `[QT8950]` `[QA9015 The Challenge]`.
32. GROUP, Blackrock Depths, the Ring of the Law: plant the Banner of Provocation 21986 in the middle while High Justice Grimstone sentences the group; kill Theldren 16059 and his gladiators; loot the Top Piece of Lord Valthalak's Amulet 22047. `[QC9015]`
33. At Anthion `[QT9015]` `[QA97449 Anthion's Parting Words]`.
34. Three farm steps, all bind on pickup: Boots of Elements 16670, Highlord Omokk 9196, lower spire, 16.9%, about 6 runs. Pauldrons of Elements 16669, Gyth 10339, upper spire, 19.9%, about 5 runs. (The Kilt is step 22.) `[CI...]` each.
35. At Deliana `[QT97449]`: choose the pack named Impact's. Then `[QA8960 Bodley's Unfortunate Fate]`.

### Stage 5 - Bodley (hand-in 4 of 4; needs Argent Dawn Honored)

36. Blackrock Mountain, by the door of Blackrock Spire: use the Ghost Revealer to see Bodley. `[QT8960]` `[QA8961 Three Kings of Flame]`.
37. Four items:
    - GROUP, Blackrock Depths: Incendicite of Incendius 21987 from Lord Incendius 9017 (Wowhead 2.9% over all kills).
    - GROUP, upper spire: Ember of Emberseer 21988 from Pyroguard Emberseer 9816 (Wowhead 1.6% over all kills).
    - GROUP 3+, Burning Steppes: Ash of Asharell 279415 from Executor Asharell 270451, 62 elite, qdb 72.2,69.7 (73%).
    - `Have:` a Hallowed Brazier 22014: sold by the Argent Dawn quartermasters (Miranda Breechlock 11536 at Light's Hope Chapel, Lightspark 10857 at Chillwind Camp) at Honored for 126 gold 67 silver; binds on pickup.
    That the first two drop every time with the quest is Classic knowledge (unverified).
38. At Bodley `[QT8961]` `[QA8965 Components of Importance]`. This quest has four class versions; 8965 is the one a shaman is offered (class mask 82).
39. GROUP 3+, Purgation Isle off Hillsbrad (zone 267, about 15,80): Soul Ashes of the Banished 22229 from the elite undead there (Writhing Mage 7075 10%, Cursed Paladin 7071 7.8%, Condemned Monk 7069 6.9%, Condemned Acolyte 7068 5.9%; counted over all kills). `[CI22229,1]`. How to reach the isle is not in the data (Classic: swim from the south coast; unverified).
40. At Bodley `[QT8965]` `[QA8969 The Left Piece of Lord Valthalak's Amulet]`.
41. GROUP, Scholomance: use the Brazier of Beckoning 22052 to summon Kormok 16118 and kill him; loot the Left Piece 21984. The quest text places his death in front of Ras Frostwhisper; that the brazier is used in Ras's room is Classic knowledge (unverified). `[QC8969]`
42. Farm step, same dungeon: Coif of Elements 16667 from Darkmaster Gandling 1853, 9.0%, about 11 runs, binds on pickup. `[CI16667,1]`
43. At Bodley `[QT8969]` `[QA8970 I See Alcaz Island In Your Future...]`.
44. GROUP 3+, Alcaz Island off Dustwallow Marsh: 20 Bloodkelp 22094 from the Strashaz naga (elite 59-61, 26-31%, budget ~70 kills) or from the Baskets of Bloodkelp on the ground (object 181053, three points near 75.1,15.0; every opening gives kelp). `[CI22094,20]`. The boat or swim to the island: see how chapter 62 reaches Alcaz.
45. At Bodley `[QT8970]` `[QA8986 More Components of Importance]` (the shaman version, class mask 1090).
46. GROUP 3+, Silithus, Hive'Regal: Druidical Remains 22226 from the elite silithid (Hive'Regal Spitfire 11732 13%, the others 8-9%; counted over all kills). `[CI22226,1]`
47. At Bodley `[QT8986]` `[QA8989 The Right Piece of Lord Valthalak's Amulet]`.
48. GROUP, lower spire: use the Brazier of Beckoning 22049 to summon Mor Grayhoof 16080 and kill him. The quest text says War Master Voone held him; that the brazier is used in Voone's room is Classic knowledge (unverified). `[QC8989]`
49. At Bodley `[QT8989]` `[QA8994 Final Preparations]`.
50. GROUP farm step: 40 Blackrock Bracers 22138 from the orcs of Blackrock Spire. Rates over all kills: Blackhand Veteran 5.3%, Blackhand Summoner 4.4%, Blackhand Dreadweaver 4.2%, Blackhand Dragon Handler 4.2% (upper spire); the lower spire's orcs under 1%. With the quest held they should come much faster (Classic, unverified). `[CI22138,40]`
51. `Have:` 1 Flask of Supreme Power.
52. At Bodley `[QT8994]` `[QA8995 Mea Culpa, Lord Valthalak]`.
53. GROUP, upper spire, The Beast's room after The Beast is dead: use the Brazier of Beckoning 22056 to summon Lord Valthalak 16042, kill him, use Lord Valthalak's Amulet 22048 on the corpse, and hand the amulet to the Spirit of Lord Valthalak 16073: `[QC8995]` `[QT8995]` `[QA8996 Return to Bodley]`. Classic: a fight for ten (unverified; the 10 Dec 2026 hotfix ranks him Elite).
54. Farm step, same run: Vest of Elements 16666 from General Drakkisath 10363, 9.5%, about 10 runs, binds on pickup. `[CI16666,1]`
55. At Bodley `[QT8996]` `[QA8997 Back to the Beginning]`.
56. At Deliana `[QT8997]` `[QA97450 Saving the Best for Last]`.
57. At Deliana `[QT97450]`: choose the pack named Impact's. The chapter ends here.

Travel: add travel steps between regions in the style of chapters 72-82 (flight master with `[TAR]`, `Fly to [F ...]`, boats), reusing lines from those chapters where the leg is the same. His hearth is Ironforge (chapter 79 binds it). Where the game routes a flight and the data does not say how, write `|cffffcc00unverified|r` as the other chapters do. Keep travel to one or two lines per leg.

Order inside a stage may be changed only to save a trip, and never so that a quest is handed in before it is picked up or picked up before its prerequisite is handed in (quest rows index 11 and 12).

Farm steps for the eight Elements pieces may be done in any order and long before their hand-in: say so once, in the stage 1 header.

## Checks to run (read-only for everything but your new file)

- `python tooling/check_guide.py`: before your file exists it prints "27 problems", all in `tooling/check_guide_baseline.txt`. After: list every line that is not in the baseline.
- `python tooling/verify.py`: before, it prints 2 known new findings (08:53 Lady Dena Kennedy, 31:27 Archmage Ansirem). After: list every other finding.
- `python tooling/tarcheck.py`: list every finding for file 83.
- Byte checks on your file: no CR bytes, no byte above 127 (count with Python on the bytes, not with grep).
- A PostToolUse hook runs the first two checks after each edit of a `.lua` under `guide/` and returns findings to you; treat them as real.

Fix findings that are your mistakes. A finding you cannot fix without breaking this brief is reported, not worked around.

## Report back (as text, no report file)

1. The file's line count and step count.
2. The output lines of the three checks that concern file 83, verbatim.
3. Every place where you departed from this brief and why.
4. Every id or coordinate in this brief that the data contradicts (quote the qdb row).
5. Every `unverified` you added, one line each.
6. Anything you were unsure about.
