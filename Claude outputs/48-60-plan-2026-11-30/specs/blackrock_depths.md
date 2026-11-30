# Blackrock Depths - quest spec for round 3 (48-60), 30 Nov 2026

Research only; nothing in the repo was changed. Written for the round-3 route planner and chapter writer.

## Data used (all read 30 Nov 2026)
- Wowhead Forever zone file `data/zone_1584.json`, `_browser_refresh` 2026-11-30, 84 rows, all current. Other zone files searched by id for lead-ins.
- QuestieDB Forever 1.1.7 (`tooling/qdb/*.json`). The DB puts BRD's interior NPCs in zone **1585** (and a few - the Ring of Law gladiators, the Vault keepers, Hurley Blackbreath, Theldren - in **1584**), every interior spawn at -1,-1 (no coordinates). Blackrock Mountain itself (Overmaster Pyron, Scarshield Quartermaster, Bodley) is zone **10074**.
- `data/drop_rates.json`, `weights/tooltips/2026-11-30.json`, `data/wowhead_quest_links.json`; live Wowhead quest tooltips for 82062 and 3911 (nether.wowhead.com, 30 Nov).
- Scores: `weights/score_items.py` parse/usable/score with `weights/profiles.py` `PROFILES['enh'].weights(40)[0]` = wdps 14, Str 2, AP 1, Int 1.19, Agi 1.13, Spi 2.5, Sta 0, SP 2.0, Exp 3 (hit and crit are not in the score; trinkets do not score). **There is no level-50 band yet**: every score below is a level-40 score. Mail is wearable. Comparison base = the items the guide hands out by chapter 54 with their quoted scores (Soothsayer's Headdress 83.8, Gatorbite Axe 640.9, Surveyor's Tunic 59.5, Treetop Leggings 54.5 / "legs about 57", Prisoner Handwraps 60.0, Rotgrip Mantle 47.4, Vinerot Sandals 47.7, Satyrmane Sash 39.9, Bracers of the Stone Princess 34.0, Coldwater Ring 26.1); round-3 chapters before BRD will move this base.
- Wowhead zones 17803 ("Blackrock Depths", new) and 17804: `data/zone_17803.json` / `zone_17804.json` hold 0 quest rows and nothing in the data refers to either id.

## What the 18 new rows are (new since the 12 Nov pull)
All 18 are **"Anthion's Parting Words"**, the last step of the Dungeon Set 2 (tier 0.5) chain, and the **same 18 ids sit in the Blackrock Spire file too**. None is a BRD quest: their Wowhead categories are Ironforge 1537, Orgrimmar 1637 and Dire Maul 2557, and they are given by Anthion Harmon (16016, E. Plaguelands) and handed in at Deliana (Forever npc 230319, Ironforge) or Mokvar. Wowhead probably lists them here because the chain's "The Challenge" (9015) is done in the Ring of Law.
- 84179-84186 (8 rows, side 1, Ironforge): Forever's per-spec set boxes (Feline/Astral/Guardian/Mender, Pursuer, Sorcerer, Merciful/Radiant/Divine Will, Dawn/Twilight, Thrill, Corrupted, Immoveable/Unstoppable): other classes by their rewards; 84185 is not in QuestieDB.
- 84187-84194 (7 rows, side 2) and 97413 (side 2, priest boxes): Horde.
- 9030 (side 1, Dire Maul category, 6,600 XP): not in QuestieDB, no rewards - an old Classic row.
- **97449 (side 1, Ironforge, 9,950 XP, required level 58)**: the **Alliance shaman** version (rewards Relief's / Eruption's / Impact's Boots, Legs and Shoulders Set). Not in QuestieDB at all (no giver, ender or prerequisite). Endgame; listed under "raid / endgame" below.
One more row is flagged "new" by Wowhead's envChange but was already in the 12 Nov file: 97197 Fragment of the Firelands (Horde).

## a. Quests in (Alliance Dwarf Shaman)

Labels: **normal**, **one kill** (a boss or named mob's item; Wowhead's rate counts every kill, quest or not), **grind/luck**, **GROUP lead-in** (elites outside), **conditional**. Giver/ender coordinates are QuestieDB map coordinates; "inside BRD" = no coordinates in the DB.

### Run 1 - upper and middle city (about 52-54)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 3801 | Dark Iron Legacy | 52 | 48 | 510 | 0 | 8888 Franclorn Forgewright (Burning Steppes 29.0,28.9 = inside Blackrock Mountain) | same | - | normal (talk) |
| 3802 | Dark Iron Legacy | 52 | 48 | 5,100 | 2g 30s | 8888 Franclorn | obj 164689 Monument of Franclorn Forgewright (inside) | 3801 | one kill |
| 4263 | Incendius! | 56 | 48 | 5,800 | 85s | 9561 Jalinda Sprig (Burning Steppes 85.4,70.1, Morgan's Vigil) | same | 4262 | normal (kill) |
| 4136 | Ribbly Screwspigot | 53 | 48 | 2,650 | 60s | 9544 Yuka Screwspigot (Burning Steppes 66.1,21.9, Flame Crest) | same | - | one kill |
| 4126 | Hurley Blackbreath | 55 | 50 | 7,050 | 1g 65s | 1267 Ragnar Thunderbrew (Dun Morogh 46.8,52.4, Kharanos) | same | - (4128 optional lead-in) | one kill |
| 4123 | The Heart of the Mountain | 55 | 50 | 5,650 | 1g 67s | 9536 Maxwort Uberglint (Burning Steppes 65.2,23.9, Flame Crest) | same | - | normal (object) |
| 4241 | Marshal Windsor | 54 | 48 | 5,450 | 1g 22s | 9560 Marshal Maxwell (Burning Steppes 84.7,69.0) | 9023 Marshal Windsor (inside, prison) | 4224 | normal (talk) |
| 4242 | Abandoned Hope | 54 | 48 | 5,450 | 0 | 9023 Marshal Windsor (inside) | 9560 Marshal Maxwell | 4241 | normal, handed in outside |
| 4341 | Kharan Mighthammer | 59 | 50 | 6,400 | 1g 84s | 2784 King Magni Bronzebeard (Ironforge 39.1,56.2) | 9021 Kharan Mighthammer (inside, prison) | 3701 | normal (talk) |
| 4342 | Kharan's Tale | 59 | 50 | 1,600 | 0 | 9021 Kharan | 9021 Kharan | 4341 | normal (listen) |
| 4361 | The Bearer of Bad News | 59 | 50 | 6,400 | 1g 84s | 9021 Kharan | 2784 King Magni | 4342 | normal, handed in outside |

Objectives and sources:
- 3802: Ironfel (10999) from **Fineous Darkvire** (9056, 54 elite) - Wowhead 33.58% over all kills (tooltip "Dropped by", 29 Nov) - one kill; place it on the Monument of Franclorn (Shrine of Thaurissan). 3801 is "speak with Franclorn": in Classic he is a ghost seen only while dead, in the middle of Blackrock Mountain (|unverified|; the DB gives Burning Steppes 29.0,28.9, which is the mountain's spot on the Steppes map). Reward 11000 Shadowforge Key (Classic: opens the Shadowforge gate; unverified).
- 4263: kill **Lord Incendius** (9017, 55 elite; Black Anvil in Classic).
- 4136: Ribbly's Head (11313) from **Ribbly Screwspigot** (9543, 53 elite, friendly until attacked, Grim Guzzler) - 37.30% tooltip - one kill. (His crony 10043 is 48-52 elite.)
- 4126: Lost Thunderbrew Recipe (11312) from **Hurley Blackbreath** (9537, 55 elite) or his **Blackbreath Cronies** (9541, 53 elite) - drop_rates.json 23.5% overall on 34 kills (Hurley 2/19, Cronies 6/15, 11 Nov sample) - one kill of the Hurley event; how he is made to spawn (the Thunderbrew lager kegs in the Grim Guzzler) is Classic knowledge, unverified.
- 4123: The Heart of the Mountain (11309) from obj 165554 (inside, no coordinates). Classic: the Secret Safe in the Vault after the Relic Coffers and Watchman Doomgrip (9476, 55 elite) - unverified. The DB has the Dark Keepers (9438-9443, 55 elite) and Doomgrip in zone 1584.
- 4241 / 4342: talk only (the prison, Detention Block in Classic). 4242 and 4361 are carried out of the instance: Maxwell in the Steppes, Magni in Ironforge.
Rewards:
- 4126 (choice): **Limb Cleaver** (12000, 2H axe 42.71 dps, speed 2.40, +21 Str +6 Sta, +9 AP against Humanoids) **648.9** (639.9 without the humanoid AP) - level with the Gatorbite Axe (640.9) on score but much faster (2.40 against 3.20; slow weapons favour Stormstrike/Windfury, which the score does not see): a side-grade, worth the vendor price 3g 94s 60c if nothing else. Swiftstrike Cudgel 460.6 (1H mace, shield set). Ragnar's Favorite Hat (leather head +11 Sta +20 SP, +0.5% hit) 40.0, below the Soothsayer's Headdress. Fixed: Dark Dwarven Lager (food).
- 4136 (choice): Splintsteel Armor (mail chest +9 Str +14 Sta +12 Spi) 48.0 - below the Surveyor's Tunic 59.5; Penance Spaulders 31.5; Rancor Boots 19.7. Take Splintsteel for the vendor (1g 68s 57c).
- 4242 (choice): **Windshear Leggings** (12041, leather legs +19 Agi +5 Sta +22 Spi) **76.5** - an upgrade over the legs he wears (Treetop Leggings 54.5, "about 57"): take it. Conservator Helm 50.0 (mail head), Cindercloth Gown 28.6, Shieldplate Sabatons (plate).
- 4263 (choice): Nightfall Gloves (leather hands +9 Str +9 Agi +9 Int) 38.9 - below the Prisoner Handwraps 60.0; Crypt Demon Bracers (mail wrist) 20.8; Sunborne Cape 12.5; Stalwart Clutch plate. Vendor pick.
- 3802 / 4123 / 4241 / 4341 / 4342 / 4361: no item reward (3802 gives the Shadowforge Key).

### Run 2 - deep city (56 or more)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 4362 | The Fate of the Kingdom | 59 | 50 | 8,050 | 2g 31s | 2784 King Magni (Ironforge 39.1,56.2) | 8929 Princess Moira Bronzebeard (58 elite, inside) | 4361 | normal (kill **Emperor Dagran Thaurissan** 9019, 59 elite) |
| 4363 | The Princess's Surprise | 59 | 50 | 9,650 | 2g 65s | 8929 Princess Moira (inside) | 2784 King Magni | 4362 | normal (talk), handed in outside |
Reward 4363 (choice): **Songstone of Ironforge** (12543, ring +7 Int +18 SP) **44.3** - beats the Coldwater Ring 26.1: take it. Magni's Will 14.0.

### Conditional - the Crumpled Note chain (run 2)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 4264 | A Crumpled Up Note | 58 | 50 | 6,200 | 1g 70s | item 11446 A Crumpled Up Note | 9023 Marshal Windsor | 4242 | grind/luck starter: "only if the note drops" |
| 4282 | A Shred of Hope | 58 | 50 | 6,200 | 2g 11s | 9023 Windsor | 9023 Windsor | 4264 | one kill x2 |
| 4322 | Jail Break! | 58 | 50 | 7,750 | 1g 75s | 9023 Windsor | 9560 Marshal Maxwell | 4282 | normal (escort, Classic; unverified) |
- 4264's note drops from about 78 Dark Iron mobs (Anvilrage Overseer 48-49 elite upward; rate **pending**, item 11446 has no tooltip in the 30 Nov cache). Its prerequisite is Abandoned Hope **handed in** (row [12] = 4242), so the note can only come on run 2. If it does not drop, the chain stops (no re-run).
- 4282: Marshal Windsor's Lost Information 11464 from **General Angerforge** (9033, 57 elite, Lyceum in Classic; rate **pending**) and 11465 from **Golem Lord Argelmach** (8983, 57 elite; tooltip 10.10% over all kills) - one kill each.
- 4322 rewards: choice Blade of Reckoning (sword, cannot use) / Skilled Fighting Blade (1H dagger 35.7 dps, 499.9, shield set only); fixed Ward of the Elements (trinket +7 all resistances, not scored).
- 4322 opens the Onyxia attunement (6402 onward, listed apart).

### Conditional - A Taste of Flame (Bael'Gar)
| id | title | qL | req | XP | money | giver | ender | prereq | label |
|---|---|---|---|---|---|---|---|---|---|
| 4023 | A Taste of Flame | 54 | 52 | 5,450 | 1g 22s | 9459 Cyrus Therepentous (55 elite, friendly; Burning Steppes 95.1,31.6) | same | - (exclusive with 4022) | GROUP lead-in |
| 4024 | A Taste of Flame | 58 | 52 | 6,200 | 2g 65s | 9459 Cyrus | same | 4022 or 4023 | one kill, conditional on the molt |
- 4023 wants a Black Dragonflight Molt (10575); the DB's only dropper is the **Frenzied Black Drake** (9461, 54 elite, Burning Steppes 94.4,31.8, beside Cyrus): rate **pending**. The other route, 4022, needs Kalaran Windblade's chain to its end (3441 > 3442 > 3443 > 3452 > 3453 > 3454 > 3462 > 3463 > 3481); it is **out** by rule 12: Golem Oil 16.5% (3442), Thorium Plated Dagger 6.8% (3443), Symbol of Ragnaros 9.5% from elites (3452). The guide does only 3441 (52_SearingGorge.lua:86).
- 4024: kill **Bael'Gar** (9016, 54 elite) for the Encased Fiery Essence (11230; its tooltip reads "the fiery essence of Bael'Gar wrapped tightly inside black dragonflight molt"; the quest's source item is 11231 Altered Black Dragonflight Molt - in Classic you use it on Bael'Gar's corpse; unverified). Rate pending (not a random drop).
- Rewards 4024 (choice): Valconian Sash (cloth waist +17 SP) 34.0 - below the Satyrmane Sash 39.9; Wyrmhide Spaulders (+12 AP, +1.5% hit) 30.0 - below the Rotgrip Mantle 47.4 (hit is worth 0 at the level-40 band); Shaleskin Cape 6.8. Vendor pick: Wyrmhide Spaulders (1g 41s 36c).

### Grind/luck
| id | title | qL | req | XP | money | giver | ender | label |
|---|---|---|---|---|---|---|---|---|
| 4286 | The Good Stuff | 56 | 50 | 5,800 | 85s | 9177 Oralius (Burning Steppes 84.6,68.7, Morgan's Vigil) | same | grind/luck: 20 Dark Iron Fanny Packs (11468) from about 40 Dark Iron droppers, rate **pending**; loot what the two runs give |
Reward: A Dingy Fanny Pack (container).

### Optional with an outside collection (GROUP)
| id | title | qL | req | XP | money | giver | ender | label |
|---|---|---|---|---|---|---|---|---|
| 4201 | The Love Potion | 54 | 50 | 5,450 | 80s | 9500 Mistress Nagmara (54 elite, friendly, Grim Guzzler) | same | picked up in run 1, handed in on run 2 |
Objectives: 4 Gromsblood (8846, an herb: no Herbalism on the route since rule 15, so the Auction House; the DB also lists vendor 16015 and Razorlash in Maraudon), 10 Giant Silver Veins (11405) from the **Cliff Breaker / Thunderer / Walker** giants in Azshara (6146-6148, 52-55 **elite**: GROUP; 71.4% on 7 kills), and Nagmara's Filled Vial (11413) filled at the Golakka Crater in Un'Goro (obj 165678, 490: 32.0,49.6). Reward (choice): **Boots of Requite** (270120, mail feet +14 Agi +12 Int +11 Spi) **57.6** - beats the Vinerot Sandals 47.7; Manacle Cuffs 31.8; Nagmara's Whipping Belt 16.0; Private Rocknot's Spare Bracers plate. Rule 13 keeps an outside-elite quest only for a scored upgrade - this one has one - but it needs the AH and two zones the route may not visit at the right time. Braedyn's call.

### Unverified (location or starter not in the data)
| id | title | qL | req | XP | money | starter | ender | note |
|---|---|---|---|---|---|---|---|---|
| 7704 | Look at the Size of It! | 50 | 45 | 4,700 | 0 | item 18950 Chambermaid Pillaclencher's Pillow, from obj 179832 Pillaclencher's Ornate Pillow (**no spawn in the DB**) | 14628 Evonice Sootsmoker (Searing Gorge 38.4,27.7) | Wowhead category Searing Gorge 51, side blank, type 1. The 12 Nov plan (`docs/40-50-plan-2026-11-12.md:571`) placed the pillow in BRD; Classic memory agrees (Shadowforge City, deep); unverified. Reward Evonice's Landin' Pilla (trinket +10 Spi, not scored). Normal if the pillow is there. |
| 82062 | Ever After | 56 | 48 | 7,300 | 85s | **none in QuestieDB or Wowhead's tooltip** | 222530 Rugged Traveler (51 elite, friendly; Burning Steppes 35.8,19.8 - outside the mountain's Steppes gate) | Wowhead category BRD, side 3, no type; tooltip text only "Speak with the Rugged Traveler." Rewards are not equipment (Premo's Poise-Demanding Uniform shirt, Student Fodder, Traveler's Symbols). Starter must be read on the Wowhead quest page or in game. |

### Lead-ins outside the dungeon
| id | title | qL | req | XP | money | giver -> ender | prereq | label |
|---|---|---|---|---|---|---|---|---|
| 4262 | Overmaster Pyron | 52 | 48 | 5,100 | 1g 53s | 9561 Jalinda Sprig (BS 85.4,70.1) -> same | - | GROUP lead-in: kill **Overmaster Pyron** (9026, 52 elite) in Blackrock Mountain (10074: 46.8,67.7), outside the BRD portal; with the dungeon group on the way in. Opens 4263. |
| 4182 | Dragonkin Menace | 54 | 48 | 5,450 | 1g 84s | 9562 Helendis Riverhorn (BS 85.8,69.0) -> same | - | **GROUP lead-in**: 15 Black Broodlings (51-52), 10 Black Dragonspawn (52-53 **elite**), 4 Black Wyrmkin (53-54 **elite**), 1 Black Drake (50-52 **elite**), north-east Burning Steppes (about 84-90, 27-44) |
| 4183 | The True Masters | 54 | 48 | 4,100 | 92s | Helendis -> 344 Magistrate Solomon (Redridge 24.9,44.5) | 4182 | delivery |
| 4184 | The True Masters | 54 | 48 | 4,100 | 92s | Solomon -> 1748 Highlord Bolvar (Stormwind 80.2,38.4) | 4183 | delivery |
| 4185 | The True Masters | 54 | 48 | 540 | 0 | Bolvar -> Bolvar | 4184 | talk to Lady Katrana Prestor (1749) |
| 4186 | The True Masters | 54 | 48 | 5,450 | 1g 22s | Bolvar -> Solomon (Redridge) | 4185 | delivery |
| 4223 | The True Masters | 54 | 48 | 540 | 0 | Solomon -> 9560 Marshal Maxwell (BS 84.7,69.0) | 4186 | delivery |
| 4224 | The True Masters | 54 | 48 | 540 | 0 | Maxwell -> Maxwell | 4223 | talk to Ragged John (9563, BS 65.0,23.8, Flame Crest) |
| 3702 | The Smoldering Ruins of Thaurissan | 54 | 50 | 540 | 0 | 8879 Royal Historian Archesonus (Ironforge 38.4,55.3) -> same | - | listen |
| 3701 | The Smoldering Ruins of Thaurissan | 54 | 50 | 5,450 | 1g 65s | Archesonus -> Archesonus | 3702 | 2 Thaurissan Relics (obj 153556, BS 60.3,35.1 / 59.6,37.7, Ruins of Thaurissan); reward Ring of the Aristocrat (+10 Sta +6 Spi) 15.0, below his rings |
| 4128 | Ragnar Thunderbrew | 55 | 50 | 560 | 0 | 9540 Enohar Thunderbrew (Blasted Lands 63.6,20.6) -> Ragnar (Kharanos) | - | optional: 4126 has no prerequisite (row [12] empty), Ragnar gives it anyway; only if the route passes Nethergarde |
| 4023 | A Taste of Flame | 54 | 52 | 5,450 | 1g 22s | see above | - | GROUP lead-in (molt from an elite drake, rate pending) |
The Windsor chain (4241, 4242 and the conditional 4264-4322) hangs on 4182 Dragonkin Menace: without that GROUP quest it is out, 10,900 XP required plus 20,150 conditional.

## b. Quests out (every non-Anthion Wowhead row of zone 1584 plus the DB-only quests that touch BRD)
- **Horde** (Wowhead side 2 and/or QuestieDB race mask 8589934770 = Horde only): 3907 Disharmony of Fire, 3981 Commander Gor'shak, 3982 / 4001 What Is Going On?, 4002 The Eastern Kingdoms, 4003 The Royal Rescue and 4004 The Princess Saved? (Wowhead side blank, race mask 8589934770), 4063 The Rise of the Machines, 4081 / 4082 KILL ON SIGHT, 4121 Precarious Predicament, 4122 Grark Lorkrub, 4132 Operation: Death to Angerforge, 4133 Vivian Lagrave, 4134 Lost Thunderbrew Recipe, 7201 The Last Element, 97197 Fragment of the Firelands.
- **Profession**: 4083 The Spectral Chalice (requiredSkill [186, 230] = Mining 230).
- **Placeholder / no giver**: 3911 The Last Element (side blank, not in QuestieDB, Wowhead link file start/end empty; its reward is Lagrave's Seal, the Horde Vivian Lagrave's ring - a stray twin of 7201); 4299 "<NYI> <TXT>The Tomb of the Seven" (not in QuestieDB, NYI title).
- **No XP / reputation or repeatable**: 4295 Rocknot's Ale (Wowhead XP empty, quest level 1; Dark Iron Ale Mugs to Private Rocknot); 4324 Yuka Screwspigot (XP empty; Winterspring -> Burning Steppes delivery that 4136 does not need); 6642-6646 Favor Amongst the Brotherhood (required level 60, rep [59, 1], no XP); 7604 A Binding Contract (required level 60, Thorium Brotherhood contract for the Sulfuron plans); 7737 Gaining Acceptance (DB only; no XP, rep [59, 3000]).
- **Seasonal**: 8619 Morndeep the Elder (Lunar Festival, zone -366).
- **Not a BRD quest although an item drops there** (DB only): the Burning Steppes Librams 4463, 4481-4484 (no XP; random Libram drops plus reagents), Darkmoon Faire turn-ins 7898 / 7903 / 7942 / 7943 / 7946 / 8222 / 8223, Argent Dawn / Naxxramas-era 9124 / 9125 / 9128 / 9129 / 9131 / 9132 / 9202 / 9237-9240, Craftsman's Writs 94316 / 94340, A Broken Trap 1193 (Dire Maul), Dirge's Kickin' Chimaerok Chops 8586 (cooking), Uniform Supplies 8782 / 8808 (AQ war effort), Three Kings of Flame 8961 (tier 0.5, Bodley), 5124 / 5144 / 5146 / 6610 / 8763 / 8799 (professions), 7627 (warlock), 8410 / 8411 (Horde shaman level-50 quests: race mask 8589934770), 96075 In Demand - Blackrock Legal Records (required level 60; Pix Xizzix, Booty Bay; three boss items at about 15% each, one of them Emperor Thaurissan's Bronzebeard Wedding Contract 272019 14.77%).
- **Anthion's Parting Words** rows: see "18 new rows" above; 8951-8959 Alliance other classes (class masks 1, 2, 4, 8, 16, 128, 256, 1024), 9016-9022 Horde.

## c. Visits
**Two visits, both planned.** One visit cannot finish BRD for an Alliance player, whatever the level: both Alliance chains need a hand-in outside between the first and second halves.
- Windsor: 4241 is handed in to Windsor in the prison; 4242 must be handed in to Maxwell (Morgan's Vigil) before the Crumpled Note can drop (4264 row [12] = 4242), and 4282's targets are deep-city bosses (57).
- Kharan: 4361 goes to Magni in Ironforge, who gives 4362 (the Emperor, 59 elite).
**Run 1 at about 52-54** (upper city: the prison, the Ring of Law, the Grim Guzzler): 4241 + 4242 (talk to Windsor), 4341 + 4342 + 4361 (Kharan), 4136 Ribbly, 4126 Hurley, 4201 pickup (Nagmara), Overmaster Pyron (4262) on the way in. **If the group goes on to the middle city** (bosses 54-55): 4263 Incendius, 3802 Fineous + the Shrine, 4123 the Vault, 4024 Bael'Gar (if the molt was found). Otherwise these move to run 2. Room order is Classic knowledge, unverified.
**Run 2 at 56 or more** (deep city: Lyceum, Manufactory, Imperial Seat): 4362 the Emperor (59) and 4363 Moira; the conditional Crumpled Note chain (4264 note from the Anvilrage guards, 4282 Angerforge 57 + Argelmach 57, 4322 Jail Break back in the prison); 4201 hand-in if collected; 4286 and anything left from run 1. Attunement to the Core (7848) and The Challenge (9015) would also be run 2 (apart).
Not a "second visit only if the chain opened": both chains always open (talk-only starts). The Crumpled Note part is conditional inside run 2 ("only if the note drops"; never a third visit).

## d. Levels
From the DB rows (npc [3]-[5]):
- Upper city: Anvilrage Overseer/Warden/Guardsman/Footman/Soldier/Medic 48-53 elite, Fireguard 50-52 elite, Twilight's Hammer Torturer 50-51 / Emissary 52-53 elite, Bloodhounds 49-50; Lord Roccor 51, High Interrogator Gerstahn 52, Houndmaster Grebmar 52, Pyromancer Loregrain 52 (elites). Ring of Law gladiators Ok'thor 53, Hedrum 53, Grizzle 54, Eviscerator 54, Anub'shiah 54, Gorosh 56 (elites, zone 1584). Grim Guzzler: patrons 48-52, Ribbly 53, Nagmara 54, Plugger 55, Phalanx 55, Hurley 55, Cronies 53.
- Middle city: Bael'Gar 54, Fineous Darkvire 54, Lord Incendius 55, Warder Stilgiss 56, Verek 55, Dark Keepers 55, Watchman Doomgrip 55, Anvilrage Officer/Marshal/Captain 53-56, Doomforge Dragoon 54-55, Ragereaver Golem 54-55, Fireguard Destroyer 54-56 (elites).
- Deep city: the Seven (Hate'rel/Anger'rel 55, Vile'rel/Gloom'rel/Seeth'rel/Doom'rel/Dope'rel 56), Panzor 57 rare elite, General Angerforge 57, Golem Lord Argelmach 57, Ambassador Flamelash 57, Magmus 57, Princess Moira 58, Emperor Dagran Thaurissan 59 (elites); Wrath Hammer / Molten War Golems 55-56.
- Outside: Overmaster Pyron 52 elite (Blackrock Mountain), the Burning Steppes black dragonkin 50-54 elite (4182), Frenzied Black Drake 54 elite.
**Run levels**: run 1 at 52-54 (53 is comfortable for the upper city); the middle bosses (54-55) suit 54+; run 2 at 56-57 (Emperor 59).
**Lowest level at which every pickup can be accepted: 52** (4023 / 4024 A Taste of Flame). Without A Taste of Flame: 50 (Kharan, Hurley, Heart of the Mountain, The Good Stuff, the Crumpled Note chain).

## e. Where the pickups and hand-ins stand (QuestieDB / Wowhead map ids)
- **46 Burning Steppes**: Morgan's Vigil (Marshal Maxwell 84.7,69.0; Helendis 85.8,69.0; Jalinda Sprig 85.4,70.1; Oralius 84.6,68.7), Flame Crest (Yuka Screwspigot 66.1,21.9; Maxwort Uberglint 65.2,23.9; Ragged John 65.0,23.8), Cyrus Therepentous 95.1,31.6 and the Frenzied Black Drake 94.4,31.8, the Ruins of Thaurissan relics 60.3,35.1, the dragonkin for 4182 (84-90, 27-44), the Rugged Traveler 35.8,19.8 (82062). Before and after both runs.
- **10074 Blackrock Mountain** (Wowhead category 25): the BRD portal, Overmaster Pyron 46.8,67.7, Franclorn Forgewright (the DB gives him on the Steppes map, 46: 29.0,28.9). Lothos Riftwaker (7848) is on the Searing Gorge map, 51: 32.1,94.7.
- **1537 Ironforge**: Royal Historian Archesonus 38.4,55.3 (3702 / 3701); King Magni 39.1,56.2 (4341 before run 1; 4361 / 4362 between the runs; 4363 after run 2).
- **1 Dun Morogh**: Ragnar Thunderbrew, Kharanos 46.8,52.4 (4126 before and after run 1).
- **44 Redridge** (Magistrate Solomon 24.9,44.5) and **1519 Stormwind** (Bolvar 80.2,38.4): the True Masters lead-in, before run 1.
- Optional: **4 Blasted Lands** (Enohar 63.6,20.6, 4128); **16 Azshara** and **490 Un'Goro** (4201); **51 Searing Gorge** (Evonice Sootsmoker 38.4,27.7, 7704).
Order: (Ironforge 3702 > Burning Steppes relics 3701 > Ironforge 4341) and (Steppes 4182 > Redridge > Stormwind > Redridge > Steppes Maxwell > Flame Crest Ragged John > Maxwell 4241) before run 1; Maxwell (4242) and Magni (4361 > 4362) between the runs; Maxwell (4322), Magni (4363), Oralius, Maxwort, Yuka, Jalinda, Cyrus, Ragnar after.

## f. Totals (Wowhead XP, 30 Nov pull)
- **Required (normal + one kill)**: 13 quests - 3801, 3802, 4263, 4136, 4126, 4123, 4241, 4242, 4341, 4342, 4361, 4362, 4363 - **69,760 XP**, 16g 94s (run 1 + its outside hand-ins 52,060; run 2 17,700).
- **Conditional** (in the route, done only if the item turns up): Crumpled Note chain 4264 / 4282 / 4322 **20,150 XP**; A Taste of Flame 4024 **6,200 XP** (needs the 4023 molt).
- **Grind/luck**: 4286 The Good Stuff **5,800 XP**.
- **Optional with outside GROUP collection**: 4201 The Love Potion **5,450 XP**.
- **Unverified starter or location**: 7704 4,700 and 82062 7,300 (**12,000 XP**).
- **Lead-ins outside**: 4262 5,100 (GROUP), 4182 5,450 (GROUP), 4183-4224 15,270 (the True Masters deliveries), 3702 + 3701 5,990, 4023 5,450 (GROUP, rate pending), 4128 560 (optional) - **37,820 XP** in all (32,370 without 4023).
- **Raid / endgame, apart** (Braedyn decides):
  - Molten Core attunement: 7848 Attunement to the Core, 6,600 XP, required level 55, Lothos Riftwaker (Searing Gorge map 32.1,94.7, in Blackrock Mountain); the Core Fragment lies at the Molten Core portal in the deep city (Classic). Cost: a detour inside run 2 and a talk to Lothos; no extra visit.
  - Onyxia attunement (follows 4322): 6402 Stormwind Rendezvous 660 (Stormwind gate), 6403 The Great Masquerade 9,950 (Stormwind escort; Wowhead type 62 raid; its twin 99435 from Squire Rowe is exclusive), 6501 The Dragon's Eye 6,600 (to Haleh, Winterspring 54.5,51.2), 6502 Drakefire Amulet 8,300 (Blood of the Black Dragon Champion from General Drakkisath, upper Blackrock Spire; tooltip 4.99% over all kills) = **25,510 XP**; then 7495 / 7496 (required level 60, Onyxia's head, 19,900 XP). Cost: a Stormwind visit, Winterspring, and Drakkisath (the UBRS run in the BRS spec).
  - Dungeon Set 2 (tier 0.5): 9015 The Challenge (Ring of Law, Theldren 60 elite, 6,600 XP, required level 58; reached only through the Deliana / Mux / Anthion chain in Ironforge, Gadgetzan, Winterspring, Silithus, the Plaguelands, Stratholme and Dire Maul) and 97449 Anthion's Parting Words for the Alliance shaman (9,950 XP, required level 58, not in QuestieDB). Not a levelling chain.

## g. In-game test list
1. Franclorn Forgewright (3801): visible only as a ghost? Where in Blackrock Mountain?
2. Hurley Blackbreath: how he is made to appear; does the Lost Thunderbrew Recipe drop on the first kill of him or a crony?
3. The Heart of the Mountain: the Vault, the Relic Coffer keys and Watchman Doomgrip - how long does it take, and can a run-1 group do it?
4. A Crumpled Up Note: does it drop only after Abandoned Hope is handed in, how often, and from which dwarves?
5. Marshal Windsor's Lost Information from Angerforge and Argelmach: one each, quest-only?
6. Jail Break!: the escort's route and whether it can be done after the deep bosses in the same run.
7. A Taste of Flame: does the Frenzied Black Drake drop the Black Dragonflight Molt for 4023, and is it always up? How is the Altered Molt used on Bael'Gar?
8. Chambermaid Pillaclencher's Pillow (7704): is it in BRD, and where?
9. Ever After (82062): what starts it?
10. The Love Potion: is Gromsblood on the Auction House at a sane price; are the Cliff Giants in Azshara still elite on Forever?
11. Dark Iron Fanny Packs: rate per Anvilrage kill (The Good Stuff, 20 needed).
12. Room order and which boss guards what (upper / middle / deep) - every placement above is Classic knowledge.
13. Shadowforge Key (3802): what it opens on Forever.
14. Whether the Gatorbite Axe or the Limb Cleaver wins on the kills/hour model (speed 3.20 against 2.40); the score ties them.

## Item ids with rate pending
11446 A Crumpled Up Note, 11464 Marshal Windsor's Lost Information (Angerforge), 11468 Dark Iron Fanny Pack, 10575 Black Dragonflight Molt (Frenzied Black Drake), 11230 Encased Fiery Essence (Bael'Gar; probably made from the molt, not a drop).
