# Spec: The Temple of Atal'Hakkar (Sunken Temple) - research for round 3 (48-60)

Researched 30 Nov 2026. Sources: QuestieDB Forever 1.1.7 (`tooling/qdb/*.json`), Wowhead Forever zone rows pulled 30 Nov
(`data/zone_1477.json` and the giver zones' files; every row used below has `_browser` = 2026-11-30), `data/drop_rates.json`,
`weights/tooltips/2026-11-30.json`, three reward tooltips fetched today from nether.wowhead.com/forever (Da Voodoo's
rewards, not in the cache). QuestieDB keeps the quests' zoneOrSort as 1417 and puts every NPC and object inside at
spawn key 1477 with coordinates (-1,-1): **no positions inside**, and **the instance entrance is not in the data**
(Swamp of Sorrows, z8).

Gear scores: `score_items.score` with `profiles.PROFILES['enh'].weights(40)[0]` = wdps 14, Str 2, AP 1, Int 1.19,
Agi 1.13, Spi 2.5, Sta 0, SP 2.0, Exp 3. **There is no level-50 band yet**; these are the level-40 central weights.
score_items does not count +hit% or +crit% (the 13 Nov doc gives crit 14.17 per 1% at the 40 band); where an item has
them it is said beside the score. Mail is wearable.

## a. Quests in (Alliance Dwarf Shaman)

### Done in the dungeon or handed in from it

| id | title | qlvl | req | XP | money | label |
|---|---|---|---|---|---|---|
| 1475 | Into The Temple of Atal'Hakkar | 50 | 41 (DB) / 38 (WH) | 7,100 | 0 | normal (ground objects) |
| 3446 | Into the Depths | 51 | 46 | 4,900 | 91s 88c | normal (altar inside) |
| 3447 | Secret of the Circle | 51 | 46 | 6,100 | 0 | normal (statue puzzle, Idol inside) |
| 1446 | Jammal'an the Prophet | 53 | 38 | 6,550 | 0 | normal, one kill |
| 3373 | The Essence of Eranikus | 55 | 48 | 2,800 | 0 | normal, one kill (item-started) |
| 3528 | The God Hakkar | 53 | 40 | 7,900 | 2g 40s | normal (Avatar of Hakkar event) |
| 8413 | Da Voodoo (Shaman) | 52 | 50 | 6,350 | 1g 55s | normal, six one-kills - faction conflict, see below |
| 4143 | Haze of Evil | 52 | 47 | 5,100 | 1g 27s | grind/luck (25.1%) |

**1475 Into The Temple of Atal'Hakkar** - giver/ender Brohann Caskbelly (npc 5384, Stormwind 69.5,40.4). Already in the
guide: [QA1475] at 49:15 (chapter 49, Stormwind), carried through 50-57 as "for the next round". Chain behind it, all
done in the guide: 1451 (44:39) > 1452 Rhapsody's Kalimdor Kocktail (44:41 / 48:31) > 1469 Rhapsody's Tale (48:31 /
49:15) > 1475. Objective: 10 Atal'ai Tablet (item 6288) from the ground object Atal'ai Tablet (obj 37099). The DB gives
the object spawns at 1477 (-1,-1) **and three in Swamp of Sorrows z8 (76.2,43.8), (74.7,43.8), (70.5,44.5)** - Classic
has them inside only; whether any stand outside on Forever is a test item. Reward: Guardian Talisman 1490 (trinket +9
Sta, stealth-detection use; score 0, trinkets are not scored).

**3445 > 3444 > 3446 / 3447 (Marvon Rivetseeker chain)**
- Lead-in 3445 The Sunken Temple (qlvl 51, req 46, 3,650 XP + 68s 44c): Angelas Moonbreeze (npc 7900, Feathermoon,
  Feralas 31.8,45.6) > Marvon Rivetseeker (npc 7771, Tanaris 52.7,45.9). Text: "Find Marvon Rivetseeker in Tanaris."
  Not in the guide. (Horde twin 3380 is out.)
- Lead-in 3444 The Stone Circle (qlvl 51, req 46, 4,900 XP + 91s 88c; prerequisite 3380 or 3445): Marvon > Marvon.
  Item 10556 Stone Circle from Marvon's Chest (obj 149036, the Barrens z17 62.5,38.5 - Ratchet). Not in the guide.
- 3446 Into the Depths (prerequisite 3444): Marvon > the Altar of Hakkar (obj 148836) inside. "Find the Altar of
  Hakkar." No reward item.
- 3447 Secret of the Circle (prerequisite 3444): Marvon > the Idol of Hakkar (obj 148838) inside: "discover the secret
  hidden in the circle of statues" (the Atal'ai Statue objects 148830-148835 are in the DB; the order and the
  Atal'alarion summon are Classic knowledge, unverified). Reward: Hakkari Urn 10773 (container, score 0).

**1446 Jammal'an the Prophet** - giver/ender the Atal'ai Exile (npc 5598, the Hinterlands 33.8,75.2, friendly to both).
No prerequisite in the DB (the Horde 1429 > 1444 > 1445 chain is separate). Objective: Head of Jammal'an (item 6212),
dropped by Jammal'an the Prophet (5710, level 54, elite) only: one kill. Rate: tooltip has no drop chance - **rate
pending** (single named boss, one kill). Rewards (choice): Rainstrider Leggings 11123 (cloth legs +7 Sta +26 Spi +6
SP) **77.0**; Helm of Exile 11124 (mail head +11 Agi +18 Int +17 Spi) **76.3**; Leggings of Freedom and Sorrow 270115
(leather legs +16 Agi +18 Sta, Def +8) 18.1.

**3373 The Essence of Eranikus** - starts from the item Essence of Eranikus (10454), dropped by the Shade of Eranikus
(5709, level 55, elite) - **rate pending**, one kill. Ends at the Essence Font (obj 148512) inside, so it is started
and handed in in the same visit. Reward: Chained Essence of Eranikus 10455 (trinket, 140 Nature dmg/2 s poison cloud,
double vs trolls; score 0). Follow-ups outside (not dungeon quests, route planner's call): 3374 The Essence of
Eranikus (Oathstone 10589 from the Chained Essence's chain; ender Itharius, npc 5353, Swamp of Sorrows 13.7,71.7; 560
XP) > 3512 In Eranikus' Own Words (Itharius > Umbranse the Spiritspeaker, npc 8588, Winterspring 67.8,27.4; 4,200 XP
+ 99s 75c).

**3528 The God Hakkar** - giver/ender Yeh'kinya (npc 8579, Steamwheedle Port, Tanaris 67.0,22.4). Source item Egg of
Hakkar (10465) given at pickup; objective Filled Egg of Hakkar (10662; the DB gives it no source - filled during the
Avatar of Hakkar event: Hakkari Bloodkeepers 8438, Avatar of Hakkar 8443 level 49-50 elite; event steps are Classic
knowledge, unverified). Prerequisite chain:
- 3520 Screecher Spirits - done in the guide (46:46 QA, 47:40, 51:17 QT).
- 3527 The Prophecy of Mosh'aru - done in the guide (51:17 QA, 51:61 QT), **or abandoned at 51:47 if a tablet did not
  drop; then 4787 and 3528 are closed.**
- 4787 The Ancient Egg (qlvl 50, req 40, 5,900 XP + 1g 3s 25c; Wowhead type 1 = group): Yeh'kinya > Yeh'kinya; item
  12402 Ancient Egg from the object at the Hinterlands 57.6,86.8 (top of Jintha'Alor). Within 5 units the DB has 18
  spawns of Vilebranch Aman'zasi Guard (2648, 50-51 **elite**) and Hitah'ya the Keeper (10802, 51 elite):
  **GROUP lead-in**. Not in the guide.
Rewards (choice): Gemburst Circlet 10751 (cloth head +9 Sta +17 Int +18 Spi +4 SP) **73.2**; Lifeforce Dirk 10750
(1H dagger 35.94 dps, shield set only) 503.2; Shapeshifter's Helm 270117 (leather head) 34.6; Avenguard Helm 10749
(plate, cannot wear). Next in chain: 5065 The Lost Tablets of Mosh'aru (Prospector Ironboot, Tanaris; qlvl 58, type 1
group, objects in zone 139) - outside this dungeon, route planner's call.

**8411 > 8412 > 8413 Da Voodoo (Shaman class chain)** - **faction conflict in the data**: QuestieDB gives all four
(8410-8413) the Horde race mask 8589934770; Wowhead Forever 30 Nov gives 8411, 8412 and 8413 side 3 (both) and only
8410 side 2. Giver/ender of all three: Bath'rah the Windwatcher (npc 6176, Alterac Mountains 80.5,66.9, friendly AH).
Counted in, labelled "only if Bath'rah offers it" until tested in game.
- Lead-in 8411 Mastering the Elements (qlvl 52, req 50, 3,800 XP + 76s; exclusive with Horde 8410): Elemental Earth
  7067, Elemental Fire 7068, Elemental Air 7069, Elemental Water 7070 (counts empty in the DB; Classic one each,
  unverified). Droppers in the bracket from the DB: Fire - Blazing/Inferno/Magma Elementals 45-49 (Searing Gorge z51);
  Water - Sea Elementals 48-49 / Sea Spray 47-48 (Feralas z357); Air - Gusting Vortex 43-45, Living Storm 48 (Tanaris
  z440); Earth - Greater Rock Elemental 42-44 (Badlands z3). **Rates pending** (7067-7070).
- Lead-in 8412 Spirit Totem (qlvl 52, req 50, 5,100 XP + 1g 2s): Bloodshot Spider Eye 20610 (Carrion Lurker 52-53,
  Venom Mist Lurker 50-51, Plague Lurker 54-55, Carrion Vulture 50-52 - Western Plaguelands z28) and Thick Black Claw
  20611 (Diseased Black Bear 51-52, Diseased Grizzly 55-56, Carrion Vulture - WPL). Counts empty in the DB. **Rates
  pending** (20610, 20611).
- 8413 Da Voodoo (qlvl 52, req 50, 6,350 XP + 1g 55s): Amber Voodoo Feather 20606 (Gasher 5713 51, Zul'Lor 5716 52),
  Blue 20607 (Hukku 5715 52, Mijan 5717 52), Green 20608 (Zolo 5712 51, Loro 5714 51) - the six troll elites inside,
  one kill each. **Rates pending** (20606-20608). Rewards (Wowhead lists the three; its change note says "no longer"
  them, so unconfirmed): Wildstaff 20556 (2H staff 33.60 dps, +10 Str +10 Sta +10 Int +60 SP, +1% hit, +1% crit)
  **622.3** before hit/crit; Azurite Fists 20369 (mail hands +6 Agi +7 Sta +7 Int +6 Spi, +1% crit) 30.1 before crit;
  Enamored Water Spirit 20503 (trinket, Mana Spring Totem use; 0).

**4143 Haze of Evil** (Wowhead type 81 dungeon, side 1; category Un'Goro 490) - giver Gregan Brewspewer (npc 7775,
Feralas 45.1,25.6), ender Muigin (npc 9119, Marshal's Refuge, Un'Goro 42.9,9.6). Objective 5 Atal'ai Haze (11318) from
Murk Worm 5226 (47-48 elite, 22/88), Saturated Ooze 5228 (47-48 elite, 8/37), Deep Lurker 8384 (47-49 elite, 19/70):
overall 25.1% (drop_rates, 12 Nov) - about 20 kills: **grind/luck**. Lead-ins outside, not in the guide (round 2
dropped them under rule 11/12: Bloodpetal 35.3%, docs/40-50-plan-2026-11-12.md lines 547-554):
- 4141 Muigin and Larion (qlvl 52, req 47, 5,100 XP + 1g 2s): Muigin > Muigin, 15 Bloodpetal 11316 from Bloodpetal
  Lasher 48-49 / Thresher 49-50 / Flayer 51-52 / Trapper 52-53 (Un'Goro), 35.3% overall - about 43 kills. A 30-60%
  drop quest (rule 12 "[O]"), but rule 15 brings lead-ins of dungeon quests in: **Braedyn's call**.
- 4142 A Visit to Gregan (qlvl 52, req 47, 3,800 XP + 76s): Muigin > Gregan Brewspewer (Feralas), carry a Bloodpetal.
- Follow-up 4144 Bloodpetal Sprouts (3,950 XP, Muigin, Un'Goro) - outside, route planner's call.

## b. Quests out

| id | title | reason (field value) |
|---|---|---|
| 1445 | The Temple of Atal'Hakkar | Horde: WH side 2; DB races 8589934770 (no Dwarf bit) |
| 3380 | The Sunken Temple | Horde twin of 3445: WH side 2; DB races 8589934770 |
| 2868 | <TXT> The Shriveled Heart | placeholder row: "<TXT>" title, WH xp null, side null; not in QuestieDB |
| 8713 | Starsong the Elder | Lunar Festival elder: WH category -366, xp null, type null, req 1 |
| 8733 | Eranikus, Tyrant of the Dream | level-60 AQ chain: req 60, DB requiredMinRep [910, 0] (Brood of Nozdormu), prerequisite 8555 |
| 82081 | A Broken Ritual | not in QuestieDB, WH xp null, type null (season-of-discovery style raid quest) |
| 82098 | Into The Temple of Atal'Hakkar (dup) | WH type 62 (raid), req 50, no _browser stamp; not in QuestieDB |
| 82113 | Da Voodoo (dup) | WH type 62 (raid), side 2, no _browser stamp |
| 8410 | Elemental Mastery | Horde starter of the shaman chain: WH side 2, givers in Thunder Bluff / Orgrimmar; 8411 is the Alliance-usable one |
| 8232, 8236, 8253, 8257, 8418, 8422, 8425, 9053 | other classes' Sunken Temple quests | DB requiredClasses 4, 8, 128, 16, 2, 256, 1, 1024 (not 64) |
| 4146 | Zapper Fuel | Horde twin of 4143: DB races 8589934770 |
| 5141, 5145, 6610 | Dragonscale LW, Clamlette Surprise | profession: DB requiredSkill [165,225] / [185,225] |
| 8785 | The Orgrimmar Legion Needs Mojo! | Horde, req 60 |
| 96088 | In Demand - Titan Relics | req 60, WH xp null; needs items from three dungeons (Shade of Eranikus, Varrox Bleakhoof, Nanaya) |

## c. One visit?
**Yes, one visit**, provided every lead-in is done first: 3445 + 3444 (Feralas, Tanaris, Ratchet), 4787 (Jintha'Alor,
GROUP) for 3528, 8411 + 8412 for Da Voodoo, 4141 + 4142 for Haze of Evil, and Jammal'an's quest from the Hinterlands.
3373 starts and ends inside. Nothing in the data forces a second visit. If 3527 was abandoned in chapter 51, 4787 and
3528 are simply not available (no visit for them).

## d. Levels
Trash (all elite): Atal'ai Priest / Mummified Atal'ai 46-47, Atal'ai Warrior / Unliving 48-49, Witch Doctor 48-50,
Corpse Eater 49-50, Deathwalker / High Priest 50-51, Nightmare Scalebane / Wyrmkin / Wanderer 49-51, Hakkari Frostwing
49-50, Murk Worm / Saturated Ooze 47-48, Deep Lurker 47-49. Bosses (elite): Atal'alarion 50, Avatar of Hakkar 49-50,
Spawn of Hakkar 51, Weaver 51, the six trolls Zolo / Gasher / Loro 51 and Hukku / Zul'Lor / Mijan 52, Morphaz 52,
Dreamscythe and Hazzas 53, Ogom the Wretched 53, Jammal'an 54, Shade of Eranikus 55.
**Run level: about 52** (Jammal'an 54 and the Shade 55 are the top). Lowest level at which every pickup can be
accepted: **50** (8411/8412/8413); without the shaman chain 48 (3373's item), 47 for Haze of Evil, 46 for the Marvon
chain, 41 for 1475 (DB; Wowhead 38).

## e. Places
Before the run: Feralas z357 (Angelas Moonbreeze, Feathermoon; Gregan Brewspewer 45.1,25.6), Tanaris z440 (Marvon
Rivetseeker 52.7,45.9; Yeh'kinya 67.0,22.4), the Barrens z17 (Marvon's Chest, Ratchet 62.5,38.5), the Hinterlands z47
(Atal'ai Exile 33.8,75.2; Ancient Egg 57.6,86.8), Alterac Mountains z36 (Bath'rah 80.5,66.9), Western Plaguelands z28
(8412 drops), elemental zones for 8411 (Searing Gorge z51, Feralas z357, Tanaris z440, Badlands z3 - any one per item),
Un'Goro z490 (Muigin 42.9,9.6). The instance: Swamp of Sorrows z8 (entrance not in the data).
After the run: Stormwind z1519 (Brohann, 1475), the Hinterlands z47 (1446), Tanaris z440 (Yeh'kinya, 3528), Alterac
Mountains z36 (Bath'rah, 8413), Un'Goro z490 (Muigin, 4143). Optional follow-ups: Swamp of Sorrows z8 (Itharius,
3374), Winterspring z618 (3512), Un'Goro (4144), 5065 (z139).

## f. Totals
- Required in the dungeon (normal + one-kill): 1475 7,100 + 3446 4,900 + 3447 6,100 + 1446 6,550 + 3373 2,800 + 3528
  7,900 + 8413 6,350 = **41,700 XP** (35,350 without Da Voodoo if Bath'rah refuses an Alliance shaman).
- Grind/luck: 4143 **5,100 XP**.
- Lead-ins outside: 3445 3,650 + 3444 4,900 + 4787 5,900 (GROUP) + 8411 3,800 + 8412 5,100 + 4141 5,100 + 4142 3,800 =
  **32,250 XP** (13,750 for the Marvon chain and the egg alone).
- Not counted: follow-ups 3374 560, 3512 4,200, 4144 3,950, 5065 7,750.

## Gear summary (2H Enhancement, 40-band weights)
Jammal'an: Rainstrider Leggings 77.0 (legs). God Hakkar: Gemburst Circlet 73.2 (head). Taking both fills two slots
(150.2); Helm of Exile 76.3 is the same slot as the Circlet, so it only wins if the legs are already better than 77.0.
Da Voodoo: Wildstaff 622.3 + 1% hit + 1% crit - beats Bigger Rock on Bigger Stick (604.5, chapter 55 line 92) on the
score alone, below Rageroar's Best Club (631.7) before hit/crit; Blackmaw Hold's Wild Malleus (709.0) beats all.

## g. In-game test list
1. Does Bath'rah offer Mastering the Elements (8411) to an Alliance Dwarf shaman (DB race mask Horde-only; Wowhead side
   3)? Item counts for 8411 and 8412.
2. Do Atal'ai Tablets stand outside the temple in the Swamp of Sorrows (DB: three z8 spawns)?
3. The instance entrance and the room order; the statue order for Secret of the Circle; how the Egg of Hakkar is
   filled (Classic event).
4. Drop chances: Head of Jammal'an 6212, Essence of Eranikus 10454, the voodoo feathers 20606-20608 (all single bosses,
   expected one kill).
5. Da Voodoo's rewards (Wowhead change note says "no longer" Wildstaff / Azurite Fists / Enamored Water Spirit while
   still listing them).
6. Jintha'Alor top for The Ancient Egg: elite density (DB: 18 Aman'zasi Guard spawns nearby).
