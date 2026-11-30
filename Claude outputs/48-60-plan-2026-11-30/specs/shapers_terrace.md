# Spec: The Shaper's Terrace (new to Forever) - research for round 3 (48-60)

Researched 30 Nov 2026. Sources: QuestieDB Forever 1.1.7, Wowhead Forever rows pulled 30 Nov (`data/zone_16667.json`,
`data/zone_1537.json`), `weights/tooltips/2026-11-30.json`.

## What the data says about the three quests and the dungeon
- `data/zone_16667.json` (slug "the-shapers-terrace", refreshed 30 Nov) lists **no quests, NPCs or objects**.
- Digestible Research 95790, Panic at the Digsite 95924 and Mapping the Way Forward 95925 sit in `data/zone_1537.json`
  (Ironforge, their giver's zone) with Wowhead **category 16985, type 81 (dungeon)**, side 1, level 60, req 55. In
  QuestieDB their zoneOrSort is also **16985**, and three Horde quests share it (95926 The Dark Crystal, 95928
  Crystalline Elements, 97049 Essence of Seeping Slimes).
- All six quest texts name the place: "from the Shaper's Terrace", "in Shaper's Terrace", "near the Achromatic Crystal
  in the Shaper's Terrace". 96088 In Demand - Titan Relics also wants "Freya's Sigil from Nanaya in the Shaper's
  Terrace" (Nanaya, npc 261809).
- **So the three quests belong to a dungeon called the Shaper's Terrace by their own text and Wowhead's dungeon type.
  Nothing in the data ties category 16985 to map id 16667** (no file for 16985, no AreaTable in tooling/client, no NPC
  of these quests with a spawn). That 16985 is the Shaper's Terrace's quest category while 16667 is its map page is
  likely but not shown by the data.
- No NPC of the dungeon has a level or a spawn; **the location of the entrance is not in the data** (the ravasaurs,
  crystals and the Diemetradon / Ravasaur rewards point at Un'Goro by theme only - not data).

Gear scores: `profiles.PROFILES['enh'].weights(40)[0]`; **no level-50 (or 60) band exists yet**. Mail wearable.

## a. Quests in (Alliance Dwarf Shaman)

| id | title | qlvl | req | XP | money | label |
|---|---|---|---|---|---|---|
| 95924 | Panic at the Digsite | 60 | 55 | 6,600 | 90s | normal (kill quest) |
| 95925 | Mapping the Way Forward | 60 | 55 | 6,600 | 0 | normal (map points) |
| 95790 | Digestible Research | 60 | 55 | 6,600 | 0 | grind/luck provisional (rate pending) |

All three: giver/ender Curator Thorius (npc 8256, Hall of Explorers, Ironforge 71.5,15.7, friendly A). For 95790 the
quest row has no starter, but Thorius's NPC row lists 95790 among the quests he starts; the ender is Thorius in both.
No prerequisites in the DB; DB races 4294967373 (Alliance, Dwarf bit set).

- **95924 Panic at the Digsite**: slay 6 Ravasaur Matriarch (253215), 9 Ironhide Ravasaur (261786) and Venomridge
  (261813) - all rank 1, no levels. Kill quest: normal. Rewards (choice): Ravasaur Hide Footpads 279905 (leather feet
  +9 Str +14 Sta +11 Int) **31.1**; Diemetradon Scale Spaulders 279903 (mail shoulder +19 Sta +15 SP) 30.0.
- **95925 Mapping the Way Forward**: source item 271770 Explorers' League Cartographer's Kit; "Find Interesting
  Landmarks ... and fill out the explorer's map at each" - no structured objectives or landmark count in the DB.
  Normal. Rewards (choice): Crystal-Infused Cleaver 279908 (1H axe 40.80 dps +6 Str +9 Spi, +0.5% crit) 605.7 - one-hand,
  shield set only; Beastslayer's Trident 279910 (polearm, a shaman cannot use); Faintly Glowing Orb 279912 (off-hand,
  not for the 2H build). **Nothing for the 2H build.**
- **95790 Digestible Research**: 15 Partially Digested Journal Page 271972 from Ravasaur Hunter 253214, Matriarch
  253215, Ironhide Ravasaur 261786, Ravasaur Trapper 262685 / 262697 (rank 1) and Ravasaur Juvenile 262696 (normal
  rank). Multi-mob collection, **rate pending** (item 271972); grind/luck until the rate is known (95924's kills on
  the Matriarchs and Ironhides count toward the budget). Rewards (choice): Lost Researcher's Hood 279931 (cloth head
  +16 Sta +19 Int +10 SP) **42.6**; Expeditionary Legplates 279901 (plate, cannot wear).

## b. Quests out

| id | title | reason (field value) |
|---|---|---|
| 95926 | The Dark Crystal | Horde: DB races 8589934770, giver Master Apothecary Faranell (Undercity) |
| 95928 | Crystalline Elements | Horde: DB races 8589934770, giver Mayena Earthseeker (Thunder Bluff) |
| 97049 | Essence of Seeping Slimes | Horde: DB races 8589934770, giver Chemist Fuely (Undercity) |
| 96088 | In Demand - Titan Relics | req 60, WH xp null; needs Freya's Sigil from Nanaya plus items from the Sunken Temple and Blackmaw Hold |

None of the six Shaper's Terrace quests is in Wowhead's zone 16667 list; the three Horde ones are not in any pulled
zone file (QuestieDB only).

## c. One visit?
**Yes**: three independent quests, no chain, all from one NPC.

## d. Levels
Inside: **no levels in the data** (Venomridge, Nanaya, Ravasaur Hunter / Matriarch / Trapper, Ironhide Ravasaur rank 1;
Ravasaur Juvenile normal; Seeping Slime rank 1). Quest level 60, required 55, reward item levels 62. **Run level: about
58-60 by the quest level (unverified)**. Lowest level for every pickup: **55**.

## e. Places
Before and after: Ironforge z1537 (Curator Thorius 71.5,15.7). Instance: location not in the data.

## f. Totals
- Required (normal): 95924 6,600 + 95925 6,600 = **13,200 XP** (+90s).
- Grind/luck (provisional, rate pending): 95790 **6,600 XP**.
- Lead-ins outside: **none**.

## Gear summary
Lost Researcher's Hood 42.6 (head), Ravasaur Hide Footpads 31.1 (feet); nothing for the two-hander.

## g. In-game test list
1. Where the Shaper's Terrace entrance is; whether Wowhead category 16985 is this dungeon (map page 16667 is empty).
2. Mob and boss levels inside.
3. How many landmarks Mapping the Way Forward needs.
4. Journal page drop rate (271972).
5. That Curator Thorius offers Digestible Research (quest row has no starter; his NPC row lists it).
