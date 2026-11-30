# Dire Maul (Wowhead zone 2557) - dungeon spec for the 48-60 route (research only, 30 Nov 2026)

Sources, all read 30 Nov 2026: `data/zone_2557.json` (Wowhead Forever, 83 rows, `_browser` 2026-11-30 on every row), the other `data/zone_*.json` files for rows filed elsewhere, `tooling/qdb/*.json` (QuestieDB Forever 1.1.7), `weights/tooltips/2026-11-30.json`, `data/drop_rates.json` (no Dire Maul item in it), and live Wowhead Forever tooltips fetched today from nether.wowhead.com for 7 items and 8 quests the cache lacks (saved in this folder under `tt/`). Gear scores: `weights/score_items.py` score() with `profiles.PROFILES['enh'].weights(40)[0]` = wdps 14, Str 2, AP 1, Int 1.19, Agi 1.13, Spi 2.5, Sta 0, SP 2, Exp 3. **There is no level-50 or level-60 weights band yet; every score below is the 40 band.** Hit, crit and trinkets are not in score(); where an item has them the line says so.

Guide check: none of the ids below is in `guide/Guidelime_ForeverShaman/*.lua` (grep of every QA/QT/QC/QS tag).

## Map of the instance as the data gives it

QuestieDB puts Dire Maul NPCs in six instance sub-zones (all coordinates -1,-1). Read from the NPCs they hold:
- 10026 = Warpwood Quarter (EAST entrance): Pusillin 57 elite, Lethtendris 57 elite, Pimgib 56 elite.
- 10027 = upper EAST (Shrine of Eldretharr): Wildspawn and Warpwood trash 54-59 elite, Zevrim Thornhoof 57, Hydrospawn 57, Old Ironbark 58 (friendly), Alzzin the Wildshaper 58 elite, the Felvine Shard object 179559.
- 10023 = Capital Gardens (WEST): Shen'dralar Ancient 60 (friendly), Tendris Warpwood 60, Illyanna Ravenoak 60, Ironbark Protectors 57-59, Highborne skeletons 57-59.
- 10024 = Court of the Highborne (WEST): Tsu'zee 59 (rare), Magister Kalendris 60.
- 10025 = Prison of Immol'thar / Athenaeum (WEST): Eldreth trash 57-59 elite, Arcane Aberration / Mana Remnant / Residual Monstrosity 57-60 elite, Revanchion 60, Immol'thar 61 elite, Prince Tortheldrin 60-61 elite, the Lorekeepers (Lydros, Javon, Mykos, Kildrath; friendly).
- 10022 = Gordok Commons (NORTH): Gordok Brute/Mage-Lord/Reaver/Captain/Warlock/Bushwacker 57-60 elite, Guard Mol'dar, Guard Fengus, Guard Slip'kik, Stomper Kreeg 59, Cho'Rush the Observer 60, Captain Kromcrush 61, King Gordok 61-62, Knot Thimblejack 50 (friendly). The Lorekeepers, Prince Tortheldrin and the Athenaeum objects (Treasure 179517, Telmius' remains 179544, Prince's Chest 179545, the Dusty Tomes 179547/179548) are listed under both 10022 and 10025.
Which entrance leads where, the doors, and whether the Athenaeum can be reached from North are Classic knowledge, **unverified**.

## a. Quests in (Alliance Dwarf Shaman)

Columns: id, title, quest level / required level, XP, money (Wowhead row), giver -> ender, objective, label.

### EAST (Warpwood Quarter) - run at 55-57, every pickup accepted at 56 (5526 and 5527 need 56)

1. **7494 Feathermoon Stronghold** - L57 / req 54, 1,500 XP, no money. Givers: Crier Goodman n2198 (Stormwind 56.4,74.1), Courier Hammerfall n10877 (Ironforge 55.9,81.4), Herald Moonstalker n10878 (Darnassus 47.8,82.0). Ender Latronicus Moonspear n7877 (Feralas 30.4,46.2, Feathermoon). Talk only. Label: **lead-in, normal** (breadcrumb: 7488 has no prerequisite, quest row [11]/[12] empty, so it is only worth it when the route passes a city herald anyway).
2. **7488 Lethtendris's Web** - L57 / req 54, 7,550 XP, 1g 70s. Giver and ender Latronicus Moonspear n7877 (Feralas 30.4,46.2). Objective: Lethtendris's Web i18426 from Lethtendris n14327 (57 elite, EAST). Drop: Wowhead 35.29% (tooltip cache, counts every kill). Label: **normal, one kill only** (named boss; same treatment as Legends of Maraudon in chapter 54). Rewards (choice): Lorespinner i18491 (MH dagger 25.0 dps, +41 SP; 1H, shield set only, 451.6), **Warpwood Bracers i270124** (leather wrist +10 Str +10 Agi; **31.3**, best for him), Satyrhide Armbands i270125 (mail wrist +14 Agi +9 Int; 26.5).
3. **7441 Pusillin and the Elder Azj'Tordin** - L58 / req 54, 7,750 XP, 1g 75s. Giver and ender Azj'Tordin n14355 (Feralas 76.9,37.4, Lariss Pavilion). Objective: Book of Incantations i18261 from Pusillin n14354 (57 elite, EAST; he runs, Classic). Drop: Wowhead 40.79%. Label: **normal, one kill only**. Rewards (choice): Spry Boots i18411 (leather feet +8 Agi; 9.0), Sprinter's Sword i18410 (2H sword, unusable), **Incanter's Pantaloons i270127** (cloth legs +13 Int +14 SP; **43.5**, best).
   - Pusillin also drops the **Crescent Key i18249** (Wowhead 71.64%, live tooltip today). Classic: it opens the doors of North and West (**unverified**). Kill Pusillin on the EAST run whatever the quest does.
4. **5527 A Reliquary of Purity** - L60 / req 56, 6,600 XP, 1g 98s. Giver and ender Rabine Saturna n11801 (Moonglade 51.7,45.1, Nighthaven). Objective: Reliquary of Purity i22201 from the Dusty Reliquary o179565 (Silithus 63.2,55.4, Southwind Village). Label: **lead-in outside, normal** (Silithus + Moonglade trip; Silithus is round-3 country, Moonglade is already on the round-3 list for Seed of Life 7066).
5. **5526 Shards of the Felvine** - L60 / req 56 (pre 5527), 8,300 XP, no money. Giver and ender Rabine Saturna (Moonglade). Objective: a Felvine Shard i18501 from the Felvine Shard object o179559 (upper EAST, 10027) after Alzzin the Wildshaper n11492 (58 elite); use the Reliquary to make the Sealed Reliquary of Purity i18540. Label: **normal** (object; the quest text says the shard comes "with the demise of Alzzin"). Rewards (choice): Milli's Shield i18535 (shield, 10.0), Milli's Lexicon i18536 (off-hand +11 SP, 22.0) - both off-hand, nothing for the 2H build: take the better sell.

### WEST (Capital Gardens, Court, Athenaeum) - run at 58-60, every pickup accepted at 56

6. **7461 The Madness Within** - L60 / req 56, 9,950 XP, 2g 98s. Giver and ender Shen'dralar Ancient n14358 (60, friendly, Capital Gardens 10023). Objective: kill the pylon guardians, then Immol'thar n11496 (61 elite) and Prince Tortheldrin n11486 (60-61 elite). Label: **normal**.
7. **7877 The Treasure of the Shen'dralar** - L60 / req 56 (pre 7461), 660 XP, 2g 70s. Giver Shen'dralar Ancient, ender the Treasure of the Shen'dralar object o179517 (Athenaeum). **7462** is the same quest with an Alliance race mask (quest row [5] 4294967373; Wowhead side blank); 7877 has no race mask. Whichever the Ancient offers; count it once. Label: **normal**. Rewards (choice): **Bonecrusher i18420 (2H mace 53.8 dps, +26 Str +30 AP; 835.6)** - the best two-hander in all three dungeons and far above the Gatorbite Axe the guide calls best at 48 (640.9, chapter 54); Backwood Helm i18421 (mail head +19 Agi +13 Sta +10 Int +10 Spi; 58.4); Sedge Boots i18424 (leather feet; 27.1). Take Bonecrusher.
8. **7482 Elven Legends** - L60 / req 54, 8,300 XP, 3g 39s. Giver and ender Scholar Runethorn n14374 (Feralas 31.6,43.5, Feathermoon). Objective: find the Skeletal Remains of Telmius Dreamseeker o179544 (Athenaeum). Label: **normal**. No item reward. (It opens the Libram quests 7483-7485, out, see b.)
9. **98830 The Broken Glaive** - L60 / req 52, 6,600 XP, 1g 98s. New on Wowhead Forever ("new"); **not in QuestieDB 1.1.7** and no Wowhead link row. The live quest tooltip (fetched today): "Deliver Tortheldrin's Broken Glaive to the Shen'dralar Ancient in Dire Maul." No item named "Tortheldrin's Broken Glaive" is in the item DB or the tooltip cache. Most likely an item-started quest from Prince Tortheldrin (**unverified**). Label: **grind/luck, conditional "if the Prince drops Tortheldrin's Broken Glaive"**; rate pending (item id unknown).

### NORTH (Gordok Commons) - run at 58-60, every pickup accepted at 57

10. **5525 Free Knot!** - L60 / req 57 (QDB; Wowhead says 56), 6,600 XP, 1g 98s. Giver and ender Knot Thimblejack n14338 (50, friendly, chained in North). Objective: a Gordok Shackle Key i18250 (drops from ten Gordok ogres and guards: 11441, 11444, 11445, 11448, 11450, 14321, 14323, 14325, 14326, 14351). Label: **grind/luck** (multi-mob drop, **rate pending**). Pick it up when Knot is reached, loot what the run gives. Freeing Knot opens Knot Thimblejack's Cache (Classic). 7429 (the repeat, 660 XP) is out.
11. **7703 Unfinished Gordok Business** - L60 / req 56, 8,300 XP, no money. Giver and ender Captain Kromcrush n14325 (61 elite, North; hostile in the DB, he speaks only after a tribute run, Classic). Objective: the Gauntlet of Gordok Might i18336 from The Prince's Chest o179545 (beside Prince Tortheldrin, WEST/Athenaeum). Label: **normal, needs North (tribute) -> West -> North**; see c. Rewards (choice): Gordok's Handguards (plate, unusable), Gordok's Gauntlets i18367 (mail hands +10 Sta +10 Int +11 SP; 33.9), Gordok's Gloves i18368 (leather; 22.1), **Gordok's Handwraps i18369 (cloth hands +10 Sta +10 Spi +7 SP; 39.0, best)**.
12. **5528 The Gordok Taste Test** - L60 / req 57, Wowhead XP blank (no XP), no money. Giver and ender Stomper Kreeg n14322 (59 elite, North; talks only when spared by a tribute run, Classic). No objective. Rewards: Gordok Green Grog i18269, Kreeg's Stout Beatdown i18284 (drinks). Label: **normal, 0 XP**, only after a tribute run.

### Any wing - the Shaman class book

13. **7505 Frost Shock and You** - L60 / req 54, 6,600 XP, no money. Started by the book i18363 from "A Dusty Tome" o179547 / o179548 (QDB: 10022 and 10025, North and West). Ender Lorekeeper Javon n14381 (Athenaeum). Quest row [5] races empty, [6] classes 64 (Shaman) - **usable by an Alliance shaman although Wowhead files it side 2** (Classic had Horde shamans only). Label: **grind/luck** (a tome that may spawn; Classic: random spawn, **unverified**); rate pending. Reward: **Royal Seal of Eldre'Thalas i18471** (shaman trinket: +18 spell damage and healing, +18 more against Demons, +15 Nature resistance; live tooltip today). Trinkets do not score in the model; by the SP weight alone it is worth 36. The Lorekeeper wants the book in any wing run: pick it up if a tome is seen.

## b. Quests listed for Dire Maul that are OUT (reason and field)

- 1193 A Broken Trap - repeatable trap repair (Thorium Widget + Frost Oil, crafted/AH goods), Wowhead XP blank. Out: profession materials, no XP.
- 1318 Unfinished Gordok Business - no giver or ender in QDB (row [1], [2] empty), Wowhead side blank: the dead twin of 7703. Out.
- 5518 / 5519 The Gordok Ogre Suit - 6,600 / no XP. Materials: 4 Bolt of Runecloth, 8 Rugged Leather, 2 Rune Thread, Ogre Tannin. QDB row [17] (required skill) is empty, but in Classic 5518 was Tailoring-only and 5519 Leatherworking-only (**unverified on Forever**). Out under rule 15 (profession content); reward is the disguise item 18258.
- 7429 Free Knot! (repeat, 660 XP) - repeatable. Out.
- 7462 - not a separate quest for him; see 7877.
- 7463 Arcane Refreshment - Mage only (row [6] = 128).
- 7481 Elven Legends, 7489 Lethtendris's Web, 7492 Camp Mojache - Horde (side 2; race mask 8589934770).
- 7483 Libram of Rapidity, 7484 Libram of Focus, 7485 Libram of Protection (1,650 XP each, req 58 in QDB) and **98685 Libram of Binding** (new, 1,650 XP, not in QDB; live tooltip: a Libram of Binding i282712 (drops from the West's Arcane Aberration/Mana Remnant/Residual Monstrosity/Arcane Torrent/Arcane Feedback and Immol'thar per QDB item row [1]), 1 Pristine Black Diamond, 2 Large Brilliant Shards, 1 Arcane Crystal; reward Arcanum of Binding i282707, "allows the binding of ancient spirits to an unfinished masterwork"). Out: a random rare libram drop plus Enchanting shards and AH gems (rules 3 and 15); endgame enchants. If Braedyn wants one, it can be a conditional "only if a Libram drops" line.
- 7498, 7499, 7500, 7501, 7502, 7503, 7504, 7506 class books - Rogue (8), Warrior (1), Mage (128), Paladin (2), Warlock (256), Hunter (4), Priest (16), Druid (1024) by row [6]. **84551 The Light and How To Swing It** (new row, not in QDB; reward i228467 has no tooltip on Wowhead Forever today) - the Paladin book's title. Out: other classes.
- 7507 Nostro's Compendium (Warrior/Paladin, row [6] = 3), 7508 / 7509 The Forging of Quel'Serrar (7509 Wowhead type 62 = raid, Onyxia), **84555 Nostro's Compendium** (side 1, req 60, row [6] empty, no giver: item-started from Nostro's Compendium of Dragon Slaying i18401). Out: raid chain (Onyxia) to a one-handed sword a shaman cannot use. Raid-related XP listed in f.
- 7631 Dreadsteed of Xoroth - Warlock (256). 7643 Ancient Equine Spirit, 7644 Blessed Arcanite Barding - Paladin (2), Human/Dwarf race mask 5.
- 7649, 7650, 7651 Enchanted Thorium Platemail I-III - Blacksmithing 300 (row [17] = [164, 300]). Out: profession.
- 8948 Anthion's Old Friend, 8949 Falrin's Vendetta, 8950 The Instigator's Enchantment, 9015 The Challenge, and every **Anthion's Parting Words** row (8951-8959, 9016-9022, 9030, 84179-84194, 97413, 97449) - the Dungeon Set 2 (Tier 0.5) upgrade chain, req 58, started by An Earnest Proposition (needs the level-60 dungeon set pieces, each a single rare boss drop) and Dead Man's Plea (a timed Baron run). Out: endgame set chain on rare drops (rule 3). **97449** is the new Alliance shaman row (Deliana in Ironforge, Boots/Kilt/Pauldrons of Elements; QDB row has no giver, ender or required level).
- 8967 The Left Piece / 8990 The Right Piece of Lord Valthalak's Amulet - the Valthalak summoning chain from Bodley (Blackrock Mountain), req 58, Brazier of Beckoning summons; 8990 is Warrior/Rogue (row [6] 9). Out: endgame summon chain (needs Blackrock Spire and its components).

## c. Visits, wings, keys

Three wings, three runs. All are 5-player dungeons (Wowhead type 81). Classic layout and mechanics below are **unverified on Forever**.
- **EAST (Warpwood Quarter)** at 55-57: Pusillin (7441, Crescent Key), Lethtendris (7488), Alzzin + Felvine Shard (5526 if 5527 was done first). One visit completes it. Needs nothing to enter. Do it first: it gives the Crescent Key.
- **WEST (Capital Gardens -> Court -> Athenaeum)** at 58-60: 7461 (pylons, Immol'thar, Prince), 7877, 7482, 98830 (if it drops), the Prince's Chest for 7703 (only with 7703 in the log). Classic: the Crescent Key opens the inner doors. Lorekeeper Javon (7505) stands in the Athenaeum.
- **NORTH (Gordok Commons)** at 58-60: 5525 Knot, the **tribute run** (Classic: kill King Gordok while Guard Mol'dar, Stomper Kreeg, Guard Fengus, Guard Slip'kik and Captain Kromcrush are left alive; Cho'Rush turns friendly; the Gordok buffs and the tribute chest follow) - 5528 and 7703 are offered only after it. Classic: the Crescent Key opens the North door.
- **7703 cannot be finished in the order East, West, North.** Its giver is in North after the tribute, its item in West, its ender in North. Two ways: (1) North tribute run, take 7703, then West, then back into the *same* North instance to hand in (works only while that instance is still open; Classic resets an empty 5-player instance after about 30 minutes - **unverified**); (2) plan a **second North visit "only if the chain opened"** (another tribute run for Kromcrush). Recommended route order: East -> North (tribute, take 7703, leave Knot's key to luck) -> West (Prince's Chest) -> North again only if 7703 is in the log with the Gauntlet.
- 98830 and 7505 hang on luck; they never send him back in.
- Which wings for a levelling shaman at 56-60: **all three** (rule 15: every dungeon with every quest). By XP: East 23,600 (+ 8,100 lead-ins), West 18,910 (+ 6,600 conditional Glaive), North 8,300 required + 6,600 luck. East is the one to do at 56-57; West and North belong at 58-60 (Immol'thar 61, King Gordok 61-62, Kromcrush 61).

## d. Levels

Trash: East 54-59 elite, West 57-60 elite, North 57-60 elite. Bosses: East Pimgib 56, Lethtendris 57, Pusillin 57, Zevrim 57, Hydrospawn 57, Alzzin 58; West Tsu'zee 59, Tendris 60, Illyanna 60, Kalendris 60, Prince Tortheldrin 60-61, Immol'thar 61; North guards 59, Cho'Rush 60, Kromcrush 61, King Gordok 61-62 (QDB npc rows [3]-[5], all rank 1 elite).
Run levels: East 56-57, West 58-60, North 58-60. Lowest level at which every pickup can be accepted: **57** (5525, 5528 need 57; the others 54-56).

## e. Zones to visit (map ids)

- Before the runs: Feralas **357** (Feathermoon: Latronicus Moonspear 30.4,46.2 and Scholar Runethorn 31.6,43.5; Lariss Pavilion: Azj'Tordin 76.9,37.4; the Dire Maul entrance is in Feralas), Silithus **1377** (Dusty Reliquary 63.2,55.4) and Moonglade **493** (Rabine Saturna 51.7,45.1) for 5527 before the East run; optionally a city herald for 7494: Stormwind **1519**, Ironforge **1537** or Darnassus **1657**.
- After: Feralas 357 (Moonspear, Runethorn, Azj'Tordin), Moonglade 493 (5526). Everything else is handed in inside.

## f. Totals (Wowhead XP, summed by script from the zone rows)

- Required, normal + one-kill (7461, 7877, 7482, 7703, 5528, 5526, 7488, 7441): **8 quests, 50,810 XP, 12g 52s** (5528 has no XP).
- Grind/luck (5525, 7505, 98830): **3 quests, 19,800 XP, 3g 96s**.
- Lead-ins outside (7494, 5527): **2 quests, 8,100 XP, 1g 98s**.
- Raid-related, out (84555, 7507, 7508, 7509): 29,850 XP (7508 has none); for a shaman only 84555 could even be taken (9,950).

## g. In-game test list

1. 98830 The Broken Glaive: how it starts (a drop from Prince Tortheldrin?), its item id and drop chance.
2. 7505 Frost Shock and You is offered to an Alliance shaman (Wowhead side 2), where the Dusty Tomes spawn, and whether the book is bind-on-pickup.
3. Which of 7462 / 7877 the Shen'dralar Ancient offers.
4. 5518/5519 Ogre Suit: is there a profession gate on Forever (QDB has none)?
5. The Crescent Key: which doors need it; whether the Lorekeepers / Athenaeum can be reached from North.
6. Tribute run: which guards must live for Kromcrush (7703) and Kreeg (5528) to talk; whether an empty North instance survives long enough to hand 7703 in after West.
7. Drop chances, rate pending: Gordok Shackle Key 18250, Frost Shock and You 18363 (tome), Felvine Shard 18501 (object), the Broken Glaive item (id unknown).
8. Wowhead 35.29% (Web) and 40.79% (Book) are all-kill figures; confirm both drop every time with the quest.
