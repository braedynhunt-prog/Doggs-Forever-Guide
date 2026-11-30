# Blackrock Spire (lower and upper) - quest spec for round 3 (48-60), 30 Nov 2026

Research only; nothing in the repo was changed. Companion to `blackrock_depths.md` in the same folder (same data and scoring notes).

## Data used (all read 30 Nov 2026)
- Wowhead Forever zone file `data/zone_1583.json`, `_browser_refresh` 2026-11-30, 75 rows, all current (42 Blackrock Spire rows plus 33 "Anthion's Parting Words" rows). Other zone files searched by id.
- QuestieDB Forever 1.1.7: every Spire NPC is in zone **1583** at -1,-1 (no coordinates; nothing in the DB says lower or upper). Blackrock Mountain outside the doors (Scarshield Quartermaster, Bodley, Overmaster Pyron) is zone **10074**.
- `data/drop_rates.json`, `weights/tooltips/2026-11-30.json`, `data/wowhead_quest_links.json`.
- Scores: `weights/score_items.py` with `PROFILES['enh'].weights(40)[0]` (wdps 14, Str 2, AP 1, Int 1.19, Agi 1.13, Spi 2.5, Sta 0, SP 2.0, Exp 3; hit/crit not in the score; trinkets not scored). **No level-50 band exists yet**; these are level-40 scores. Comparison base = what the guide hands out by chapter 54 (Surveyor's Tunic 59.5, Rotgrip Mantle 47.4, Bracers of the Stone Princess 34.0, Vinerot Sandals 47.7) plus the BRD rewards if BRD comes first (Boots of Requite 57.6).
- Wowhead zone 17804 ("Blackrock Spire", new): 0 rows; nothing in the data refers to it.

## The 18 new rows
The same 18 "Anthion's Parting Words" rows as in the BRD file (9030, 84179-84188, 84190-84194, 97413, 97449): the last step of the Dungeon Set 2 (tier 0.5) chain, categories Ironforge / Orgrimmar / Dire Maul, not Blackrock Spire quests. 97449 is the Alliance shaman's (9,950 XP, required level 58, rewards Relief's / Eruption's / Impact's set boxes; not in QuestieDB). Details in `blackrock_depths.md`. The tier-0.5 steps that are done in the Spire (8966 / 8989 / 8995 / 8996, Lord Valthalak) are listed apart below.

## a. Quests in (Alliance Dwarf Shaman)
Labels as in the BRD spec. Lower / upper placement of NPCs and objects is Classic knowledge unless the data shows it (unverified).

### Lower Spire, visit 1 (about 57-58)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 4701 | Put Her Down | 59 | 55 | 6,400 | 1g 80s | 9562 Helendis Riverhorn (Burning Steppes 85.8,69.0, Morgan's Vigil) | same | - | normal (kill **Halycon** 10220, 59 elite) |
| 4729 | Kibler's Exotic Pets | 59 | 55 | 6,400 | 90s | 10260 Kibler (Burning Steppes 65.9,21.9, Flame Crest) | same | - | normal: use the Empty Worg Pup Cage (12262, given) on a Bloodaxe Worg Pup (10221, 52-53) |
| 4862 | En-Ay-Es-Tee-Why | 59 | 55 | 6,400 | 90s | 10260 Kibler | same | - | normal: 15 Spire Spider Eggs (12530) from objects 175588 / 175606 |
| 4866 | Mother's Milk | 60 | 55 | 9,950 | 1g 80s | 9563 Ragged John (Burning Steppes 65.0,23.8, Flame Crest) | same | - | normal: be poisoned by **Mother Smolderweb** (10596, 59 elite), then reach Ragged John while poisoned (Classic: the poison lasts long enough; unverified) |
| 4867 | Urok Doomhowl | 60 | 55 | 9,950 | 0 | 10799 Warosh (inside) | same | - | one kill: Warosh's Mojo (12712) from **Urok Doomhowl** (10584, 60 rare elite), tooltip 22.39% over all kills; summoning needs the Roughshod Pike (obj 175886, inside) and **Omokk's Head** (12534, from Highlord Omokk) - quest row [20] |
| 4764 | Doomrigger's Clasp | 60 | 57 | 1,650 | 0 | 9565 Mayara Brightwing (Burning Steppes 84.8,69.1, Morgan's Vigil) | same | - (4766 optional lead-in) | normal: obj 175382 Doomrigger's Coffer (inside) |
| 5001 | Bijou's Belongings | 59 | 55 | 6,400 | 1g 84s | 10257 Bijou (58 elite, friendly, inside) | same | - | normal: obj 175334 |
| 5089 | General Drakkisath's Command | 60 | 55 | 6,600 | 1g 98s | item 12780 from **Overlord Wyrmthalak** (9568, 60 elite) | 9560 Marshal Maxwell (BS 84.7,69.0) | - | one kill (starter drop, rate **pending**) |
| 4742 | Seal of Ascension | 60 | 57 | 8,300 | 2g 49s | 10299 Scarshield Infiltrator (54 elite, inside; Vaelan 10296 in Classic) | same | - | one kill x3 + luck (see the key below) |
| 4788 | The Final Tablets | 58 | 40 | 7,750 | 2g 13s | 10460 Prospector Ironboot (Tanaris 66.9,24.0) | same | 5065 | conditional: Fifth and Sixth Mosh'aru Tablets (objects 175949 / 175950, inside) |
Handed in outside after visit 1: 5002 Message to Maxwell (59, req 55, **6,400**, 2g 70s; Bijou > Maxwell; prereq 5001), 4765 Delivery to Ridgewell (60, req 57, **6,600**, 2g 70s; Mayara > 2285 Count Remington Ridgewell, Stormwind 76.9,47.8; prereq 4764), 5089 (above).

### Lower Spire, visit 2 (planned)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 5081 | Maxwell's Mission | 60 | 55 | 8,300 | 1g 80s | 9560 Marshal Maxwell | same | 5002 | normal: kill **War Master Voone** (9237, 58), **Highlord Omokk** (9196, 59), **Overlord Wyrmthalak** (9568, 60), all elite - again, because the quest is given only after Bijou's report reaches Maxwell |

### Upper Spire (visit 2, about 59-60; needs the Seal of Ascension)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 5102 | General Drakkisath's Demise | 60 | 55 | 9,950 | 2g 70s | 9560 Marshal Maxwell | same | 5089 | normal: kill **General Drakkisath** (10363, 62 boss) |
| 5047 | Pip Quickwit, At Your Service! | 60 | 57 (DB 55) | 6,600 | 1g 98s | 10776 Pip Quickwit (60 elite, friendly, inside) | 10637 Malyfous Darkhammer (Winterspring 61.0,38.8, Everlook) | - | normal (delivery of the Glowing Hunk of the Beast's Flesh 12710 he hands over: so Pip is met after **The Beast**, 10430, 62 boss) |
| 5160 | The Matron Protectorate | 60 | 57 | 6,600 | 1g 98s | 10740 Awbee (57 elite, friendly, inside) | 10929 Haleh (62 elite, friendly; Winterspring 54.5,51.2) | - | normal (delivery of Awbee's scale) |
| 4734 | Egg Freezing | 60 | 57 | 8,300 | 1g 80s | 10267 Tinkee Steamboil (BS 65.2,24.0, Flame Crest) | same | 4810 | conditional (lead-in): use the Eggscilloscope Prototype (12286) on an egg in the Rookery (obj 175124) |
| 4735 | Egg Collection | 60 | 57 | 9,950 | 4g 33s | Tinkee | same | 4734 | conditional: 8 Collected Dragon Eggs with the Collectronic Module (12287) from the Rookery eggs |

### The upper-spire key: Seal of Ascension (4742 > 4743)
| id | title | qL | req | XP | money | giver | ender | prereq |
|---|---|---|---|---|---|---|---|---|
| 4742 | Seal of Ascension | 60 | 57 | 8,300 | 2g 49s | 10299 Scarshield Infiltrator (inside) | same | - |
| 4743 | Seal of Ascension | 60 | 57 | 9,950 | 0 | same | same | 4742 |
- 4742: the Gemstones of Spirestone (12336, **Highlord Omokk** 59 elite, tooltip 32.95%), Smolderthorn (12335, **War Master Voone** 58, 33.02%) and Bloodaxe (12337, **Overlord Wyrmthalak** 60, 36.17%) - Wowhead counts every kill, so read as one kill each - plus the **Unadorned Seal of Ascension** (12219) from about 44 Spire droppers (Scarshield Acolytes, Legionnaires, Spellbinders 54-55 elite and others, and the Scarshield Quartermaster outside): rate **pending**, the luck part of the chain.
- 4743: the giver hands over Vaelan's Gift (12339); the quest needs the Unforged Seal (12323) and the Orb of Draconic Energy (12300) (row [20]). Travel to the Wyrmbog in **Dustwallow Marsh**, beat **Emberstrife** (10321, **61 elite**, 15: 56.7,87.7) down, use the Orb on him, take the Forged Seal of Ascension (obj 175322, 15: 56.4,87.8) and return to the Infiltrator **inside the Spire**. GROUP (a level-61 elite dragon).
- Reward: Seal of Ascension (12344, ring +10 Fire / Nature / Frost resistance; score 0) = the key to the upper spire.
- **What the chain costs**: the three generals are killed anyway on visit 1 (Put Her Down / Maxwell's Mission route), so the cost is the Unadorned Seal (luck), a flight to Theramore and a GROUP fight at the Wyrmbog, and a walk back to the Spire entrance; 18,250 XP for it. In Classic only one member of the group needs the Seal to open the upper door - if a group member has one, the chain is optional (unverified on Forever).

### Rewards and scores
- 4701 (choice): **Astoria Robes** (15824, cloth chest +20 Int +10 Spi +10 SP) **68.8**; Traphook Jerkin (leather chest +4 Str +18 Agi +15 Spi) 65.8; Jadescale Breastplate (mail) 10.0. Both of the first two beat the Surveyor's Tunic 59.5: take the Astoria Robes.
- 5081 (choice): **Wyrmthalak's Shackles** (13958, cloth wrist +15 Spi, healing +20 / damage +7) **51.5** - beats the Bracers of the Stone Princess 34.0 by 17.5; Halycon's Muzzle (leather shoulder +19 Int +15 SP) 52.6 beats the Rotgrip Mantle 47.4 by 5.2. Take the Shackles (the bigger gain). Voone's Vice Grips 10.2, Vosh'gajin's Strand 0.0, Omokk's Girth Restrainer plate.
- 4765 (choice): Swiftfoot Treads (leather feet +4 Str +14 Agi +12 Sta) 23.8 - below his boots; vendor 1g 55s 85c. Blinkstrike Armguards plate.
- 5102 (choice): three trinkets, not scored: Blackhand's Breadth (+1% melee crit; Use: +5% crit on the target) is the melee one.
- 4866 Ragged John's Neverending Cup and 4867 Prismcharm: trinkets, not scored. 4729 Worg Carrier and 4862 Smolderweb Carrier: pets. 4734 Eggscilloscope: quest tool. 4743: the key ring. 5002 / 5089 / 5047 / 5160 / 4735 / 4788 / 4764: no item.
- 4810 (egg lead-in, choice): Blitzcleaver (1H axe 32.0 dps +20 AP) 468.7 and Grave Scepter (1H mace +46 SP) 415.9 - shield set only.

### Lead-ins outside the dungeon
| id | title | qL | req | XP | money | giver -> ender | prereq | label |
|---|---|---|---|---|---|---|---|---|
| 4766 | Mayara Brightwing | 60 | 57 | 660 | 0 | Count Remington Ridgewell (Stormwind 76.9,47.8) -> Mayara (BS) | - | optional (4764 has no prerequisite) |
| 4726 | Broodling Essence | 52 | 50 | 5,100 | 1g 27s | Tinkee Steamboil (BS 65.2,24.0) -> same | - | normal: 8 Broodling Essence with the Draco-Incarcinatrix 900 (12284) at obj 175264 (BS 86.9,30.6 / 84.9,31.9, the black broodlings 51-52 - same ground as Dragonkin Menace) |
| 4808 | Felnok Steelspring | 54 | 50 | 2,700 | 0 | Tinkee -> 10468 Felnok Steelspring (Winterspring 61.6,38.6, Everlook) | 4726 | delivery |
| 4809 | Chillwind Horns | 54 | 50 | 5,450 | 1g 22s | Felnok -> Felnok | 4808 | **drop quest under 30%**: 8 Uncracked Chillwind Horns (12444), drop_rates.json 27.1% overall; per mob Fledgling Chillwind (7447, 53-55, Winterspring 29.6,48.5 / 48.5,45.2) 7/15 = 47%, Chillwind Chimaera 4/15, Chillwind Ravager 5/29 (11 Nov sample) |
| 4810 | Return to Tinkee | 54 | 50 | 2,700 | 0 | Felnok -> Tinkee | 4809 | delivery |
| 4907 | Tinkee Steamboil | 60 | 57 | 660 | 0 | Felnok -> Tinkee | 4810 | optional talk (4734 needs 4810, not 4907) |
| 5065 | The Lost Tablets of Mosh'aru | 58 | 40 | 7,750 | 2g 13s | Prospector Ironboot (Tanaris 66.9,24.0) -> same | 3528 | group quest (type 1): Third / Fourth Mosh'aru Tablets, objects in E. Plaguelands 63.4,7.8 / 63.8,10.2 |
- **The egg chain decision**: by rule 12 Chillwind Horns is out (27.1% overall), and with it 4810, 4734 and 4735 (and 4907). Read per mob (rule 12 allows it when the route kills only the good droppers), Fledglings give 47% on 15 kills: an [O] budget of about 17 Fledgling kills. Rule 15 keeps every dungeon quest. Braedyn's call: keep it as [O] on Fledglings (16,610 XP of lead-ins plus 18,250 in the Spire) or drop the chain silently.
- **The Mosh'aru chain**: 4788 needs 5065, which needs 3528 The God Hakkar (Sunken Temple) > 4787 The Ancient Egg (Hinterlands, group) > 3527 (chapter 51) > 3520 (chapters 46-51). 4787 and 3528 are not in the guide; they belong to the Sunken Temple spec. If round 3 does 3528, 4788 is a plain Spire quest (objects), and Ironboot then offers 8181 Confront Yeh'kinya (talk in Tanaris, 6,200 XP, choice Faded / Tattered Hakkari Cloak 20218 / 20219 - no tooltip cached) > 8182 The Hand of Rastakhan (to Molthor, Yojamba Isle, Stranglethorn 15.0,15.1, 9,300 XP; Wowhead type 62). Both are talk/delivery steps in Zul'Gurub's category; listed as optional follow-ups.

### Follow-ups outside (optional, after the Spire)
5161 Wrath of the Blue Flight (talk, Haleh, 660), 5162 Wrath of the Blue Flight (Haleh > Jeziba, W. Plaguelands 39.4,66.8 in Andorhal, 6,600), 5164 Catalogue of the Wayward (660): 7,920 XP of talking after The Matron Protectorate; the quests behind them (5166 / 5167) are out.

## b. Quests out
Wowhead rows of zone 1583:
- **Horde** (side 2, race mask 8589934770): 4724 The Pack Mistress, 4768 The Darkstone Tablet, 4769 Vivian Lagrave and the Darkstone Tablet, 4903 Warlord's Command, 4974 For The Horde!, 4981 Operative Bijou, 4982 Bijou's Belongings, 4983 Bijou's Reconnaissance Report, 6569 Oculus Illusions, 6602 Blood of the Black Dragon Champion, 98325 Blood and Thunder.
- **Profession**: 5103 Hot Fiery Death (requiredSkill [164, 270] = Blacksmithing 270; Wowhead class mask 67 includes shaman, the skill does not), 5127 The Demon Forge (Blacksmithing 270, class mask 1027).
- **Seasonal**: 8644 Stonefort the Elder (Lunar Festival).
- **Raid / endgame**: listed apart in f.
DB-only quests that touch the Spire:
- 5166 Breastplate of the Chromatic Flight / 5167 Legplates of the Chromatic Defier (after 5164): plate rewards; need Gyth's Chromatic Carapace (12871, tooltip 3.85%), Brilliant Chromatic Scales, Blood of Heroes and Stratholme / Scholomance drops.
- 5063 / 5067 / 5068 (after 5047, Malyfous's Catalogue): no XP; Stratholme / Scholomance / Arcanite materials.
- Professions 5124, 5141, 5145, 5306, 6610; other classes 7628 (warlock), 7646 / 97184 (paladin), 8968 (class mask 12); Dire Maul librams 7483-7485 and A Broken Trap 1193; Burning Steppes librams 4463 / 4481-4484 (no XP); Darkmoon Faire 7898 / 7942 / 8222 / 8223; AQ war effort 8778 / 8782 / 8785 / 8808; Argent Dawn / Naxxramas era 9128-9132, 9200 / 9202, 9237-9240; Craftsman's Writs 94258 / 94260 / 94265 / 94316 / 94340; Midsummer 9319 / 9386; cooking 8586; 96075 In Demand (required level 60; Wyrmthalak's Overseer's License 15.14% and Drakkisath's Nefarian's Remit 14.93% are two of its three items).
- Shaman class quest 97168 Material Assistance (Alliance, Eldrun Stormbreaker, Ironforge 47.1,13.8; required level 58; Azerothian Diamond + Pristine Black Diamond) shows up only because a diamond can drop in the Spire; it opens 97169 The Darkreaver Menace (Scholomance). Not a Spire quest: for the Scholomance spec.

## c. Visits
**Two visits.** One visit cannot finish the Spire:
- **Maxwell's Mission (5081)** is given only after Bijou's report (5001 inside > 5002 to Maxwell outside); its three kills are lower-spire bosses already killed on visit 1. Bijou's chain always opens (an object), so the second visit is planned, not "only if".
- **General Drakkisath's Demise (5102)** is given by Maxwell for the Command that Wyrmthalak drops on visit 1, and Drakkisath is in the upper spire.
- **The Seal of Ascension (4742 > 4743)** needs the generals' gems from visit 1 and the Wyrmbog trip before the upper door opens.
**Visit 1 - lower spire at about 57-58**: Put Her Down, Kibler's Exotic Pets, En-Ay-Es-Tee-Why, Mother's Milk, Urok Doomhowl (kill Omokk first for his head), Doomrigger's Clasp, Bijou's Belongings, the Seal gems and Unadorned Seal, General Drakkisath's Command (Wyrmthalak), The Final Tablets (if the Mosh'aru chain is done). Out: Maxwell (5002, 5089), Kibler, Ragged John, Helendis, Mayara, then Stormwind (4765) when the route passes it; Dustwallow for the Seal.
**Visit 2 - lower generals again, then the upper spire at about 59-60**: Maxwell's Mission (Voone, Omokk, Wyrmthalak), then the upper spire: The Beast (Pip Quickwit 5047), Drakkisath (5102), Awbee (5160), the Rookery eggs (4734 / 4735 if the egg chain is kept). Whether lower and upper share one instance on Forever (Classic: one Blackrock Spire instance; the upper part is a 10-player raid) is unverified - if they are separate, visit 2 is a lower run and an upper run.
A failed drop (Unadorned Seal, Drakkisath's Command, Urok's Mojo, Omokk's Head) never sends him back; the planned second visit is the only one.

## d. Levels
From the DB rows (npc [3]-[5]); lower / upper split is Classic knowledge:
- Lower spire: Scarshield trash 54-56 elite, Spirestone 54-58 elite, Smolderthorn 55-58 elite, Firebrand 56-58 elite, Bloodaxe 56-59 elite, Spire Spiders 57-58 elite (spiderlings 55-56), Bloodaxe Worg Pups 52-53; rares Burning Felguard 56, Spirestone Butcher 57, Spirestone Battle Lord / Lord Magus 58, Bannok Grimaxe / Ghok Bashguud / Quartermaster Zigris / Jed Runewatcher 59, Crystal Fang 60, Urok Doomhowl 60; bosses Shadow Hunter Vosh'gajin 58, War Master Voone 58, Mother Smolderweb 59, Highlord Omokk 59, Halycon 59, Gizrul the Slavener 60, Overlord Wyrmthalak 60 (all elite).
- Upper spire: Blackhand Dreadweaver / Summoner / Veteran 59-60, Blackhand Elite / Assassin / Iron Guard 60-61, Rage Talon 58-62, Chromatic Dragonspawn / Elite Guard 59-60 elite; Pyroguard Emberseer 60 (boss), Solakar Flamewreath 60, Goraluk Anvilcrack 61, Gyth 62, Warchief Rend Blackhand 62 (boss), The Beast 62 (boss), General Drakkisath 62 (boss); Lord Valthalak 63 (tier 0.5 summon).
- Outside: Emberstrife 61 elite (Dustwallow), Scarshield Quartermaster 55 rare elite (Blackrock Mountain 49.1,64.1).
**Run levels**: lower spire at 57-58 (59 for comfort with Wyrmthalak and Urok at 60); upper spire at 60 (bosses 62).
**Lowest level at which every pickup can be accepted: 57** (4742 Seal of Ascension, 4764 Doomrigger's Clasp, 4734 / 4735 eggs, 5160 Matron, 5047 Pip on Wowhead). Lower-spire quests without those two: 55.

## e. Where the pickups and hand-ins stand
- **46 Burning Steppes**: Flame Crest (Kibler 65.9,21.9; Ragged John 65.0,23.8; Tinkee Steamboil 65.2,24.0) and Morgan's Vigil (Helendis Riverhorn 85.8,69.0; Mayara Brightwing 84.8,69.1; Marshal Maxwell 84.7,69.0) - before visit 1, between the visits, after visit 2. Broodling Essence ground 86.9,30.6.
- **10074 Blackrock Mountain**: the Spire entrance (the Scarshield Infiltrator for 4742 / 4743 stands inside).
- **15 Dustwallow Marsh**: Emberstrife and the Forged Seal, 56.7,87.7 (Seal of Ascension, between the visits).
- **1519 Stormwind**: Count Remington Ridgewell 76.9,47.8 (4765 hand-in; optional 4766 pickup).
- **618 Winterspring**: Everlook (Malyfous Darkhammer 61.0,38.8 for 5047; Felnok Steelspring 61.6,38.6 for the egg lead-ins; Fledgling Chillwinds 29.6,48.5 / 48.5,45.2) and Haleh 54.5,51.2 (5160) - after visit 2 (Felnok before it if the egg chain is kept).
- **440 Tanaris**: Prospector Ironboot 66.9,24.0 (5065 / 4788), Yeh'kinya (8181).
- **139 Eastern Plaguelands**: the Third and Fourth Mosh'aru Tablets 63.4,7.8 (5065, before visit 1).
- Optional follow-ups: **28 Western Plaguelands** (Jeziba 39.4,66.8), **33 Stranglethorn** (Molthor 15.0,15.1).

## f. Totals (Wowhead XP, 30 Nov pull)
- **Required (normal + one kill)**: 14 quests - 4701, 4729, 4862, 4866, 4867, 4764, 5001, 5089, 5002, 4765 (visit 1 and its hand-ins, 66,750), 5081 (visit 2 lower, 8,300), 5102, 5047, 5160 (upper, 23,150) - **98,200 XP**, 23g 08s.
- **Upper-spire key**: 4742 + 4743 **18,250 XP** (luck on the Unadorned Seal; GROUP at Emberstrife).
- **Conditional**: egg chain 4734 + 4735 **18,250 XP** (needs the Chillwind Horns decision); 4788 The Final Tablets **7,750 XP** (needs the Sunken Temple chain).
- **Grind/luck**: none of the Spire quests is a multi-mob collection; the luck items are the Unadorned Seal (12219) and the starter drop for 5089 (12780), both rate pending.
- **Lead-ins outside**: egg chain 4726 / 4808 / 4809 / 4810 / 4907 **16,610 XP**; 5065 **7,750 XP**; 4766 660 (optional). Follow-ups: 5161 / 5162 / 5164 7,920; 8181 / 8182 15,500.
- **Raid / endgame, apart** (Braedyn decides):
  - Onyxia: 6502 Drakefire Amulet, **8,300 XP**, Blood of the Black Dragon Champion from General Drakkisath (tooltip 4.99% over all kills, a quest-only drop in Classic). It is the last step of the BRD Windsor chain (4322 > 6402 > 6403 > 6501 > 6502; the BRD spec gives their 25,510 XP); costs nothing beyond the Drakkisath kill already planned. The Onyxia raid itself (7495 / 7496) needs level 60.
  - Blackwing Lair: 7761 Blackhand's Command, **6,600 XP**, required level 55: the starter item 18987 drops from the **Scarshield Quartermaster** (55 rare elite, Blackrock Mountain 49.1,64.1, outside the Spire; rate pending); the hand-in is Drakkisath's Brand (obj 179880) behind Drakkisath. Cost: one rare-elite kill on the way in.
  - Hydraxian Waterlords (Molten Core): 6821 Eye of the Emberseer, **8,300 XP** (Pyroguard Emberseer, 60 boss; item 17322 rate pending), behind 6804 Poisoned Water (E. Plaguelands) and 6805 Stormers and Rumblers (Silithus, 6,000 XP) from Duke Hydraxis (Azshara 79.3,73.7); continues into Molten Core (6822-7486). Several zones for 8,300 XP inside the Spire.
  - 84377 End of the Dark Horde: required level 60, 9,950 XP, Head of Rend Blackhand to Mathias Shaw / General Marcus Jonathan in Stormwind; no starter in QuestieDB (presumably the head drops from Rend) - out for a levelling guide.
  - Dungeon Set 2 (tier 0.5) in the Spire: 8966 / 8989 The Left / Right Piece of Lord Valthalak's Amulet (8,300 each), 8995 Mea Culpa, Lord Valthalak (9,950), 8996 Return to Bodley (660); Bodley in Blackrock Mountain (48.9,63.9); required level 58, reached only through the Deliana chain. Not levelling content.

## g. In-game test list
1. Lower and upper spire: one instance or two on Forever; group size of the upper spire.
2. Seal of Ascension: where the Scarshield Infiltrator / Vaelan stands; how often the Unadorned Seal drops; Emberstrife's fight and the Orb; does one key in the group open the door?
3. The three generals' gemstones: quest-only, one each on the first kill?
4. General Drakkisath's Command: does Wyrmthalak always drop it?
5. Urok Doomhowl: the Roughshod Pike and Omokk's Head summoning; does the Mojo drop every time?
6. Mother's Milk: how long the poison lasts and whether Ragged John at Flame Crest can be reached in time.
7. Pip Quickwit: does he appear after The Beast?
8. Awbee's place (5160) and whether the Rookery eggs are reachable without a fight with the hatchers.
9. Chillwind Horns: the drop rate on Fledgling Chillwinds (the egg chain decision rests on 15 kills).
10. Where Bijou, Warosh, Doomrigger's Coffer and the Mosh'aru tablets stand (all -1,-1 in the DB).
11. Room order and which boss is lower or upper - every placement above is Classic knowledge.

## Item ids with rate pending
12219 Unadorned Seal of Ascension, 12780 General Drakkisath's Command, 18987 Blackhand's Command (raid, apart), 17322 Eye of the Emberseer (raid, apart).
