# Scholomance (Wowhead zone 2057) - dungeon spec for the 48-60 route (research only, 30 Nov 2026)

Sources, all read 30 Nov 2026: `data/zone_2057.json` (47 rows, all `_browser` 2026-11-30), `data/zone_28.json`, `zone_139.json`, `zone_440.json`, `zone_1537.json`, `zone_46.json`, `zone_1583.json` (rows of the lead-in chains), `tooling/qdb/*.json` (QuestieDB Forever 1.1.7), `weights/tooltips/2026-11-30.json`, live Wowhead Forever tooltips fetched today for the Skyfury rewards, the Barov Peasant Caller and quests 5383, 97168, 97169 (saved under `tt/`). `data/drop_rates.json` has no Scholomance item. Scores: `score_items.score()` with `profiles.PROFILES['enh'].weights(40)[0]` (wdps 14, Str 2, AP 1, Int 1.19, Agi 1.13, Spi 2.5, Sta 0, SP 2, Exp 3). **No level-50/60 band exists yet; all scores are the 40 band.** Hit, crit and trinkets are outside score().

Guide check: none of the ids below is in the guide.

**What the zone file misses.** Wowhead's Scholomance category holds only 11 usable rows; the key chain (zone 28 / 440), the Ras Frostwhisper chain's middle steps (28 / 139 / 45), the Dawn's Gambit lead-ins (46 / 618 / 1583) and the Alliance shaman class quest (139 / 1537) sit in other zone files. All are listed here.

## a. Quests in

### The key: the Skeleton Key chain (Western Plaguelands, Chillwind Camp) - required gate

Scholomance's door needs the Skeleton Key i13704 (Classic; **unverified on Forever**), the fixed reward of 5505. Every step below is Alliance (race mask 4294967373, Wowhead side 1).
1. **5092 Clear the Way** - L52 / req 50, 5,100 XP, 1g 27s. Commander Ashlam Valorfist n10838 (WPL 42.7,84.0, Chillwind Camp), same ender. Kill 10 Skeletal Flayers n1783 (50-51) and 10 Slavering Ghouls n1791 (50-52) at Sorrow Hill (~38,56). Normal.
2. **5097 All Along the Watchtowers** - L56 / req 50 (pre 5092), 5,800 XP, 1g 80s. Valorfist, same ender. Mark the four Andorhal towers with the Beacon Torch (tower markers at WPL 40.0,71.6 / 42.3,66.2 / 44.3,63.2 / 46.6,71.0). Normal.
3. **5533 Scholomance** - L55 / req 55 (pre 5097), 560 XP. Valorfist -> Alchemist Arbington n11056 (WPL 42.7,83.8). Talk. Normal.
4. **5537 Skeletal Fragments** - L57 / req 55, 4,500 XP, 1g 18s. Arbington, same ender. 15 Skeletal Fragments i14619 from WPL skeletons (QDB item row [1]): Skeletal Flayer n1783 (50-51), Sorcerer n1784 (51-52), Terror n1785 (52-54), Executioner n1787 (53-55), Acolyte n1789 (55-56), Magelord n15121 (51), Warlord n1788 (56-57 elite, 6 spawns - skip); Sorrow Hill and Andorhal. **Rate pending** (14619). A gate: required whatever the rate; set the kill budget when the rate comes in.
5. **5538 Mold Rhymes With...** - L57 / req 55, 600 XP. Arbington -> Krinkle Goodsteel n5411 (Tanaris 51.5,28.8, Gadgetzan). Bring the Imbued Skeletal Fragments and **15 gold** (quest text). Normal.
6. **5801 Fire Plume Forged** - L57 / req 55, 4,500 XP, 1g 18s. Krinkle Goodsteel -> Arbington. Take the Skeleton Key Mold and **2 Thorium Bars** to the Fire Plume Ridge lava lake (Un'Goro, object o4004 at 48.9,47.0) to forge the Unfinished Skeleton Key i14645. Normal (Thorium Bars: AH, or smelted - he has Mining; no profession step needed).
7. **5803 Araj's Scarab** - L60 / req 55, 4,950 XP, 1g 49s. Arbington, same ender. Kill Araj the Summoner n1852 (**61 elite**, WPL 45.3,69.2, Andorhal) and take Araj's Scarab i14610 from Araj's Phylactery o177241 (same spot). Label: **|cFFFF0000GROUP|r lead-in** (elite outside a dungeon, kept as the key gate - rule 13's class-chain/gate precedent).
8. **5505 The Key to Scholomance** - L60 / req 55, 9,950 XP. Arbington, same ender. Reward: Skeleton Key i13704 (quest item, unique). Normal.
Cost of the key: 15g, 2 Thorium Bars, a Tanaris and an Un'Goro trip, a group for Araj. Key-chain XP 35,960, 6g 92s.

### Inside, first visit (run at 58-60; all pickups accepted at 57, the class quest at 58)

9. **5343 Barov Family Fortune** - L60 / req 52, 6,600 XP, 2g 88s. Weldon Barov n11023 (WPL 43.5,83.7, Chillwind Camp; 60 elite, friendly), same ender. Loot the four deeds from objects inside: Deed to Brill o176484, Caer Darrow o176485, Southshore o176486, Tarren Mill o176487. Normal. No reward item.
10. **5382 Doctor Theolen Krastinov, the Butcher** - L60 / req 55, 6,600 XP, 1g 98s. Eva Sarkhoff n11216 (WPL 70.2,73.7, Caer Darrow - the island Scholomance stands on), same ender. Kill Doctor Theolen Krastinov n11261 (60 elite), burn the Remains of Eva Sarkhoff o176544 and of Lucien Sarkhoff o176545. Normal.
11. **5515 Krastinov's Bag of Horrors** - L60 / req 55 (pre 5382), 6,600 XP, 1g 98s. Eva Sarkhoff. Krastinov's Bag of Horrors i13725 from Jandice Barov n10503 (61 elite). Wowhead 14.34% (all kills; the bag drops only with the quest, Classic). Label: **normal, one kill only**.
12. **5384 Kirtonos the Herald** - L60 / req 55 (pre 5515), 8,300 XP. Eva Sarkhoff. Place the Blood of Innocents (i13523, handed over on accept) in the porch brazier and kill Kirtonos the Herald n10506 (60 elite). Normal. Rewards: choice Penelope's Rose i15805 (held off-hand +11 Int +10 Spi +7 SP; off-hand, not for the 2H build), Mirah's Song i15806 (1H sword, unusable); fixed Spectral Essence i13544 (trinket; "allows communication with the deceased of Caer Darrow" - keep it, Classic uses it on Caer Darrow's ghosts). Nothing to wear: Penelope's Rose for the vendor (2g 8s 91c).
13. **5529 Plagued Hatchlings** - L58 / req 55, 6,200 XP, 2g 11s. Betina Bigglezink n11035 (EPL 71.7,49.9, Light's Hope), same ender. Kill 20 Plagued Hatchlings n10678 (57-59, not elite, inside). Normal (kill count).
14. **5582 Healthy Dragon Scale** - L58 / req 55 (pre 5529). Started by the Healthy Dragon Scale i13920 (dropped by Plagued Hatchlings). Ender Betina Bigglezink. Wowhead XP blank (no XP). Label: **grind/luck**, rate pending (13920).
15. **97168 Material Assistance** (Alliance shaman, new on Forever; Wowhead row in zone_1537, `envChange` "new") - L60 / req 58, 4,950 XP, 1g 48s. Eldrun Stormbreaker n258098 (Ironforge 47.1,13.8, shaman trainer, Forlorn Cavern), same ender. Bring an Azerothian Diamond i12800 and a Pristine Black Diamond i18335 (gems: AH, or Mining finds). Row [6] = 64 (Shaman), [5] Alliance. Label: **lead-in outside, normal (class quest)**; gem cost unknown (test list).
16. **97169 The Darkreaver Menace** (Alliance shaman, new) - L60 / req 58, 9,950 XP. Eldrun Stormbreaker, same ender ("in the Forlorn Caverns, Ironforge", live tooltip). Use the Divination Scryer in the Great Ossuary's basement, defeat the spirits (Aspects of Banality/Corruption/Malice/Shadow n14518-14521, 59-60 elite), then Death Knight Darkreaver n14516 (**62 elite**); bring Darkreaver's Head i18880. Label: **normal, class quest, one kill**; rate pending (18880). Rewards (choice, live tooltips today): **Skyfury Helm i20134** (mail head +18 Str +18 Sta +12 Int +12 Spi, +1.5% crit: **80.3** without the crit, about 89 with the doc's central Crit% 6) or Skyfury Gauntlets i20133 (mail hands +12 Sta, +1% hit, +1% crit, +14 SP: 28.0 without hit/crit, about 40 with them). **Take the Helm.**
    - QDB 97169 has no prerequisite (row [11]/[12] empty) and no source item (row [10] empty), while its Horde twin 7668 needs 7667 Material Assistance and hands out the Divination Scryer i18746 on accept. Whether 97169 needs 97168 first and how the Scryer is obtained is **unverified** - test list.
17. **4771 Dawn's Gambit** - L60 / req 57, 9,950 XP, 2g 70s. Betina Bigglezink, same ender. Place Dawn's Gambit (i12368, given on accept) in the Viewing Room, kill Vectus n10432 (60 elite). Prerequisite chain (quest rows [12]): 4726 Broodling Essence (Tinkee Steamboil n10267, Burning Steppes 65.2,24.0) > 4808 Felnok Steelspring > 4809 Chillwind Horns (Felnok, Winterspring 61.6,38.6) > 4810 Return to Tinkee > 4734 Egg Freezing and 4735 Egg Collection (**the Rookery of Upper Blackrock Spire**, zone 1583) > 5522 Leonid Barthalomew (EPL) > 5531 Betina Bigglezink > 4771. Label: **normal, conditional "only if the Blackrock Spire egg chain was done"** (it belongs to the Blackrock Spire spec). Rewards (choice): Windreaper i15853 (1H axe 39.4 dps; shield set only, 550.9), **Dancing Sliver i15854** (2H staff 38.1 dps, +12 Int +29 Spi +68 SP; **756.6** - above the Gatorbite Axe 640.9, below Bonecrusher 835.6 from Dire Maul).

### Inside, second visit - only if the chain opened

18. **5466 The Lich, Ras Frostwhisper** - L60 / req 57, 9,950 XP. Magistrate Marduke n11286 (WPL 70.6,74.1, Caer Darrow), same ender. Use the Soulbound Keepsake (i13752, given on accept) on Ras Frostwhisper n10508 (**62 elite**), kill him, take the Human Head of Ras Frostwhisper i13626 (Wowhead 1.45%: it can drop only after the Keepsake is used, so the all-kill figure means nothing). Label: **normal, one kill**. Rewards (choice): Warblade of Caer Darrow i13982 (2H sword, unusable), **Crown of Caer Darrow i13986** (cloth head +8 Sta +15 Int +20 Spi +5 SP, +15 Frost res.; **77.8**, best), Darrowspike i13984 (1H dagger, shield set only, 578.6); fixed Darrowshire Strongguard i14002 (shield, vendor).
    - Its lead-ins (all outside, none elite as givers): **5461 The Human, Ras Frostwhisper** (req 57, 6,600 XP, 1g 98s; Marduke; the Keepsake of Remembrance o176630 in the Stromgarde ruins, Arathi Highlands 45, spawns at x18-29 y63-69) > **5462 The Dying, Ras Frostwhisper** (req 57, 4,950 XP, 1g 49s; Marduke -> Leonid Barthalomew n11036, EPL 71.9,48.3) > **5463 Menethil's Gift** (req 57, 6,600 XP, 1g 98s; Leonid -> the Menethil's Gift object o176631 **inside Stratholme**) > **5464 Menethil's Gift** (req 57, 8,300 XP, 2g 49s; started at the object in Stratholme, ends at Leonid) > **5465 Soulbound Keepsake** (req 57, 4,950 XP, 1g 49s; Leonid -> Marduke). 5461 needs 5384 Kirtonos handed in (row [12]).
    - Stromgarde's ruins: whether elites stand at the Keepsake spawns is **unverified**; if they do, 5461 carries the GROUP label.

## b. Quests listed for Scholomance (or tied to it) that are OUT

- 5341 Barov Family Fortune - Horde (side 2, Alexi Barov in Tirisfal).
- **5344 The Last Barov** - L60 / req 52, 8,300 XP, 1g 80s, Alliance follow-up of 5343: kill Alexi Barov n11022 (60 elite) in the Bulwark, Horde territory. Wowhead type 41 (PvP). Reward Barov Peasant Caller i14023 (trinket, three summoned servants; no score). Out under rule 13 (elite outside, no scored upgrade, a Horde camp); Braedyn's call.
- 5383 Krastinov's Bag of Horrors - not in QDB; live tooltip "Take the Bag of Horrors to Eva Sarkhoff on Caer Darrow" - a dead twin of 5515. Out.
- 7647 Judgment and Redemption, 97184/97185 - Paladin charger chain (row [6] = 2).
- 8969 / 8992 Left / Right Piece of Lord Valthalak's Amulet (Kormok summon) - endgame Valthalak chain from Blackrock Mountain. Out.
- 8951-8959, 9016-9022, 9030, 84179-84194, 97413, 97449 Anthion's Parting Words - Tier 0.5 chain (see Dire Maul spec b). Out. 97449 is the Alliance shaman row.
- 7484 Libram of Focus (needs Skin of Shadow from Scholomance) - Dire Maul libram, out (rare drop + Enchanting/AH mats).
- 7629 Imp Delivery - Warlock. 7668 / 8258 The Darkreaver Menace, 7667 Material Assistance - Horde shaman twins.
- 5401/5405/5503 Argent Dawn Commission, 5404/5406/5508 Corruptor's Scourgestones, 5504/5507/5513 Mantles of the Dawn, 5517/5521/5524 Chromatic Mantle of the Dawn - Argent Dawn reputation turn-ins and rewards. Out (no reputation grinds).

## c. Visits

- **The key comes first** (8 steps in WPL, Tanaris, Un'Goro; Araj needs a group).
- **Visit 1** (58-60): 5343 deeds, 5382 Krastinov, 5529 hatchlings (+ 5582 if the scale drops), 97169 Darkreaver (if 97168 was handed in), 4771 Vectus (only if the egg chain was done). 5515 and 5384 can join visit 1 only by walking out to Eva Sarkhoff on Caer Darrow (next to the door) between bosses: Krastinov -> out to Eva (5382 in, 5515 out) -> Jandice -> out to Eva (5515 in, 5384 out) -> Kirtonos at the porch -> Eva. That keeps the same instance only while it stays open (Classic: about 30 minutes empty; **unverified**). Otherwise 5515/5384 move to visit 2.
- **Visit 2, only if the chain opened**: 5466 The Lich (needs 5384 done, then Arathi, Light's Hope, **Stratholme** for Menethil's Gift, Light's Hope, Caer Darrow). So the Stratholme run must come between the two Scholomance visits. Visit 2 also takes 5515/5384 if they slipped, and 97169 if the gems came late.
- A failed drop (Jandice's bag, Darkreaver's head, Ras' head, the dragon scale) never sends him back; abandon the quest.

## d. Levels

Trash 57-61 elite (Risen and Scholomance students 57-59, Necrofiends and Risen Constructs 58-61). Bosses (QDB rows [3]-[5], rank 1): Kirtonos 60, Vectus 60, Marduk Blackpool 58, Krastinov 60, Lady Illucia and Lord Alexei Barov 60, Instructor Malicia 60, The Ravenian 60, Lorekeeper Polkelt 60, Jandice Barov 61, Rattlegore 61, Darkmaster Gandling 61, Ras Frostwhisper 62, Death Knight Darkreaver 62. Run at **59-60**. Lowest level at which every pickup is accepted: **58** (97168/97169; the rest need 52-57).

## e. Zones to visit (map ids)

Western Plaguelands **28** (Chillwind Camp: Valorfist, Arbington, Weldon Barov; Sorrow Hill and Andorhal for the key; Caer Darrow: Eva Sarkhoff 70.2,73.7, Magistrate Marduke 70.6,74.1, the instance), Tanaris **440** (Krinkle Goodsteel 51.5,28.8), Un'Goro Crater **490** (lava lake 48.9,47.0), Eastern Plaguelands **139** (Light's Hope: Betina 71.7,49.9, Leonid 71.9,48.3), Ironforge **1537** (Eldrun Stormbreaker 47.1,13.8, class quest, before and after), Arathi Highlands **45** (Stromgarde, Lich chain), Stratholme **2017** (Menethil's Gift). Dawn's Gambit only: Burning Steppes **46**, Winterspring **618**, Blackrock Spire **1583**.

## f. Totals (Wowhead XP, summed by script)

- Required inside, visit 1 (5343, 5382, 5515, 5384, 5529, 97169): **6 quests, 44,250 XP, 8g 95s**.
- Second visit (5466): **9,950 XP**. Conditional Dawn's Gambit (4771): 9,950 XP, 2g 70s.
- Grind/luck (5582): 1 quest, no XP on Wowhead.
- Outside: key chain (8 quests) 35,960 XP, 6g 92s; class lead-in 97168 + Lich lead-ins 5461, 5462, 5464, 5465: 29,750 XP, 8g 92s (5463, 6,600, is counted in the Stratholme spec where it is done); Dawn's Gambit hand-ons 5522 + 5531: 6,600 XP; out follow-up 5344: 8,300 XP.
- Raid-related: none.

## g. In-game test list

1. Is the Skeleton Key still needed on Forever, and is 15g still the Gadgetzan price?
2. 97169: does it need 97168 first, and where does the Divination Scryer come from? Gem prices on the AH.
3. Araj the Summoner (61 elite) and the Stromgarde Keepsake spawns: group needed?
4. Whether a walk-out to Eva Sarkhoff keeps the instance (5515 and 5384 in one visit).
5. Drop chances, rate pending: Skeletal Fragments 14619, Healthy Dragon Scale 13920, Darkreaver's Head 18880. Jandice's bag (Wowhead 14.34%) and Ras' head (1.45%) are all-kill figures; confirm they drop every time on the quest.
6. Whether Plagued Hatchlings and the Viewing Room (Vectus) are where Classic has them.
