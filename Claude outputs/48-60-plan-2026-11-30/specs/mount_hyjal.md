# Zone spec: Mount Hyjal (Wowhead zone 616, Guidelime map "Mount Hyjal", levels 54-60)

Research subagent, 30 Nov 2026. Read-only on the repo. This is a spec for three chapter writers (hyjal_1, hyjal_2, hyjal_3), not a chapter. Machine-readable lists: `lists.json` beside this file.

## 0. Data used (all read 30 Nov 2026)

- tooling/qdb/{quest,npc,object,item}.json - QuestieDB Forever 1.1.7 (zone keys 616 Hyjal, 618 Winterspring, 493 Moonglade).
- data/zone_616.json - 170 Wowhead quest rows, `_browser` 2026-11-30 (xp, money, side, type, reqlevel, itemchoices). XP and money below are from these rows (Moonglade quests from data/zone_493.json).
- data/drop_rates.json, weights/tooltips/2026-11-30.json (rates, reward tooltips), data/wowhead_quest_links.json and data/browser/r3_pages_2026-11-30.tsv (quest pages 92094, 93825, 93827, 93831, 93833, 93834, 96561, 96666; NPC pages with full spawn lists for 16 Hyjal mobs - used where qdb holds one point only).
- tooling/client/1.60.1.71139/TaxiNodes.csv + TaxiPath.csv (flight nodes and costs).
- weights/score_items.py with PROFILES['enh'].weights(40)[0] (Str 2.0, Agi 1.13, Int 1.19, Spi 2.5, AP 1.0, SP 2.0, Sta 0, weapon dps 14). **There is no level-50 weight band**; scores are the 40 band, and there is no worn-item baseline, so no "upgrade by 10" call is made here.
- guide/Guidelime_ForeverShaman/65_FelwoodWinterspring.lua (the chapter before: ends at Maethrya, Everlook flight master, hearth bound at Everlook, lines 78-79).
- Scratch scripts: dump.py, npcs.py, pages.py, score.py, build.py; outputs dump_all.txt (every Hyjal quest row), npcs.txt (172 NPCs with a Hyjal spawn), objs.txt (66 objects), scores.txt, route_hyjal.txt / route_xp check.

Map scale (calibrated today, approximate): the two Hyjal flight masters against their TaxiNodes world positions (Bluebell 55.0,82.8 = Tainted Foothills node 3242 at world 4393,-2836; Fayran Elthas 68.7,46.8 = Summit of Eternity node 559 at 5283,-3307) give **1 Hyjal x-unit ~ 34 yd, 1 y-unit ~ 25 yd** (map ~3,430 x 2,470 yd; the flight masters stand a few yards off the nodes, so +-10%).

## 1. How he gets in

### Where Hyjal joins the open world: Winterspring only (data)
- **Morqhan Arkanev 249518** (60, friendly AH, no quests) is the one NPC with a spawn in both maps: `616: 86.1,73.9` and `618: 50.65,83.29`. Hyjal Bear 244525, Skunk 249476, Rustleaf Fox 249474 and Hyjal Owl 249053 each also carry one Winterspring spawn at 50.3-50.5,83.1-83.3 (the "point on both maps" pattern).
- Cross-check by world coordinates: Hyjal 86.1,73.9 converts (scale above) to world about 4614,-3904; Winterspring 50.65,83.29 converts, from Maethrya 62.3,36.6 = Everlook node 52 (6799,-4742) and the Classic Winterspring map size 7,100 x 4,733 yd (Classic constant, **unverified** on Forever), to about 4589,-3915 - 27 yd apart. The join is real: **Winterspring 50.6,83.3 = Mount Hyjal 86.1,73.9** (the east edge of the Tainted Foothills). That it is a walkable pass is inferred, **unverified**.
- No NPC or object has spawns in both Hyjal and Felwood (361) or Moonglade (493). No other way in is in the data.
- Ride: Maethrya (Everlook) -> join about 2,360 yd straight (11.7 Winterspring x-units west, 46.7 y-units south), ~3.6 min at 60%; road **unverified**. Chapter 65 notes Hailspite (60 elite) south-east of Everlook (65:74). From the join to Quintus Wainworth 79.8,70.7 is ~230 yd, on to Ketharas 73.3,81.9 ~360 yd.

### Flight points (TaxiNodes / TaxiPath, build 71139)
- **Tainted Foothills, Mount Hyjal** (node 3242, flags 1027 = both factions): flight master **Bluebell 260626** "Flight Mistress", AH, **55.0,82.8** (beside the lower-slopes outpost of Hyacinth/Fraxinus). Paths: Everlook (52, Alliance) -> Tainted Foothills 330c; Tainted Foothills -> Everlook 1020c; Tainted Foothills <-> Summit 510c.
- **Summit of Eternity, Mount Hyjal** (node 559, flags 1027): flight master **Fayran Elthas 41861** "Flight Master", AH, rank 1 (friendly elite), **68.7,46.8**. Only path: to/from Tainted Foothills.
- No path from either Hyjal node to Moonglade, Felwood or Azshara; Everlook links Moonglade (49, 830c), Talonbranch Glade (65, 730c), Talrendis Point (64, 730c).
- He must discover Tainted Foothills on foot first (chapter A); Summit of Eternity is taken at the end of chapter B.

### Inns
- **Caitir Flinthew 258380**, subName Innkeeper, Alliance (fr A), **Elderwild 15.7,50.5**, npc flags 132.
- **Sebelia 243815**, subName Innkeeper, AH, **Summit of Eternity 70.9,51.5**, npc flags 132 (also gives Mending Communications 93197 and takes Top of the Post).
- (Ortak Lomgok 244512, Elderwild 12.9,52.9, is the Horde innkeeper.)
- Both Alliance-usable innkeepers carry flags 132, not the 135 of Innkeeper Vizzie (Everlook). Whether they bind is **unverified** (same doubt as Adarien in 47b).
- **Recommendation: keep the hearth at Everlook for all three chapters.** Every chapter enters and leaves through the Everlook flight point, chapter A's Moonglade leg starts at Everlook (Nami), and chapter C ends at Innkeeper Vizzie (Mending Communications). Elderwild's inn would only shorten nothing the split needs.

### Lead-ins (breadcrumbs that end in Hyjal; all 560 XP except 92094)
| id | title | starts | needs | ends | worth it? |
|---|---|---|---|---|---|
| 92842 | A Cousin Abroad | Argent Officer Pureheart 10840, Western Plaguelands 43.0,83.5 (Chillwind Camp); side 1; exclusive with Horde 97319 | 55 | Quintus Wainworth 266803, Hyjal 79.8,70.7 - the first NPC on the way in | Yes if chapter 67 is at 55 at Chillwind (the draft route lists it in 67): free hand-in at chapter A's first stop. |
| 91882 | The Grand Alliance | Ambassador Ardalan 7826, Blasted Lands 67.6,19.3 (Nethergarde Keep); side 1 | 55 | Sefira Everbright 244517, Elderwild 15.7,54.7 | Yes if chapter 66 is at 55 at Nethergarde (draft route lists it in 66): carried to chapter B. |
| 91952 | The Source of the Corruption | Greta Mosshoof 10922, Felwood 51.2,82.1 (Emerald Sanctuary) | 55 | Ketharas 256222, Hyjal 73.3,81.9 | No: chapter 65 meets Greta at about 51-54 (65:5), under 55; no later Felwood stop in the draft. Hand-in line in A only "if you hold it". |
| 91877 | Demon Hunter's Hunter | Loramus Thalipedes 7783, Azshara 60.8,66.3 | 55 | Maerion Thaelemaches 267097, Hyjal 63.4,26.1 (Dae'gun) | Only if a later chapter passes Loramus at 55+ (draft 69/70 list Azshara 16): carried to chapter C. |
| 92020 | Hol'anyee's Big Book of Big Lizards | Hol'anyee Marshal 9271, Un'Goro 43.9,7.2 (Marshal's Refuge) | 55 | Tiala Whitemane 40833, Summit 68.8,50.6 | Only if a later chapter passes Marshal's Refuge at 55+ (draft 69 lists Un'Goro 490): carried to chapter C. |
| 92094 | Rocket Gnomes (600 XP) | **no starter in qdb or on the Wowhead page** (series 92094 > 92702 > 92064 > 96559 > 93383); the text names Wennzut Togglespring, NPC 249550 at Winterspring 27.74,44.03 (no quest link) | 52 | Fenwick Togglespring 249549, Hyjal 25.3,75.9 | Out: starter unverified, and Fenwick's own chain opens without it (92702 has no prerequisite). |

- **Beads for Brerufa 93925 is not a Felwood lead-in** (the brief says it is): qdb starts and ends it at Brerufa 256978 (Hyjal 20.6,71.7), preQuestSingle 93952 (Balance Through Strength), objectives empty, reward Barkskin Burrow +150 ([25] = [[2747,150]]). Its Wowhead category is 361 (Felwood) exactly like Beads for Salfa 8469 (the Timbermaw bead turn-in). It is a Barkskin reputation turn-in; out (section 4).
- Wowhead also files Frosty Favors 84138 / Red Bag Blues 84146 / Bookin' it Back 84212 under Nami 228216, who has a qdb spawn in Hyjal - those are Everlook / Tanaris / Burning Steppes quests, not Hyjal.

## 2. The hubs (positions from qdb npc row [6], Hyjal map)

Levels and ranks from qdb rows [3]-[5]; rank 1/2 = elite/rare elite in qdb only, Wowhead NPC pages not read for ranks (**unverified**, rule 13).

1. **Tainted Foothills / Ketharas** (south-east, the way in). Ketharas 256222 (60, Alliance-friendly hermit) 73.3,81.9; Quintus Wainworth 266803 79.8,70.7 (Thark Gorax 266802, Horde, beside him); Loose Cog object 650234 75.3,77.4. Mobs: Tainted Shrubbery 248395 55-56 (Wowhead n65 x57-73 y67-80, centre 63.9,71.4), Tainted Hyjal Owl 261914 55 (x59-85 y67-85), Tainted Hyjal Stag 248042 55-57, Fungal Bloom 278137 55-56 (x58-70 y68-77), Hyjal Bear 244525 55-56 and Hyjal Stag 248041 56-57 (whole east half). **Elites roaming here:** Sunderbark 248709 56 elite "Ancient of Corruption" (41 points x58-66 y68-83), Celastrus the Bitter 249051 57 elite (45 points x61-70 y68-81), Old Rusthowl 263935 57-58 rare elite (x53-55 y67-71), Ghansurok 251488 61 elite (17 points x54-65 y61-80), Bannerwing Survivor 256830 60 rare elite (8 points scattered x34-60 y33-72).
2. **Lower-slopes outpost** (ancients and dryads): Hyacinth 248367 54.0,84.4; Fraxinus 248366 53.3,84.3 (60, rank 1, friendly AH - an ancient, not a target); Thylaen 265586 54.8,84.6; **Bluebell flight mistress 55.0,82.8**; Treants 259358 (55-60, friendly). Untainted Soil objects x52-72 y78-90.
3. **Kaylaena's workshop** (Tainted Foothills, north edge): Kaylaena Springwhisper 249235 (Cenarion Circle) 60.1,61.2; Lift Levers 60.2,61.4. qdb also gives Nami 228216 a spawn here at 60.1,61.2 (her other spawn is Everlook 61.3,36.9; quest text says Everlook - see test list).
4. **The corrupted south-west slope (Ashen Reign)**: Curious Crow 257753 (60, rank 1, friendly AH) 48.3,85.7; Felflick 263757 (56, friendly, the imprisoned demon) 48.6,73.5; Velician 278305 ("Wild God", no level) 36.7,78.2; Bone Pile object 652449 40.8,80.3. Mobs: Ashen Acolyte 260422 56-57 (Wowhead n57 x41-51 y67-80), Subjugated Assistants 260439/276138 56-57 (x41-52 y66-77), Tainted Grovewalker 260822 56-57 (x39-52 y73-88, qdb friendly-flag AH), Tainted Hyjal Bear 244530 56-57 (x40-75 y72-89), named 58s Tyaeha Darkoath 260444 (x44-48 y66-71), Dazka Shadowsleep 260443 (x43-48 y67-72), Frezzlie Popwhiz 260818 (x41-45 y69-76), Brashann Grimdark 260440 (Wowhead n7 x48-50 y69-74), Overseer Myoleth 260823 58 rare (x49-52 y71-74). **Elite:** Awakened Fel Ash Slime 264306 58 elite at the Bone Pile 40.7,80.4.
5. **Barkskin Burrow and Deadwood** (south-west): Brerufa 256978 20.6,71.7; inside the burrow Osi Mistpaw 256646 21.1,80.2, Elder Mistpaw 256627 21.8,79.0, Elder Pinespeaker 256650 21.8,79.4, Suma Mossmane 260661 20.8,79.8, Fennar Mossmane 256626 20.2,78.0, Dala Fairmaw 256629 21.1,78.5, Thobon Sapclaw 256660 18.5,78.6 (all 61, faction blank in qdb). Barkskin Den Watcher/Shaman/Totemic/Warrior 249216-249219 56-57 (~20 each x18-23 y65-80, faction blank - hostile until Barkskin standing? **unverified**). Fenwick Togglespring 249549 25.3,75.9 with the Personal Survival Pack 254644 25.5,74.6. Deadwood camp: Den Guardian 252063, Fel-Tender 252096, Totemic 252116 (56-57, Wowhead n108-134 x21-40 y57-83); Deadwood Den x25-32 y56-62: Death Mystic 259876 58, Warden 259874 58, Chieftain Deeproar 259875 58 (Wowhead 4 points 26.4-26.6,59.2-59.7), Barkskin Matriarch 244425 31.5,58.6 (caged). Hyjal Owl Nests 577746 x22-36 y71-83. **Elites:** Head Scratcher 251199 60 elite (42 points x24-39 y67-78, qdb friendly to Horde only) roaming the Deadwood/Fenwick ground; Murkborn Elemental 265026 59 elite (6 points x30-33 y60-61, inside Deadwood Den). Ta'shkal 268231 57-58 "Escaped Experiment" 26.5,65.2.
6. **Elderwild** (north-west; Alliance outpost beside a Horde camp at x10-15 y48-55): Sefira Everbright 244517 15.7,54.7; Daythor Brellan 264521 15.6,52.1; Hnaz Blunderflame 249968 15.6,50.0; Trigg Ironhand 265866 (Repairs) 15.8,50.7; **Caitir Flinthew innkeeper 15.7,50.5**; Mirt 248419 15.9,52.7; Eluneth 264089 18.8,62.0; Veteran of the Third War 255009 20.4,59.3 (rank 1, friendly), and 255038 at the overlook 8.8,46.5 with the Embroidered Scabbard object 654121. Elderwild Alliance Defenders 274965 (55, A). Escaped Sheep 265962 (5, friendly) x9-16 y46-55. Grimroot 264333 60 elite friendly 17.8,60.5.
7. **Mourning's Rest** (ruined Alliance base, x18-29 y45-63): Fleshflay Ravener 249228 57-58 (Wowhead n52 x19-27 y46-62), Forgotten Soldier 249247 57-58 (n62 x18-28 y46-63), Eternal Sentry 249237 57-58 (n33 x22-28 y46-63), Scourge Reanimator 260148 59-60 (x23-29 y47-59), Sun-Bleached Bonepiles 656518 x23-27 y47-57, Unmarked Grave 22.5,48.6; Marrosis 267113 (Wild God, friendly elite) 27.1,50.0 and the Veteran 265375 27.5,50.9 (broken cannon). **Elites:** Death Wailer 249226 61 rare elite (57 points x15-37 y45-74) and Spectral Frostwyrm 255691 61 elite (27 points x22-32 y45-59) - both over the whole ruin.
8. **Cradle of Tranquility** (north-centre, x27-44 y35-52): Kala'th 255693 28.7,43.0; Shalla'kal 255683 31.3,50.3; Galvinquam Leafsyre 267109 32.9,54.4; Jereman 267158 (Wild God, friendly elite) 41.1,45.2; Lisbael Highfeather 268168 42.1,52.1; Johun "Punchy" Dillas 249234 (60 elite, Alliance) 43.9,37.8; Witherbeard 249052 (Alliance elite) 43.7,31.9; Elaena Moonwhisper 263406 43.8,32.2; Yashiro 267121 (friendly elite) 49.3,32.6. Mobs: Predatory Hyjal Stag 256809 57-58 (Wowhead n30 x27-38 y41-49), Child of Tortolla 249224 57-58 (x29-40 y40-52), Ghostfang Alpha 249225 56-57 (x25-28 y42-45), Skunks 249746 x42-44 y34-39, Rustleaf Fox 249474 56-57 (qdb friendly-flag AH, 186 points x20-86 y29-83). Knight Jaston Valarias 265696 / Sergeant Tobin Wheeldon 265697 (61 elite) are friendly AH. Pile of Nails / Bracket objects x31-36 y41-49.
9. **Shrine of Aviana** (centre, x42-56 y52-64): Phoebe Highfeather 260825 54.5,63.9; Skylord Omnuron 254131 (Druid of the Talon, rank 1, faction blank) 54.3,64.0; Highfeather Maverick 264473. Wormwing Fledgling 249223 55-56, Ambusher 249222 57-58, Windwitch 249221 57-59, Harpy 249220 57-58 (qdb one point 48.5,55.7), Zarrat Wormwing 260826 59 (52 points x46-56 y55-64). Jewel of the Horizon 47.8,59.5, Corrupted Growth 48.5,56.3, Tarnished Highfeather Bangles x45-53 y55-61.
10. **Dae'gun** (north-centre/east demon ruins, x45-66 y24-46): Felguard Sentinel 249229 58-59 (Wowhead n104 x45-66 y24-45, centre 55.3,35.0), Defiling Hound 249230 58-59 (qdb one point 64.4,35.4); Maerion Thaelemaches 267097 (rank 1, faction blank) 63.4,26.1. Objects: Azgalor's Remains 49.4,34.5, Abandoned Supplies x49-59 y31-44, Tangle of Wire x49-64 y29-46, Calcified Excrement x47-64 y26-48, Tarnished Shield Dome x49-61 y28-44, Rusting Metal Chunk x48-58 y30-41. **Elites, dense:** Doomguard 249236 58-59 elite (92 points x49-59 y28-46), Legion Hulk 249238 60 rare elite (93 points x53-68 y26-48), Mazzogore 252457 60 elite (x49-52 y33-40, next to Azgalor's Remains), Bethra'zel 263394 60 elite (x58-59 y32-35), Doomguard Xarkul 267439 61 elite (x57-65 y26-38), Jezerelle the Swaying 255183 61 rare elite (x46-50 y30-34).
11. **Summit of Eternity** (east, x68-72 y45-52): Tiala Whitemane 40833 68.8,50.6; Thisalee Crow 254915 69.0,50.0; Marn Euhorn 264795 68.3,46.7; Toron Rockhoof 243855 68.9,48.4; Rhylin Stonethorn 255151 70.7,51.2; **Fayran Elthas flight master 68.7,46.8**; **Sebelia innkeeper 70.9,51.5**; Lenedil Moonwing (General Goods) 70.9,50.8; Aili Greenwillow (Stable) 70.5,49.9; mailboxes 69.2,47.5 / 70.9,49.8. Renalard 259695 (Wild God) 60.0,49.4, west of camp. Camp guards Hyjal Sentinel 279414 (60 elite, x68-72 y42-51) and Hyjal Protector 274405 (55) - faction blank, presumably friendly (**unverified**). **Blackthorne cult** north-east (x68-85 y22-48): Cultist 249551 60 (Wowhead n142 x69-83 y24-51), Adept 264570 60 (n117 x69-83 y23-50) - both pages also list points inside the camp at x69-71 y47-51; **elites:** Blackthorne Priest 275174 60 elite (107 points x68-82 y22-48), Courier 264508 60 elite (112 points x69-85 y26-48), Outrunner 275173 60 elite, Ve'han Talongrasp 267182 60 elite (x74-78 y31-38), Ghansurok 264867 61 elite (x69-73 y21-29). Thorn Bushes 617435 x72-79 y35-45, Bookshelf 710894 76.9,35.4. Wildbreath Chimaerok 249490 58-59 roam the whole zone (256 points x17-83 y21-78).

## 3. Quests that are in

Format: id title (QL / req) XP + money | giver -> ender | prerequisites | objective | rewards (score at weights(40)[0]). Coordinates are Hyjal unless named. Side: 3 (both) unless said.

### Chapter hyjal_1 (A) - 28 required, 74,450 XP, 12g 25s 60c
- 96833 Venom Maws (56/54) 580 | Quintus Wainworth 79.8,70.7 -> Ketharas 73.3,81.9 | side 1, exclusive with Horde 96830 | warning breadcrumb.
- 94479 One Person's Trash (56/54) 580 | object Loose Cog 75.3,77.4 -> Ketharas | none | delivery.
- 95568 Seeds for a New Season (56/54) 4,350 + 1g 8s 75c | Ketharas -> Ketharas | none | 10 Untainted Seed 260176 from Untainted Flower objects 642129 (x66-80 y70-80), 642130 (x80-86 y68-74), 642131 (x72-79 y69-81); also "Collector of Suffering" 255523 (no spawn, no level in qdb).
- 95569 Hope for Hatchlings (56/54) 5,800 + 1g 45s | Ketharas | none | 12 Hyjal Owl Egg 269920 from objects 644820 (43, x59-85 y67-85); Tainted Hyjal Owls 55 around them.
- 93747 Violence Into Verdure (56/54) 1,450 | Ketharas | 95568 | plant Enchanted Seeds at the Ruined Ballista, Ruined Catapult and Ruined Flying Machine - **positions not in the data**.
- 93759 The Bounty of Nature (56/54) 4,350 | Ketharas | 94479 + 95568 + 95569 (all) | 2 Hyjal Venison Cut 251641 "from untainted Hyjal Stags": per-mob Hyjal Stag 248041 1430/3268 = **44%** (Predatory Hyjal Stag ~0%), so "~44% - budget ~5 kills" (Hyjal Stag 56-57, 202 points x33-86 y29-89); 6 Scarlet Dart Tuber 267289 from objects 626685 (x57-75 y68-83). Reward Ketharas' Hyjal Stew (food, restores health and mana).
- 95611 Rites of Respect (56/54) 1,450 | Ketharas | 93759 | bury the remains at Ketharas' shrine (position not in data; near him). Reward Staghide Drape (back +7 Agi +7 Sta +8 Spi) **27.9**.
- 90487 Ancient Allies (56/54) 580 | Ketharas -> Fraxinus 53.3,84.3 | 93747 + 95611 (all) | breadcrumb west to the outpost.
- 96796 Woods Workshop (56/54) 580 | Ketharas -> Kaylaena 60.1,61.2 | 94479 | deliver the Spare Part.
- 92594 Kindling, Kinda (56/54) 4,350 + 1g 25s 42c | Kaylaena -> Kaylaena | none | kill 15 Tainted Shrubbery 55-56.
- 91754 Rub Some Dirt In It (56/54) 2,900 | Hyacinth 54.0,84.4 | none | 6 Untainted Soil 247889 from objects 562377 (42, x52-72 y78-90).
- 91755 Leaves to Ligatures (56/54) 5,800 + 1g 61s 67c | Hyacinth | none | 12 Verdant Leaves 247892 from Tainted Shrubbery, **57.61%** (QL 56: plain with budget) - "~58% - budget ~21 kills"; Kindling's 15 kills count toward it.
- 91770 Bark Bite (56/54) 580 | Hyacinth -> Fraxinus | 91754 + 91755 | "Apply the poultice to Fraxinus" - the creature objective is the friendly ancient himself, **not an elite target**. Reward Heavy Runecloth Bandage.
- 95766 Fine Feathered Friend (56/54) 580 | Fraxinus -> Curious Crow 48.3,85.7 | 91770 | breadcrumb.
- 95320 A Curious Question (57/54) 600 | Curious Crow -> Felflick 48.6,73.5 | none | breadcrumb.
- 95318 Taste of Ash (57/54) 6,000 | Felflick | 95320 | kill 12 Ashen Acolyte 56-57. Reward Acolyte Blade (MH dagger 22.5 dps, +50 SP) 435.0 - 1H, shield set only; vendor.
- 95319 Crystalline Collection (57/54) 6,000 + 1g 57s 50c | Felflick | 95318 | 8 Fel-Slime Crystal 274412 (objects 637622, 21 points x41-48 y73-86) + 1 Pristine Fel-Slime Crystal 268990 (object 652442 at 48.1,82.6).
- 95378 The Hydra's Head (58/54) 6,200 + 1g 91s 13c | Felflick | 95319 | Bones of Tyaeha Darkoath (70.08%), Dazka Shadowsleep (67.24%), Frezzlie Popwhiz (76.38%) - each a single named 58 (17/21/14 spawn points = rotating spawn); 60%+ on a named mob = plain (rule 12).
- 95379 A Revenge So Sweet (58/54) 6,200 + 1g 91s 13c | Felflick | 95319 | kill Brashann Grimdark 58 (Wowhead 7 points x48-50 y69-74) and loot his soulstone.
- 96435 A Fitting End (58/54) 620 | Felflick -> object Bone Pile 40.8,80.3 | 95378 | throw the bones on the pile. **The Awakened Fel Ash Slime (58 elite) stands at 40.7,80.4** - it is the target of the group quest 96255 that the pile then offers (out); whether it is up/hostile before that is **unverified**.
- 96321 The Dying God (58/54) 620 | Velician 36.7,78.2 -> Curious Crow | none | breadcrumb ("the Faintly Glowing Staff").
- 96131 An Oldstone But An Old Friend (58/54) 620 | Curious Crow -> Ketharas | 96321 | breadcrumb.
- 92008 Premiere Parts (56/54) 2,900 | Kaylaena -> **Nami 228216, Everlook 61.3,36.9 Winterspring** | none | delivery (see test list: qdb also puts Nami at 60.1,61.2 in Hyjal).
- 92612 Aid from Moonglade (58/54) 620 | Ketharas -> Dendrite Starblaze 11802, **Moonglade 56.2,30.6** | 96131 | breadcrumb.
- 96209 The Ancient, Orokai (58/54) 620 | Dendrite -> Orokai 216289, Moonglade 41.5,43.6 | 92612 | breadcrumb.
- 95006 Stolen Power (58/54) 620 | Orokai -> Dendrite | 96209 | speak with Orokai.
- 92009 Crate Expectations (56/54) 5,800 + 1g 45s | Nami (Everlook) -> Kaylaena | 92008 | carry the crate ("gently").
- 93773 The Pact (58/54) 3,100 | Dendrite (Moonglade) -> Ketharas | 95006 | breadcrumb.
- Optional (rule: collection 30-60% above quest level 56): 95317 Notation, Notation, Notation (57/54) 6,000 + 1g 57s 50c | Curious Crow | 12 Fel Ash Experimentation Notes, Ashen Acolyte **39.19%** - "~39% - budget ~31 kills" (Taste of Ash's 12 count) ; 95380 A Prolific Source (57/54) 6,000 + 1g 57s 50c | Crow | 95317 | 8 Fel-Slime Ooze 273008, Noxious Slime 243509 4636/12989 = **36%** - budget ~22 kills (Noxious Slime 56-57: qdb has one point, 71.0,77.5 in the foothills; spread **not in data**); 96262 Prickly Pinecones (57/54) 4,500 + 1g 18s 13c | Crow | 95317 | 10 Prickly Pinecone objects 651048 (x40-52 y82-90); 95316 The Experimental Method (57/54) 6,000 | Crow | 95380 + 96262 | destroy the Ashen Reign workstations with the pinecones (workstations not in data). Rewards **Crowfeather Tunic** (leather chest +11 Agi +10 Int +20 SP) **64.3** or Bristlecone Cloak 0.0. The chain is 22,500 XP; its only gear is the tunic (the writer cannot compare with a worn chest - no 50 band).
- Carried out of A: **96930** (to B, Curious Crow), **92171** (to B, Skylord Omnuron), **92011 Rubble Rummage** (accepted at Kaylaena on 92009's hand-in; done and handed in in C), **91881** (only if the optional chain was done: The Western Post, Crow -> Sefira, side 1, 600 XP, handed in in B).
- Conditional hand-ins in A: 92842 at Quintus, 91952 at Ketharas ("if you hold it"). Also Seed of Life 7066 (carried since 54:68) to Keeper Remulos 11832, Moonglade 36.2,41.8, if held - the Moonglade leg passes him.

### Chapter hyjal_2 (B) - 41 required, 113,950 XP, 12g 62s 72c
Curious Crow / Shrine / Cradle threads:
- 96930 The Capricious Corvid (58/54) 620 | Ketharas (accepted in A) -> Curious Crow | 93773.
- 96931 Heading Up the Mountain (58/54) 620 | Crow -> Jereman 267158 41.1,45.2 | 96930 | touch the Crow Effigy on the bridge overlooking the Cradle (effigy not in data).
- 96939 The Balance of Life and Death (58/54) 620 | Jereman -> Marrosis 27.1,50.0 | 96931.
- 96957 Bone Sweet Bone (58/54) 4,650 + 1g 27s 88c | Marrosis | 96939 | 20 Sun-Bleached Bone 275927 from objects 656518 (26, x23-27 y47-57, Mourning's Rest).
- 96978 Violent Venison (57/54) 600 | Jereman -> Kala'th 28.7,43.0 | 96931 (qdb required level blank; Wowhead 54).
- 93617 Prey and Predator (57/54) 3,000 | Kala'th | 96978 | kill Predatory Hyjal Stags 57-58 (count not in qdb). Reward Cured Staghide Leggings (leather legs +14 Agi +13 Sta, Defense) 15.8.
- 96964 A Clever Creature (59/54) 640 | Jereman -> Renalard 60.0,49.4 | 96931 | breadcrumb; handed in at the end of B on the way to the Summit flight point.
- 93615 Kits and Cats (57/54) 4,500 | Shalla'kal 31.3,50.3 | none | find the kittens (no objectives in qdb): Brie 255773 (9 points x39-43 y34-38), Solstice 255685 (38-39,47-48), Whisperfur 255771 (26.5,61.9). Reward Claw of Shalla'kal (1H fist 34.0 dps +34 AP) 510.0 - shield set only.
- 92015 Area Denial Skunks (56/54) 1,450 | Johun "Punchy" Dillas 43.9,37.8 | side 1 | move the skunks 249746 (x42-44 y34-39) away **without killing them** (mechanic not in data).
- 92014 Fox Hole (57/54) 6,000 | Johun | 92015 | 9 Rustleaf Fox Tail 274586 from Rustleaf Fox 249474 56-57. **Rate not in the data** (no drop_rates row, tooltip has no "Drop Chance"); Rustleaf Fox carries qdb friendly-flag AH. **Provisional plain** (it gates 96992 > 92593 > 96494 > 96529 > 96676, 27,290 XP with the Stormwind leg): main session to confirm; writer writes "rate unknown - budget ~N" per rule 3. Reward Foxtail Ward (use item).
- 96992 Resupply (57/54) 3,000 | Johun | 92014 | 6 Metal Bracket (Bracket objects 656812, 8 points x31-36 y41-49) + 30 Nail (Pile of Nails 656809, 5 points x31-34 y44-49) in the burned buildings of the Cradle.
- 92593 Avalanche of Corruption (59/54) 3,200 | Johun | 96992 | enter Dae'gun and find a high vantage point (point not in data; Dae'gun has elite Doomguards).
- 96494 Gathering Storm (59/54) 640 | Johun | 92593 | find the Blackthorne reinforcement point at the entrance to Hyjal Summit (point not in data).
- 96145 Past Wing and Claw (58/55) 620 | Lisbael Highfeather 42.1,52.1 -> Phoebe Highfeather 54.5,63.9.
- 96252 Tarnished Treasures (58/55) 3,100 | Phoebe | none | 8 Tarnished Highfeather Bangle (objects 650902, 7 points x45-53 y55-61, the harpy nests). Reward Highfeather Bangle (ring +12 Agi +5 Int) 19.5.
- 96296 Fetid Corruption (58/55) 4,650 + 1g 27s 88c | object Corrupted Growth 48.5,56.3 -> Phoebe | none | remove 6 Corrupted Knots from the trees nearby (knots not in data).
- 92171 Taking to New Heights (58/54) 620 | Ketharas (accepted in A) -> Skylord Omnuron 54.3,64.0 | 93773.
Barkskin / Fenwick:
- 93952 Balance Through Strength (57/54) 4,500 + 1g 18s 13c | Brerufa 20.6,71.7 | none | kill 9 Deadwood Den Guardian 56-57.
- 92111 Of Friend and Fur (57/54) 600 | Brerufa -> Osi Mistpaw 21.1,80.2 | 93952.
- 93831 Sweetpaw Jam (57/54) 4,500 | Osi | 92111 | 30 Bear Berries 262818 (objects 617265, 83 points x11-40 y44-83). Wowhead side "None" (see 3d). Reward Sweetpaw Jam food: well fed, **+15% movement speed in Hyjal and +5% kill XP for 15 min** - worth eating for the rest of B.
- 91697 Meet the Elders (57/54) 600 | Osi -> Elder Mistpaw 21.8,79.0 | 93831.
- 93826 Deal Dread to Deadwood (57/54) 6,000 + 1g 77s 19c | Elder Mistpaw -> Elder Pinespeaker 21.8,79.4 | 91697 | kill 8 Deadwood Totemic + 8 Deadwood Fel-Tender 56-57.
- 93825 Barkbound Blessings (57/54) 6,000 + 1g 57s 50c | Suma Mossmane 20.8,79.8 | 91697 | 12 Moonveil Moss (objects 617262, 43 points x13-38 y46-83). Side "None".
- 93828 Herbs of the Hollow (57/54) 3,000 | Fennar Mossmane 20.2,78.0 | none | 10 Dried Hanging Herbs around the burrow (no item or object in qdb).
- 93830 Water of Hyjal (57/54) 3,000 | Fennar | none | fill his waterskin at the pond outside the Deadwood den (Filled Hyjal Waterskin 263030, no source in qdb; pond position not in data). Not the group quest 95273 of the same name.
- 93834 Burrow Beetles (57/54) 3,000 | Dala Fairmaw 21.1,78.5 | none | 10 Burrow Beetle Bits, Burrow Beetle 256714 (56-57, 11 points x20-23 y77-80, inside the burrow) **100%**. Side "None". Reward Major Rejuvenation Potion.
- 95108 Mystic Mix (58/54) 4,650 + 1g 27s 88c | Elder Pinespeaker -> Elder Mistpaw | none | kill 2 Deadwood Death Mystic 58 and destroy 2 Deadwood Cauldrons in Deadwood Den (x25-32 y56-62; cauldrons not in data). The Murkborn Elementals (59 elite) stand in the den at x30-33 y60-61.
- 93832 Shatter the Stonewatchers (58/54) 4,650 + 1g 27s 88c | Elder Mistpaw -> Elder Mistpaw | none | kill 6 Eternal Sentry 57-58 at **Mourning's Rest** (x22-28 y46-63): giver and ender are in the burrow, the kills 20-25 y-units north (see order note in section 5).
- 92702 Branch Out (56/54) 580 | Fenwick Togglespring 25.3,75.9 | side 1 | Sturdy Tree Branch object 653120 at 24.8,77.7.
- 92064 Tree Free (56/54) 580 | Fenwick | 92702 | break the Tree Branch (NPC 254501, 25.2,75.8).
- 96559 Supply Drop (57/54) 3,000 | Fenwick -> Personal Survival Pack 254644 25.5,74.6 | 92064.
- 93383 Contents Under Pressure (57/54) 1,500 | Personal Survival Pack | 96559 | wait, then open it. Rewards Rocketeer Leggings (leather legs +23 SP) **46.0**, Rocket Pilot Gloves (cloth hands +11 Spi, fire SP) 27.5, Rusty Propeller Blade (2H **sword** - not usable).
Elderwild / Mourning's Rest:
- 92449 Blight No More (58/54) 6,200 | Sefira Everbright 15.7,54.7 | side 1, exclusive with 95026 | kill 3 Forgotten Soldier + 12 Fleshflay Ravener 57-58 (Mourning's Rest). Reward Greaves of Mourning (plate - vendor).
- 90750 More Work? (55/54) 560 | Sefira -> Daythor Brellan 15.6,52.1 | 92449 (any of 92449/95026) | side 1.
- 95218 More of the Same (56/54) 580 | Daythor -> Sefira | 90750 | side 1.
- 94832 Belle's Ring (58/54) 620 | Sefira -> Daythor | 95218 | side 1.
- 90865 Eyes of the Watchers (58/54) 6,200 + 1g 70s 50c | Eluneth 18.8,62.0 | none | 8 Watcher's Eye, Eternal Sentry **70.11%** - budget ~12 kills (Shatter the Stonewatchers' 6 count).
- 95027 Feathers in Flight (57/54) 6,000 | Hnaz Blunderflame 15.6,50.0 | side 1, exclusive with 92609 | Hyjal Owl Feather 253341 from Hyjal Owl Nest objects 577746 (10 points x22-36 y71-83) and from Hyjal Owl / Tainted Hyjal Owl (rates not in data); count not in qdb (the Horde twin's text says 9). Ground-object source = plain (rule 12). Reward Blunderflame Bone Bow (bow - vendor).
- 96674 Ewe Wandered Off (56/54) 2,900 | Mirt 248419 15.9,52.7 | side 1 | capture and return 6 Escaped Sheep (5, friendly; 24 points x9-16 y46-55). Reward Wool-Stitched Waistband (cloth waist +9 Spi +7 SP) 36.5. (Not in the automatic pass: its Wowhead category is 16848.)
- 92100 Anywhere But Here (58/54) 4,650 + 1g 27s 88c | Veteran of the Third War 255009 20.4,59.3 -> object Embroidered Scabbard 8.8,46.5 | none.
- 96550 Battle Recall (58/54) 1,550 | Scabbard -> Veteran 255038 8.8,46.5 | 92100 | use the scabbard, hear his story.
- Optional in B: 91883 Spear of the Skylord (59/55) 4,800 + 1g 38s | Omnuron | 1 Omnuron's Spear, Zarrat Wormwing 59 **55%** - budget ~2 kills (52 points x46-56 y55-64); 92147 Highfeather Helper (58/55) 6,200 + 2g 0s 29c | Phoebe | 18 Wormwing Pinfeather **55.3%** (Fledgling 73%, Windwitch 56%, Harpy 54%, Ambusher 55%, Zarrat 46%) - budget ~33; 93827 Windswept Wards (58/54) 6,200 + 2g 11s 75c | Thobon Sapclaw 18.5,78.6 | 91697 | 16 Enchanted Harpy Amulet **58.6%** (Harpy 62%, Windwitch 59%, Ambusher 58%) - budget ~28, same harpies as 92147; 91698 Barkskin Breakout (58/54) 4,650 + 1g 27s 88c | Barkskin Matriarch 31.5,58.6 | 1 Deadwood Key, Deadwood Warden 58 **34.31%** - budget ~3 (Warden: 14 points x28-32 y56-62, in the den); 91696 Open Season (58/54) 6,200 | Matriarch -> Brerufa | 91698 | escort her out of Deadwood Den (reward Scented Runewood Brooch, trinket vs furbolgs - not scored); 93833 Wicked Wisdom (57/54) 4,500 + 1g 18s 13c | Elder Pinespeaker | 5 Intact Owl Body from Hyjal Owl 249053 56-57 (**rate not in data**, qdb one point 34.5,67.9; side "None") - HOLD as optional until a rate exists. All four harpy/Deadwood optionals are on the path (giver, objective and hand-in within the hubs B visits); they are [O] only because quest level > 56 (brief) / rate unknown.
- Carried out of B (accepted in B, handed in elsewhere):
  - **96077 Belle's Ring** (58/54) 6,200 | Daythor -> **Michelle Belle 2329, Elwynn Forest 43.4,65.5** (Lion's Pride Inn) | 94832 | reward Thomas's Ring (+9 Spi +20 AP) 42.5. Handed in on the next Stormwind visit (draft route: Lower Blackrock Spire chapter, zones include 1519).
  - **96529 A Shaw Deal** (59/54) 6,400 + 1g 84s | Johun -> **Master Mathias Shaw 332, Stormwind 78.3,70.7** | 96494 | same Stormwind visit; Shaw then gives **96676 Unsealing Blackthorne Pact** (59/54) 8,050 back to Johun in Hyjal (chapter C). Rewards of 96676: Punchy's Punchers (leather hands +13 Str) 26.0, Stormwind Intelligence Seal (ring) 27.7, plus Field Agent Beverage (off-hand, not usable).
  - **92101 Lifted by Legacy** (58/54) 6,200 + 1g 70s 50c | Veteran 255038 8.8,46.5 -> object Carving 652438, **Thousand Needles 31.9,24.1 (the Great Lift)** | 96550. There the Veteran 255191 (31.9,24.5) gives **92102 Praise** (58/54) 6,200 -> Veteran 265375, Mourning's Rest 27.5,50.9 (chapter C), which opens 93567 Ends Meet (58/56) 3,100 + 45s (chapter C).
  - **93510 Wake Memories** (58/54) 6,200 | Veteran 255038 -> object Weathered Anchor 654126, **Redridge 30.4,57.0 (Lake Everstill)** | 96550. There the Veteran 255305 (Redridge 30.5,57.0) gives **93551 Praise** (58/54) 6,200 -> Veteran 265375, Mourning's Rest (chapter C). (93551 opens nothing; only 92102 opens Ends Meet.)
  - **92500 A Bit of the Sky** (58/54) 620 | Omnuron -> Ketharas (chapter C) | 92171 | The Jewel of the Horizon object 650219 at 47.8,59.5.
  - **92335 Ashes of the Legion Ascent** (59/54) 1,600 and **96971 To Outfox a Demon** (59/54) 4,800 + 1g 38s, both from Renalard after 96964 - accepted at the end of B, done in C.
  - Whether the route passes the Great Lift and Lake Everstill between B and C is for the main session (the draft has no Redridge stop after chapter 64 and no Thousand Needles stop): if not, 92101/93510 are not picked up and 92102/93551/93567 drop out (27,900 XP in all: 6,200 x 4 + 3,100).
- Conditional hand-ins in B: 91882 The Grand Alliance and (optional chain) 91881 The Western Post, both at Sefira.

### Chapter hyjal_3 (C) - 20 required, 67,770 XP, 10g 12s 56c
- 93407 A Thorn in the Paw (60/**57**) 6,600 + 2g 33s | Tiala Whitemane 68.8,50.6 | none | Thorn Seed 263227 from Thorn Bush objects 617435 (27, x72-79 y35-45) - **inside the Blackthorne cult ground** (Priest/Courier elites).
- 93547 A Thorny Solution (60/57) 1,650 + 23s | Tiala | 93407 | plant thorn seeds near the inn, the storage tower and the tree group at the camp. Reward Bramblebark Barrier (shield - not usable in the 2H build).
- 93127 Summit Sentries (60/54) 4,950 | Tiala | 93407 | reactivate the sentinel stones north, west and south of the cultists (not in data). Rewards **Whitemane's Plateau** (leather shoulder +11 Spi +16 SP) **59.5**, Summit Drape (back +8 Str +10 Int) 27.9.
- 93521 Challenger of the Gods (60/57) 1,650 + 23s | object Bookshelf 76.9,35.4 -> Tiala | none | "Take Ve'han's Research Notes" - the shelf stands in Ve'han Talongrasp's (60 elite) ground x74-78 y31-38.
- 99670 Return to Jereman (60/54) 660 | Tiala -> Jereman 41.1,45.2 (Cradle) | none (qdb) | reward **Jereman's Bauble** (ring +11 Int +7 Spi +15 SP) **60.6**.
- 93584 Cult Closure (60/56) 6,600 + 2g 43s | Thisalee Crow 69.0,50.0 | none | kill 10 Blackthorne Adept + 10 "Wild-branded" Blackthorne Cultist (60, normal) among the elite Priests and Couriers.
- 96303 Memory Mist (60/54) 3,300 | Thisalee | 93584 | release 5 wisps around Nordrassil with the Enchanted Branch (points not in data).
- 96301 Power Wash (60/54) 1,650 | Marn Euhorn 68.3,46.7 | none | enter the Well of Eternity and observe the Venom-dripping Heart (where the Well is - **not in data**).
- 96971 To Outfox a Demon (accepted in B) | 8 Abandoned Supplies (objects 656604, 19 points x49-59 y31-44, Dae'gun; Doomguard elites).
- 92335 Ashes of the Legion Ascent (accepted in B) -> Ketharas | Azgalor's Ashes from Azgalor's Remains 650227 at 49.4,34.5 (Mazzogore 60 elite x49-52 y33-40).
- 95793 Stemming the Demon Tide (59/54) 6,400 + 2g 5s 56c | Witherbeard 43.7,31.9 | none | kill 12 Felguard Sentinel 58-59 (Dae'gun).
- 96959 Blademaster's Bonfires (59/**56**) 3,200 | Yashiro 49.3,32.6 | none | light two bonfires in Dae'gun (not in data). (Its follow-up 96983 is a group quest - out.)
- 92011 Rubble Rummage (58/54) 6,200 (accepted in A) | Kaylaena | 92009 | 5 Frayed Wire (Tangle of Wire 571603, x49-64 y29-46), 5 Calcified Excrement (572028, x47-64 y26-48), 5 Warped Metal Scrap (Tarnished Shield Dome 572022 x49-61 y28-44 and Rusting Metal Chunk 638767 x48-58 y30-41) - "the remains of the Horde base", **Dae'gun**. Reward Power Recycler (use).
- 92328 Siegecraft (56/54) 1,450 | Kaylaena | 92011 | turn two gears and connect two battery terminals on her Glaive Thrower (not in data). (Its follow-up Drum Up Trouble 92329 is group - out.)
- 92591 Final Death (59/**57**) 6,400 | Sefira (Elderwild) | side 1 | use the Survivor's Torch on the Bone Pile (which pile is not in data), loot the Reanimator's Amulet, Scourge Reanimator 260148 59-60 **91.29%** (21 points x23-29 y47-59). Reward Lichbane (trinket, vendor/use).
- 91688 To the Summit of Eternity (59/54) 640 + 9s | Sefira -> Thisalee Crow | **92449 (B) + 92591 (all)** | side 1, exclusive with 95248.
- 96979 Sacred Refreshment (57/**56** Wowhead; qdb says 54) 1,500 | Galvinquam Leafsyre 32.9,54.4 | none | fill his gourd at "the waterfall ahead" (not in data).
- 96991 Trail Assist (59/56) 4,800 + 1g 38s | Galvinquam -> Marn Euhorn (summit) | 96979.
- 92500 A Bit of the Sky (accepted in B) -> Ketharas 73.3,81.9.
- 93197 Mending Communications (58/56) 3,100 | Sebelia 70.9,51.5 -> **Innkeeper Vizzie 11118, Everlook 61.4,38.8** | none | the chapter's last hand-in after the hearth. (Its follow-ups 93406 / 93269 are out: Missing Mail 9.1%.)
- Optional in C: 92017 Cleansing Winds (59/56) 4,800 + 1g 59s 56c | Marn | 5 Grand Hippogryph Feather, Mountain Squallclimber 249491 **43.07%** (budget ~12; qdb one point 36.5,66.8, spread not in data) + 3 Oily Chimaera Hair, Wildbreath Chimaerok 58-59 **46.14%** (budget ~7) - QL 59 so optional; it opens 92016 Rootwork (60/56) 3,300 (Well of Eternity, roots of Nordrassil) and 96302 Arch Absolution (60/56) 3,300 (incense at Archimonde's remains); 97009 Maerion's Misery (59/56) 6,400 + 1g 84s | Maerion 63.4,26.1 | 12 Felhound Spike, Defiling Hound **35.34%** - budget ~34 (qdb one point 64.4,35.4) | opens 97010 Blind Vengeance (59/56) 3,200 (throw a runeshard from the top of the Horde Mage Tower; reward Thaelemaches' Talisman, +18 AP trinket - score_items does not score trinkets).
- Conditional hand-ins in C: 96676 at Johun (if Shaw was reached); 92102 / 93551 at the Veteran 27.5,50.9 and then 93567 Ends Meet (needs 92102 only); 91877 at Maerion and 92020 at Tiala (lead-ins, if held). Together 24,670 XP.

### 3d. Sides settled from the data
- Wowhead side blank/"None" on 93825, 93827, 93831, 93833, 93834, 96666 (quest pages read 30 Nov say "Side: None"); qdb race mask empty (= all races) for all six; givers Suma/Thobon/Osi/Pinespeaker/Dala carry no faction in qdb [12]. The same givers' other quests (91697 Meet the Elders, 93826, 93828, 93830, 95108, 93832) are side 3. **Taken as usable by the Alliance**; formally the side stays unknown (test list).
- 96561 Last Wishes: Wowhead page "Side: Both", but its only start is the Fishing Trip item ("This Item Begins a Quest", req 55), the item reward of the group quest 96558 - out with it.
- 92094 Rocket Gnomes: side 1, starter unknown (section 1).

## 4. Quests that are out (rule and the data value that decides it)

Horde (side 2 / race mask 8589934770 / giver friendly H only) - 20 quests, 76,330 XP: 90854, 91794, 92446, 92592, 92609, 94782, 95026, 95248, 95769, 96616, 96622, 96830, 96998, 96999, 97000, 97001, 97006, 97007, 97119, 97319 (the twins of 92591, 95027, 91881, 92449, 91688, 96833, 92433 and 92842 among them).

No XP row / writ: 92521 The Demon Tower (Wowhead row with xp None, not in qdb); 94339 Craftsman's Writ: Field Repair Bot 74A (writ, no XP, side 2).

Drop under 30% (rule 12, with the chain behind it):
- 90702 Disturbed Grave 6,200: Ring of the Fallen Soldier 2.7% (Fleshflay Ravener 225/8486).
- 91564 Itching for a Fixing 3,000: Mithril Casing 2.2%, plus a Mechanical Repair Kit (Engineering, no source).
- 92317 Stolen Life 4,650: Drop of Stolen Life 3.2% (Forgotten Soldier 149/4195 = 4%, Ravener 258/8486 = 3%) - one item, so ~25-31 Scourge kills; the route kills ~15 there for Blight No More. Behind it: 90647 The Staff of the Mountain 6,000 (needs 92317 + 92335 + 92500), 92169 Paying Back the Pact 8,050 (also group), 92833 Ve'han's Fall 8,300 (group, Ve'han 60 elite), 93848 Work Well Done 6,600 (five choices: Hermit's Pauldron mail shoulder +13 Spi +26 AP +1.3% hit **58.5**, Ketharas' Linked Belt mail 55.5, Ring of Nature's Cycles 49.0, Wild Wristguards 45.5). **Main session may want to look at this one**: rule 12 is clear, but the cost of keeping 92317 as a budgeted step is ~25-31 kills on mobs the route already fights, and only 90647 (6,000) is non-group behind it.
- 92960 Siphoned Ephemeral Essence 6,400: Ephemeral Essence 24.28% (Defiling Hound); behind it 96003 (also elite targets Bethra'zel / Mazzogore 60 elite) and 96025.
- 92533 Twisted Tools 6,600: Wicked Ritualist's Kris 8.7%, Recoiling Gnarlybark Staff 8.3%; behind it 93444 Bait the Beast (also group, Ghansurok 61 elite).
- 93406 Unfrozen Deliveries 4,350: Missing Mail 9.1% (Ice Thistle Yeti, Winterspring); behind it 93269 Top of the Post 620 (rewards Hyjal Postal Satchel - a bag; size not in the tooltip cache).
- 95107 Deeproar Down 4,650: Broken Staff 6.67% on the named Chieftain Deeproar.

Elite / group target outside a dungeon (rule 13 / brief):
- 91923 Celastrus the Bitter 7,550: Celastrus 57 elite (qdb rank 1), Wowhead type 1. Rewards **Weed Whacker, 2H axe 44.2 dps +12 Str, 642.7** (Brush Cutter / Deadhead Blade 1H). Rule 13 keeps an elite quest for a scored upgrade: **main session to decide** whether this 2H axe is one at 55-56 (no worn-weapon baseline here).
- 92959 The Dying Ancients 7,300 (type 1, Sunderbark 56 elite); 96255 Amalgamated Marrow 7,750 (type 1, Awakened Fel Ash Slime 58 elite) and 96322 A Revenge Now Bitter 7,750 behind it (reward Dirtwalker Pendant neck +11 Str +6 Spi 37.0); 92329 Drum Up Trouble 8,300 (type 1, Ghansurok 61 elite; reward **Copper Plated Pipe, 2H staff 45.0 dps +20 Agi +12 Int, 666.9** - same rule-13 question); 93422 Blackthorne Blackout 8,300 (type 1, Courier 60 elite); 95273 Water of Hyjal 6,400 (type 1, bottom of Deadwood Den, Murkborn Elementals 59 elite); 96558 Soldier's Solace 8,300 (type 1; Battle Cache 29.0,52.8 sits in the Spectral Frostwyrm 61-elite ground) and 96561 Last Wishes 3,300 behind it; 96983 Yashiro's Windwalk 8,300 (type 1, Doomguard Xarkul 61 elite; reward a 2H sword); 97490 Halt the Hail 6,600 (type 1, Hailspite 60 elite, Winterspring).

Profession / crafting: 92189 Back to the Grind 4,500 (Dense Sharpening and Grinding Stones - Blacksmithing products, no vendor or drop in qdb); 92433 Now We're Cooking 3,000 (Savory Stag Sliders - cooking).

Reputation objectives / turn-ins: 94504 Barkskin Beginnings 3,000 (reach Neutral with Barkskin Burrow), 96666 Burrow Bonding 3,000 (reach Friendly, objective [2747, 3000]), 93925 Beads for Brerufa 600 (rep turn-in, objectives empty). Note: if the B quests themselves carry him to Neutral/Friendly, 94504/96666 complete on their own for 6,000 XP - **test in game**; the main session may then add them as on-path steps.

No starter: 92094 Rocket Gnomes 600 (section 1).

Totals: 54 quests out (251,840 XP); 34 of them not Horde (175,510 XP).

## 5. The split into three chapters

route_xp.py on a scratch route of only these three chapters (start 55.0, share 0.8, no dungeons between): no prerequisite or hand-in-zone problems; A 55.0 -> 55.5, B 55.5 -> 56.3, C 56.3 -> 56.7; with the dungeon chapters between them (draft 69-71 and 73-77) he enters B and C higher. In C, 93407 / 93547 / 93521 / 92591 need 57 (16,300 XP): if he arrives under 57, they wait.

### hyjal_1 (A) "Mount Hyjal I - the Tainted Foothills" - wants 55, pickups need 54
- **Start**: Maethrya, Everlook flight master 62.3,36.6 Winterspring (end of chapter 65), hearth bound at Everlook. Ride into Hyjal at Winterspring 50.6,83.3 / Hyjal 86.1,73.9.
- **Wants 55**: foothills mobs 55-57; the Felflick block is the hard part (Ashen Acolytes 56-57, four named 58s) - put it last. Keep clear of Sunderbark, Celastrus, Ghansurok and Old Rusthowl (section 2.1).
- **Suggested order**: Quintus (96833; 92842 if held) > Loose Cog (94479) > Ketharas (96833, 94479 in; 95568, 95569, 96796 out) > flowers and eggs east > Ketharas (93747, 93759) > ruined siege engines, stags, tubers > Ketharas (95611 > bury > 90487) > west to the outpost: Bluebell flight point, Fraxinus (90487), Hyacinth (91754, 91755) > north to Kaylaena (96796; take 92594, 92008) > south through the shrubbery (15 kills + 12 leaves) and the soil > Hyacinth (91754, 91755; 91770) > Fraxinus poultice (91770; 95766) > Curious Crow (95766; 95320; [O]95317) > Felflick block (95318 > 95319 > 95378 + 95379 > 96435 at the Bone Pile) > Velician (96321) > Crow (96321; 96131; [O] Crow chain) > Ketharas (96131; 92612) > **hearth to Everlook**: Nami (92008; 92009) > ride to the Timbermaw tunnel (Winterspring 27.7,34.5) and its Moonglade branch (**unverified**, 65:57) > Moonglade: Sindrayl 10897 flight point 48.1,67.3, Dendrite (92612; 96209), Orokai (96209; 95006), Dendrite (95006; 93773), Keeper Remulos for 7066 if held > fly Moonglade - Everlook (1020c) - Tainted Foothills (330c) > Kaylaena (92594, 92009; take 92011) > Ketharas (93773; take 96930, 92171).
- **End**: Ketharas 73.3,81.9; leave by hearth to Everlook (if the hearth is on cooldown: Bluebell, Tainted Foothills -> Everlook 1020c). Hearth = Everlook.
- **Required (play order)**: 96833 94479 95568 95569 93747 93759 95611 90487 96796 92594 91754 91755 91770 95766 95320 95318 95319 95378 95379 96435 96321 96131 92008 92612 96209 95006 92009 93773 - **28 quests, 74,450 XP, 12g 25s 60c**. Optional: 95317 95380 96262 95316 (22,500 XP).
- **Carried out**: 96930 (accepted in A, handed in in B at the Crow), 92171 (A -> B, Omnuron), 92011 (A -> C, Kaylaena), 91881 (optional, A -> B, Sefira). Zones: 618, 616, 493.

### hyjal_2 (B) "Mount Hyjal II - Barkskin Burrow, Elderwild and the Cradle" - wants 57, pickups need 54-55
- **Start**: Maethrya, Everlook 62.3,36.6 Winterspring; fly to Bluebell, Tainted Foothills 55.0,82.8 (A took the flight point). Hearth = Everlook (bound in 65, kept).
- **Wants 57**: Deadwood 56-58, Mourning's Rest 57-60, stags 57-58, harpies 55-59. Elites: Head Scratcher (60, Deadwood/Fenwick ground), Murkborn Elementals (59, Deadwood Den), Death Wailer and Spectral Frostwyrm (61, all over Mourning's Rest).
- **Suggested sweep**: Bluebell > Curious Crow 48.3,85.7 (96930; 96931) > west along the south: Fenwick (92702 > 92064 > 96559 > 93383) > Brerufa (93952 > 92111) > Barkskin Burrow (93831 > 91697 > 93826, 93825, 93828, 93830, 93834, 95108, 93832; [O]93827, 93833) > Deadwood camp and Deadwood Den ([O]91698 > 91696) > north to Eluneth 18.8,62.0 and the Veteran 20.4,59.3 > Mourning's Rest > Elderwild (Sefira: 91882 if held, 92449 > 90750 > 95218 > 94832 > 96077; 91881 if held; Hnaz 95027; Mirt 96674) > scabbard at the overlook 8.8,46.5 (92100 > 96550 > take 92101, 93510) > Cradle: Jereman via the Crow Effigy bridge (96931 > 96939, 96978, 96964), Marrosis (96939 > 96957, bones at Mourning's Rest), Kala'th (96978 > 93617), Shalla'kal (93615), Johun (92015 > 92014 > 96992 > 92593 > 96494 > take 96529) > Lisbael (96145) > Shrine of Aviana: Phoebe (96145, 96252, 96296; [O]92147), Omnuron (92171 > take 92500; [O]91883), the Jewel > Renalard 60.0,49.4 (96964; take 92335, 96971) > **Fayran Elthas, Summit flight point 68.7,46.8** > hearth to Everlook.
- **Order constraint**: 93832 (giver/ender Elder Mistpaw in the burrow, kills at Mourning's Rest) and 95027 (giver/ender Hnaz at Elderwild, nests at x22-36 y71-83 by the burrow) pull opposite ways: one extra Barkskin - Mourning's Rest crossing (~25 y-units, ~620 yd) is unavoidable; the writer picks which.
- **End**: Fayran Elthas, Summit of Eternity flight master 68.7,46.8 (flight point taken); hearth to Everlook.
- **Required (play order)**: 96930 96931 93952 92111 93831 91697 93826 93825 93828 93830 93834 95108 92702 92064 96559 93383 92449 90750 95218 94832 90865 95027 96674 92100 96550 93832 96939 96957 96978 93617 93615 92015 92014 96992 92593 96494 96145 96252 96296 92171 96964 - **41 quests, 113,950 XP, 12g 62s 72c** (92014 provisional: rate unknown). Optional: 91883 92147 93827 91698 91696 93833 (32,550 XP).
- **Carried out**: 96077 (B -> Elwynn, Michelle Belle), 96529 (B -> Stormwind, Mathias Shaw; opens 96676 for C), 92101 (B -> Thousand Needles Great Lift; opens 92102 for C), 93510 (B -> Redridge Lake Everstill; opens 93551 for C), 92500 (B -> C, Ketharas), 92335 and 96971 (B -> C). Zones: 618, 616.

### hyjal_3 (C) "Mount Hyjal III - Dae'gun and the Summit of Eternity" - wants 59, pickups need 56-57
- **Start**: Maethrya, Everlook 62.3,36.6 Winterspring; fly to Fayran Elthas, Summit of Eternity 68.7,46.8 (B took it; the game routes Everlook - Tainted Foothills - Summit, 330c + 510c, routing **unverified**). Hearth = Everlook.
- **Wants 59**: Dae'gun 58-59 among 58-61 elites, the cult 60 among 60 elites, Scourge Reanimators 59-60. Four pickups need 57 (93407, 93547, 93521, 92591).
- **Suggested order**: Summit pickups (Tiala 93407, 99670, 92020 if held; Thisalee 93584; Marn 96301; Sebelia 93197) > the cult ground (thorn bushes, Bookshelf 93521, Adepts and Cultists, sentinel stones after 93407 is handed in; Memory Mist wisps) > Summit hand-ins (93407 > 93547, 93127; 93584 > 96303; 93521) > Renalard / Dae'gun: Azgalor's Remains (92335), Abandoned Supplies (96971), Rubble Rummage objects (92011), Witherbeard (95793), Yashiro bonfires (96959), Maerion (91877 if held; [O]97009 > 97010), Johun (96676 if Shaw was reached) > Cradle: Jereman (99670) > Galvinquam (96979 > take 96991) > Mourning's Rest / Elderwild: Veteran 27.5,50.9 (92102, 93551, 93567 if held), Sefira (92591 > 91688) > back east: Marn (96991; [O]92017 > 92016, 96302), Thisalee (91688), Power Wash in the Well of Eternity > Kaylaena 60.1,61.2 (92011 > 92328) > Ketharas 73.3,81.9 (92500, 92335) > hearth to Everlook: Innkeeper Vizzie (93197).
- **End**: Innkeeper Vizzie 61.4,38.8 Winterspring (Mending Communications), next to Maethrya. Hearth = Everlook.
- **Required (play order)**: 93407 93547 93127 93521 96301 96971 95793 96959 92011 92328 99670 92591 96979 91688 96991 93584 96303 92500 92335 93197 - **20 quests, 67,770 XP, 10g 12s 56c**. Optional: 92017 92016 96302 97009 97010 (21,000 XP). Conditional: 96676, 92102, 93551, 93567, 91877, 92020 (24,670 XP).
- Carried out: none. Zones: 616, 618.

### Chain check (build.py)
No required quest has a prerequisite in a later chapter or only behind an optional one. The only cross-chapter prerequisites are forward: 93773 (A) -> 96930/92171 (B); 92009 (A) -> 92011 (C); 92449 (B) + 92591 (C) -> 91688 (C); 92171 (B) -> 92500 (C); 96964 (B) -> 92335/96971 (C); 96494 (B) -> 96529 (outside) -> 96676 (C); 96550 (B) -> 92101/93510 (outside) -> 92102/93551 (C) -> 93567 (C).

## 6. Disagreements with the brief, the automatic pass and the draft route

1. Beads for Brerufa 93925 is a Hyjal (Brerufa) reputation turn-in, not a Felwood lead-in (section 1).
2. Auto pass: Bark Bite 91770 "GROUP? elite target" - the target is the friendly ancient Fraxinus (apply a poultice); in. The draft route already listed 95766, which needs 91770.
3. Auto pass: The Bounty of Nature 93759 "OUT 24.7%" - the quest asks for cuts from untainted Hyjal Stags, whose per-mob row is 1430/3268 = 44%; QL 56, so plain with a budget (lessons 11 Nov: per-mob rows). Rites of Respect 95611 and Ancient Allies 90487 come back in with it.
4. Auto pass HOLD (side) on 93825, 93827, 93831, 93833, 93834, 96666 - settled as usable (section 3d); 96666 is out as a reputation objective anyway.
5. Auto pass PLAIN but out here: 92189 and 92433 (profession items), 94504 (reputation objective), 92959, 95273, 96558, 92329 (Wowhead type 1 group; the auto pass only flagged elite rank), 91881 and 95316/96262 (behind the optional 39% Notation, quest level 57). The draft route_r3 lists 92189, 92433, 94504, 91881, 92959, 95273, 92329, 96558 as required and 92014 as optional while its followers 96992/92593/96494/96529/96676 are required.
6. Auto pass missed Ewe Wandered Off 96674 (category 16848) - in.
7. Fox Hole 92014: rate unknown in every source; auto pass "RATE?"; here provisional plain because it gates 27,290 XP.
8. Premiere Parts / Crate Expectations: Nami's qdb row holds a Hyjal spawn at Kaylaena's exact coordinates (60.1,61.2) as well as Everlook; the quest text says Everlook.
9. Required level: Sacred Refreshment 96979 Wowhead 56, qdb 54 (spec uses 56); Violent Venison 96978 qdb blank, Wowhead 54.
10. Mount Hyjal zone_616.json also holds lead-ins from other categories (91877, 91882, 91952, 92020, 92842, 93925, 96674, 97319, 94832) - all classified above.

## 7. In-game test list

1. The Winterspring - Hyjal join at Winterspring 50.6,83.3 / Hyjal 86.1,73.9 is walkable; the road from Everlook (and the Classic Winterspring map size used for the ~2,360 yd).
2. Flight paths: Tainted Foothills at Bluebell, Summit at Fayran Elthas; that Everlook -> Summit routes via Tainted Foothills; costs.
3. Caitir Flinthew and Sebelia bind (flags 132).
4. Nami: Everlook only, or also at Kaylaena's workshop.
5. The Moonglade branch of the Timbermaw tunnel and Timbermaw standing; Sindrayl's flight point; Moonglade -> Everlook flight.
6. Positions not in the data: the Ruined Ballista/Catapult/Flying Machine (93747), Ketharas' shrine (95611), the Crow Effigy bridge (96931), Dried Hanging Herbs (93828), the pond (93830), the Deadwood Cauldrons (95108), the Ashen Reign workstations (95316), the Dae'gun vantage point (92593), the reinforcement point (96494), the bonfires (96959), the sentinel stones (93127), the wisps (96303), the Well of Eternity (96301, 92016), the Bone Pile for the Survivor's Torch (92591), the waterfall (96979), the Glaive Thrower gears (92328), the Horde Mage Tower (97010).
7. Counts not in qdb: Prey and Predator stags, Feathers in Flight feathers (Horde twin: 9), Kits and Cats kittens.
8. Drop rates not in data: Rustleaf Fox Tail (92014), Intact Owl Body (93833), Hyjal Owl Feather from owls (95027), Untainted Seed from the Collector of Suffering (95568).
9. Spawn spread not in data (qdb one point): Hyjal Owl, Noxious Slime, Mountain Squallclimber, Defiling Hound, Wormwing Harpy.
10. Elite ranks are qdb row [5] only (Sunderbark, Celastrus, Ghansurok, Head Scratcher, Murkborn Elemental, Spectral Frostwyrm, Doomguard, Mazzogore, Blackthorne Priest/Courier/Outrunner, Ve'han, Awakened Fel Ash Slime; rare elites Old Rusthowl, Bannerwing Survivor, Death Wailer, Legion Hulk, Jezerelle).
11. Reactions: Barkskin furbolgs round the burrow (hostile before Neutral?), Rustleaf Foxes and Tainted Grovewalkers (qdb friendly-flag AH), Head Scratcher (qdb friendly to Horde), Burrow Beetles (AH), the summit guards (Hyjal Sentinel/Protector, faction blank), Blackthorne Cultists/Adepts listed inside the summit camp on Wowhead.
12. Whether doing the Barkskin quests completes Barkskin Beginnings 94504 / Burrow Bonding 96666 on its own.
13. Area Denial Skunks: how to move skunks without killing them.
14. Escaped Sheep: how they are "captured".
15. Side of the Barkskin quests 93825, 93827, 93831, 93833, 93834 (Wowhead "None").
16. Rocket Gnomes 92094: whether Wennzut Togglespring (Winterspring 27.7,44.0) offers it.
17. The Hyjal Postal Satchel (93269, out) - bag size, in case the main session reconsiders the Missing Mail chain.
