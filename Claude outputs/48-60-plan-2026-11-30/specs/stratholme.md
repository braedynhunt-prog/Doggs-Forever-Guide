# Stratholme (Wowhead zone 2017) - dungeon spec for the 48-60 route (research only, 30 Nov 2026)

Sources, all read 30 Nov 2026: `data/zone_2017.json` (57 rows, all `_browser` 2026-11-30), `data/zone_139.json` and `zone_28.json` (lead-in and follow-up rows), `tooling/qdb/*.json` (QuestieDB Forever 1.1.7), `weights/tooltips/2026-11-30.json` (drop chances for Grimm's tobacco, the Baron's head and Taelan's Hammer). `data/drop_rates.json` has no Stratholme item. Scores: `score_items.score()` with `profiles.PROFILES['enh'].weights(40)[0]` (wdps 14, Str 2, AP 1, Int 1.19, Agi 1.13, Spi 2.5, Sta 0, SP 2, Exp 3). **No level-50/60 band exists yet; all scores are the 40 band.** Trinkets, hit and crit are outside score().

Guide check: none of the ids below is in the guide. Every quest in a below is side 3 on Wowhead with an empty race and class mask in QDB unless stated.

## a. Quests in

QDB places every NPC and object inside at the instance marker (-1,-1), so which side (live = Scarlet, undead = Scourge) holds what is **Classic knowledge, unverified**, marked (C).

### Pickups at Light's Hope Chapel (Eastern Plaguelands 139), no lead-in

1. **5251 The Archivist** - L60 / req 55, 8,300 XP, 3g 39s. Duke Nicholas Zverenhoff n11039 (EPL 71.6,50.1), same ender. Kill Archivist Galford n10811 (60 elite) and burn the Scarlet Archive o176245 (live side, C). Normal.
2. **5262 The Truth Comes Crashing Down** - L60 / req 55 (pre 5251), 8,300 XP, 2g 49s. Started by the Head of Balnazzar i13250, dropped by Grand Crusader Dathrohan n10812 (62 elite; he becomes Balnazzar, last boss of the live side, C). Ender Duke Zverenhoff. Label: **normal, one kill**; rate pending (13250).
3. **5263 Above and Beyond** - L60 / req 55 (pre 5262), 8,300 XP, 2g 49s. Duke Zverenhoff, same ender. Head of Baron Rivendare i13251 from Baron Rivendare n10440 (62 elite, last boss of the undead side). Wowhead 6.62% (all kills). Label: **normal, one kill** - but RULES rule 2 names "the Baron's head" as a grind/luck precedent; Braedyn's call. Needs 5262 handed in at Light's Hope before the undead run.
4. **5243 Houses of the Holy** - L60 / req 55, 6,600 XP, 1g 80s. Leonid Barthalomew the Revered n11036 (EPL 71.9,48.3), same ender. 5 Stratholme Holy Water i13180 from Supply Crates o176224 / o181085 (both sides, C). Normal (object). Rewards: choice Crown of the Penitent i13216 (cloth head +20 Int +3 SP; 29.8) or Band of the Penitent i13217 (ring, healing only; 0.0); fixed Superior Healing Potion and Greater Mana Potion. Nothing beats a level-50 head; take the potions and the better sell.
5. **5212 The Flesh Does Not Lie** - L60 / req 55, 6,600 XP, 2g 88s. Betina Bigglezink n11035 (EPL 71.7,49.9), same ender. 10 Plagued Flesh Samples i13174 from 20 Stratholme undead (QDB item row [1]: Ravaged/Mangled Cadavers, Plague Ghouls, Ghoul Raveners, Fleshflayer Ghouls, Crypt Crawlers/Beasts, Patchwork Horrors, Bile Spewers, Venom Belchers, Shrieking Banshees, The Unforgiven and most named bosses; all elite). Label: **grind/luck**, rate pending (13174).
6. **5213 The Active Agent** - L60 / req 55 (pre 5212), 6,600 XP. Betina, same ender. Scourge Data i13176 from the Scourge Data object o176249 in a ziggurat (undead side, C). Normal, but **conditional: only if 5212 was handed in before the undead run**. Rewards (choice, trinkets, not scored): Seal of the Dawn i13209 (+AP against undead; parsed as +78 AP), Rune of the Dawn i19812.
7. **5214 The Great Ezra Grimm** - L60 / req 55, 8,300 XP. Smokey LaRue n11033 (EPL 70.9,48.4), same ender. Grimm's Premium Tobacco i13172 from Ezra Grimm n11058 (61 elite). Wowhead 25.27% (all kills). Label: **normal, one kill only** (single named mob; the brief's rule). Reward: Smokey's Lighter i13171 (trinket, not scored).

### Pickups inside or at the gate

8. **5122 The Medallion of Faith** - L60 / req 55, Wowhead XP blank. Aurius n10917 (60, friendly, inside), same ender. The Medallion of Faith i12845 from Malor's Strongbox o176112 (after Malor the Zealous n11032, 60 elite, live side, C). Normal (object). No XP.
9. **5125 Aurius' Reckoning** - L60 / req 55 (pre 5122), 9,950 XP. Aurius, same ender (Classic: he joins the Baron fight; the reward is taken from him afterwards, **unverified**). Rewards (choice): Will of the Martyr i17044 (neck +10 Sta +30 AP; 30.0), **Blood of the Martyr i17045** (ring +10 Sta +10 Int +12 SP; **35.9**, best). Normal; done on the undead run.
10. **5281 The Restless Souls** (lead-in) - L60 / req 55, 6,600 XP, 1g 98s. Caretaker Alen n11038 (EPL 69.9,53.7, Light's Hope) -> Egan n11140 (EPL 11.4,26.6, outside the Stratholme gate). Talk. Normal lead-in.
11. **5282 The Restless Souls** - L60 / req 55 (pre 5281), 8,300 XP, 1g 80s. Egan, same ender. Use Egan's Blaster on Ghostly and Spectral Citizens (n10385 56-57, n10384 55-56, elite) and again on the Restless Soul: 15 souls freed (kill-credit n11122). Normal (live side gate area, C). Reward: Testament of Hope i13315 (held off-hand +5 Spi +6 SP; not for the 2H build): vendor.
12. **5848 Of Love and Family** - L60 / req 52, 6,600 XP, 1g 98s. Artist Renfray n11936 (WPL 65.8,75.4, Caer Darrow) -> Tirion Fordring n1855 (EPL 5.2,35.6, 61 elite, friendly). The painting i14679 from the Unfinished Painting o177287 in the Scarlet Bastion (live side, behind another painting, C). Normal. Lead-in chain (all Tirion, EPL, side 3): 5542 Demon Dogs, 5543 Blood Tinged Skies, 5544 Carrion Grubbage (req 52, 5,800 XP each; all three needed, row [11]) > 5742 Redemption (580 XP) > 5781 Of Forgotten Memories (6,000 XP; Taelan's Hammer i14613 from Mercutio Filthgorger n11886, 57, not elite, EPL 23.9,74.2 the Undercroft; 100%) > 5845 Of Lost Honor (6,200 XP; Symbol of Lost Honor o177264, Northdale EPL 62.5,26.8) > 5846 Of Love and Family (6,200 XP; to Artist Renfray, Caer Darrow) > 5848. The EPL route will carry most of it; the Stratholme chapter needs 5846 handed in before the live run.
13. **5463 Menethil's Gift** - L60 / req 57, 6,600 XP, 1g 98s. Step 3 of the Scholomance Ras Frostwhisper chain: Leonid Barthalomew -> the Menethil's Gift object o176631 inside (where is **unverified**); place the Keepsake of Remembrance. Then **5464 Menethil's Gift** (8,300 XP, 2g 49s) starts at the same object and ends at Leonid. Normal, conditional on the Scholomance chain (5461-5462 done; see scholomance.md).

### Follow-ups outside (counted apart)

- **5264 Lord Maxwell Tyrosus** (6,600 XP, 1g 98s; Duke -> Lord Maxwell Tyrosus n11034, EPL 71.9,48.4) > **5265 The Argent Hold** (9,950 XP, 2g 70s; open The Argent Hold o176317 at 72.0,48.4). Rewards 5265 (choice): Argent Avenger (1H sword, unusable), Argent Defender (shield), **Argent Crusader i13249** (2H staff 39.3 dps, +6 Sta +30 Int +10 Spi +45 SP; **701.3**, above the Gatorbite Axe 640.9, below Bonecrusher 835.6 from Dire Maul). Normal, Light's Hope, after 5263.
- **5861 Find Myranda** (4,950 XP; Tirion -> Myranda the Hag n11872, WPL 50.8,77.8) > **5862 Scarlet Subterfuge** (6,600 XP; Myranda -> Highlord Taelan Fordring n1842, WPL 42.0,14.8 Hearthglen, 63 elite, Scarlet) > **5944 In Dreams** (9,950 XP; Taelan -> Tirion; Classic: escort Taelan and fight Grand Inquisitor Isillien n1840, 63 elite). Label: **|cFFFF0000GROUP|r, optional** (rule 13: elites outside a dungeon, kept only for a scored upgrade). 5944 rewards: Shimmering Platinum Warhammer i15418 (2H mace 53.9 dps; 754.2 - below Bonecrusher 835.6, above everything else here), Shroud of the Exile i15421 (back +10 Int +7 Spi +12 SP; 53.4), Fordring's Seal i16058 (ring 31.1), Mark of Fordring i15411 (neck +26 AP; 26.0), Ornate Adamantium Breastplate (plate). Worth it only if Bonecrusher was not taken.

## b. Quests listed for Stratholme (or tied to it) that are OUT

- 6163 Ramstein - Horde (side 2; Nathanos Blightcaller).
- 6201 <UNUSED> The Legacy of the Ashbringer - Wowhead type 21, level 65, marked unused. Out.
- 8727 Farwhisper the Elder - Lunar Festival seasonal (zone -366), XP blank. Out.
- 84318 Oi!, 84319 Oh No Ye Don't!, 84330 A Wee Bit O' Necromancy - Paladin (row [6] = 2).
- 8945 Dead Man's Plea, 8946 Proof of Life and every Anthion's Parting Words row (8951-8959, 9016-9022, 9030, 84179-84194, 97413, 97449) - the Tier 0.5 chain (needs An Earnest Proposition with the level-60 dungeon set pieces, then a timed Baron run). Out (endgame, rare drops).
- 8968 / 8991 Left / Right Piece of Lord Valthalak's Amulet (Jarien and Sothos summon), 8970 I See Alcaz Island In Your Future... - Valthalak chain from Blackrock Mountain. Out.
- Tied by item: 5305 / 8869 Sweet Serenity, 5307 Corruption, 5124 Fiery Plate Gauntlets, 5063 / 5067 / 5068 / 5166 / 5167 (Scarlet and Chromatic armour quests) - Blacksmithing or crafting (zone -121 or crafter givers). 7485 Libram of Protection (Dire Maul libram). 7642 / 97179 Collection of Goods (Paladin). Out.

## c. Visits: live side and undead side

Two runs, both planned (C): main gate -> King's Square -> Market Row -> Crusaders' Square -> Scarlet Bastion (**live**), and main gate -> Festival Lane -> Elders' Square -> the three ziggurats (Baroness Anastari, Nerub'enkan, Maleki the Pallid) -> Slaughter Square (Ramstein) -> Baron Rivendare (**undead**). Classic: both reachable from the main gate; the Service Entrance (Key to the City from Magistrate Barthilas) is only a shortcut to the undead side. **Unverified on Forever.**
- **Live run** (57-60): 5282 souls at the gate, 5122 Medallion (Malor), 5251 Archivist, 5262 Head of Balnazzar, 5848 painting, 5243 crates, 5214 Ezra Grimm (side C unverified), 5212 samples if the cadavers and ghouls at King's Square drop them (C).
- **Between the runs, Light's Hope**: hand in 5251 and 5262 (5263 opens), 5212 if finished (5213 opens), 5243.
- **Undead run** (58-60): 5263 Baron's head, 5125 Aurius' Reckoning, 5213 Scourge Data (only if 5212 was handed in), 5463/5464 Menethil's Gift (only if the Scholomance chain reached it), 5212 samples if still short.
- After: Light's Hope (5263, 5213, 5464 at Leonid, 5212), then 5264/5265; Egan for 5282; Tirion for 5848.
- No third visit: if 5212 is short after both runs it is abandoned and 5213 is never taken; a missed head or tobacco is abandoned.

What each lead-in chain costs: Archivist, Houses of the Holy, Flesh, Ezra Grimm - nothing (Light's Hope). Restless Souls - one talk quest, Light's Hope to Egan at the gate (6,600 XP). Of Love and Family - the Tirion chain: three EPL kill/collect quests, the Undercroft (Mercutio, 57), Northdale, Caer Darrow (WPL), about 42,980 XP with 5281 (see f). Menethil's Gift - the Scholomance chain (Kirtonos done, Stromgarde in Arathi, Light's Hope).

## d. Levels

Trash (QDB, rank 1 elite unless noted): live side Crimson Guardsmen/Conjurors/Initiates 57-58, Defenders/Sorcerers/Priests 58-59, Gallants/Battle Mages/Inquisitors 59-60, Monks 58-60, Hammersmith 60, Black Guard Swordsmith 61-62; undead side cadavers 55-57, ghouls 57-60, Crypt Crawlers/Beasts 58-60, Bile Spewers 59-60, Venom Belchers 60-61, Thuzadin Necromancers 59-61, banshees 57-59, gargoyles 57-59. Bosses: Hearthsinger Forresten 57 (rare), Skul 58 (rare), Timmy the Cruel 58 (rare), Magistrate Barthilas 58, Malor 60, Cannon Master Willey 60, Archivist Galford 60, Postmaster Malown 60, Stonespine 60 (rare), Grand Crusader Dathrohan / Balnazzar 62; Baroness Anastari 59, Nerub'enkan 60, Maleki 61, Ramstein 61, Ezra Grimm 61, Baron Rivendare 62.
Run levels: live **58-60**, undead **59-60**. Lowest level at which every pickup is accepted: **57** (Menethil's Gift); all others need 52-55.

## e. Zones to visit (map ids)

Eastern Plaguelands **139** (Light's Hope: Duke Zverenhoff 71.6,50.1, Leonid 71.9,48.3, Betina 71.7,49.9, Smokey LaRue 70.9,48.4, Caretaker Alen 69.9,53.7, Lord Maxwell Tyrosus 71.9,48.4; Egan 11.4,26.6 at the gate; Tirion Fordring 5.2,35.6; the Undercroft 23.9,74.2; Northdale 62.5,26.8; the Stratholme entrance is in EPL's north-west), Western Plaguelands **28** (Artist Renfray 65.8,75.4 on Caer Darrow before the live run; Myranda 50.8,77.8 and Hearthglen 42.0,14.8 for the optional follow-ups), Arathi Highlands **45** only for the Menethil's Gift chain.

## f. Totals (Wowhead XP, summed by script)

- Required, normal + one-kill (5122, 5125, 5243, 5251, 5262, 5263, 5282, 5848, 5214): **9 quests, 64,650 XP, 13g 95s** (5122 has no XP).
- Conditional on the undead run: 5213 Active Agent 6,600 XP; 5463 Menethil's Gift 6,600 XP (+ 5464 8,300 at Leonid, counted in the Scholomance spec).
- Grind/luck (5212): **1 quest, 6,600 XP, 2g 88s**.
- Lead-ins outside (5281, 5542, 5543, 5544, 5742, 5781, 5845, 5846): 8 quests, 42,980 XP, 11g 31s (most of them are EPL route content anyway).
- Follow-ups outside (5264, 5265, 5861, 5862, 5944): 38,050 XP, 8g 14s (5861-5944 GROUP and optional).
- Raid-related: none.

## g. In-game test list

1. Which side holds Aurius, Ezra Grimm, Menethil's Gift, the Scourge Data and Malor's Strongbox; whether both sides open from the main gate.
2. Whether Plagued Flesh Samples drop on the live run (King's Square cadavers and ghouls).
3. How 5125 Aurius' Reckoning completes (Aurius dies in the Baron fight in Classic).
4. Drop chances, rate pending: Plagued Flesh Sample 13174, Head of Balnazzar 13250. Wowhead 6.62% (Baron's head) and 25.27% (Grimm's tobacco) are all-kill figures; confirm both drop with the quest.
5. Grand Inquisitor Isillien and Highlord Taelan Fordring (63 elite) for In Dreams: group size.
