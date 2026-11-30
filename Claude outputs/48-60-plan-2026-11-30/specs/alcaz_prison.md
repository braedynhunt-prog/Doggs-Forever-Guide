# Spec: Alcaz Prison (new to Forever) - research for round 3 (48-60)

Researched 30 Nov 2026. Sources: QuestieDB Forever 1.1.7, Wowhead Forever rows pulled 30 Nov (`data/zone_16620.json`,
`zone_15.json`, `zone_1519.json`, `zone_36.json`, `zone_40.json`, `zone_33.json`), `data/wowhead_quest_links.json`
(quest pages read 12 Nov), `data/drop_rates.json` (29 Nov single-dropper tooltips), `weights/tooltips/2026-11-30.json`.
QuestieDB zoneOrSort for the dungeon quests is 16620. **No NPC inside has a level or a spawn in the DB** (every
Alcaz NPC row: levels None, spawns None, rank 1); **the entrance is not in the data** (Alcaz Island, Dustwallow Marsh
z15, by the name and the Horde giver Sergeant Ulka standing at 70.3,18.9; the outdoor Strashaz naga there are 59-61
elites at x69-77 y14-23).

Gear scores: `profiles.PROFILES['enh'].weights(40)[0]` (Str 2, AP 1, Int 1.19, Agi 1.13, Spi 2.5, Sta 0, SP 2.0);
**no level-50 band exists yet**. Mail wearable.

## a. Quests in (Alliance Dwarf Shaman)

| id | title | qlvl | req | XP | money | label |
|---|---|---|---|---|---|---|
| 95194 | Our Man in Theramore | 53 | 48 | 1,300 | 0 | lead-in (outside) |
| 95196 | Watch Yer Back | 53 | 48 | 1,300 | 0 | lead-in (outside) |
| 95198 | The Return of the King? | 53 | 48 | 1,300 | 0 | lead-in (outside) |
| 95262 | The Secret Prison | 53 | 48 | 6,550 | 1g 39s 19c | normal |
| 96381 | A Bit of Wet Work | 53 | 48 | 5,250 | 80s | normal (kills + one named head) |
| 96335 | The Man in the Iron Chains | 53 | 48 | 1,300 | 0 | normal, one kill |
| 95263 | Somber News | 53 | 48 | 1,300 | 0 | normal (report back) |
| 96337 | More Valuable Than Gold | 53 | 48 | 5,250 | 0 | normal (Westfall trunk) |
| 96377 | State Secrets | 53 | 48 | 6,550 | 0 | normal (Stormwind) |
| 96772 | The Dragon's Journal | 53 | 46 | 6,550 | 1g 67s 52c | normal, one kill |
| 95264 | Shaw Needs To Know | 53 | 48 | 1,300 | 80s | follow-up (outside, WH category Stormwind) |

**The SI:7 chain** (Wowhead series: 95194, 95196, 95198, 95262, 96335, 95263; DB prerequisites below)
- 95194 Our Man in Theramore: Master Mathias Shaw (npc 332, SI:7, Stormwind 78.3,70.7) > Sully McCleary (npc 260146,
  Theramore Isle, Dustwallow 66.2,45.1). "Seek out the SI:7 agent stationed on Theramore Isle." Not in the guide.
- 95196 Watch Yer Back (pre 95194): Sully 260146 > Sully McCleary (npc 260271, Dustwallow 63.5,42.3).
- 95198 The Return of the King? (pre 95196): Sully 260271 > Sully 260271. Use the SI:7 Disguise Kit (source item
  269000) to eavesdrop on Jaina at the Theramore Mage Tower.
- 95262 The Secret Prison (pre 95198): giver Sully 260271. "Enter Alcaz Prison and learn what became of the King of
  Stormwind." **Ender conflicting**: the quest row and Wowhead give no ender; Sully's NPC row lists 95262 among the
  quests he ends. No objective in the DB.
- 96335 The Man in the Iron Chains (Wowhead series after 95262; no DB prerequisite; no giver or ender in either source;
  Wowhead side blank): "Recover the Alcaz Shackle Key from The Questioner." Item 274029 Ornate Shackle Key from The
  Questioner (256236, rank 1, no level) - 25.67% over all kills (29 Nov tooltip): single named mob, **one kill, then
  abandon**. The DB has two Mason Connery NPCs (264770, 264845) with no quest links; by the chain (Mason's Note) he is
  presumably the prisoner - unverified.
- 95263 Somber News (pre 95262): "Return to Sully McCleary in Dustwallow Marsh." Ender Sully 260271; giver missing in
  the quest row and on Wowhead, but Sully's NPC row lists 95263 among his starts (conflict).
- 95264 Shaw Needs To Know (pre 95263): Sully 260271 > Shaw (Stormwind 78.3,70.7). Rewards (choice): Courier's Clasp
  279833 (neck +10 Int +7 Spi +8 SP) **45.4**; Dustwallow Dirk 279474 (1H dagger 36.47 dps, shield set) 517.4;
  Fatebound Buckler 279831 (shield) 21.6.

**96381 A Bit of Wet Work** (pre 95198; giver/ender Sully 260271): "slay 15 Strashasz Soldiers, 8 Strashaz
Enchantresses, and bring the head of Tidemistress Ca'zass". The DB row has no structured objectives; the NPCs exist:
Strashaz Soldier 255995, Strashaz Enchantress 255373, Tidemistress Ca'zass 255997 (all rank 1, no level). Head: item
273883 Ca'zass's Head, dropper 255997 - **rate pending** (single named boss, one kill expected). Rewards (choice):
Marshdweller's Pants 279826 (cloth legs +13 Sta +8 Int +10 Spi +11 SP) **56.5**; Naga Scale Spaulders 279829 (mail
shoulder +14 Sta +3 Spi) 7.5; Theramore Defender's Gauntlets 279825 (plate, cannot wear).

**96337 More Valuable Than Gold** (pre 96335; source item 274077 Mason's Note, no source in the DB; Wowhead side blank,
start blank): "Use the note provided by Mason Connery to find his hidden treasure." Ender Connery's Trunk (obj 611086,
Westfall z40 43.4,67.9). Reward 274041 Document Box (quest item for State Secrets).

**96377 State Secrets** (Alliance version; exclusive with 96376 Horde and 96379 neutral): giver/ender Renzik "The
Shiv" (npc 6946, Stormwind 78.3,71.1). Objective item 274041 Document Box (from 96337). Reward: Fractured Insignia
279450 (combine 6 Operative Insignias; not gear, 0). If 96337 never opens, 96377 cannot be finished.

**96772 The Dragon's Journal** (no prerequisite): giver/ender Archmage Lan'dalock (npc 20735, the Dalaran crater,
Alterac Mountains 15.3,73.9 - the guide already visits him for The Witch Doctor's Head 96770 in chapter 52). Item 276890
Zarla's Journal from Blazeroar (255702, rank 1, no level) - 15.75% over all kills: **one kill, then abandon**. No item
reward.

## b. Quests out

| id | title | reason (field value) |
|---|---|---|
| 95309 | No Orc Left Behind | Horde: WH side 2, DB races 8589934770 |
| 95454 | The Honor of the Kor'kron | Horde: WH side 2, DB races 8589934770 |
| 96369 | Bad News for Folkar | Horde: WH side 2, DB races 8589934770 |
| 95483 | Thrall Needs to Know | Horde: WH side 2, DB races 8589934770 (ender Thrall) |
| 96332 | A Little Payback | Horde twin of 96381: WH side 2 |
| 96334 | Blood Red Bandanas | Horde: WH side 2 (ender Eitrigg, Orgrimmar) |
| 96376 | State Secrets | Horde version: WH side 2, giver Nazgrel (Orgrimmar) |
| 96379 | State Secrets | neutral version (Rix Xizzix, Booty Bay 28.5,75.8; WH side 3): DB exclusiveTo [96376, 96377] - one or the other; same 6,550 XP. 96377 (Stormwind) is counted; 96379 only if the route is in Booty Bay instead |
| 8970 | I See Alcaz Island In Your Future... | not a dungeon quest (Dustwallow, req 58, WH type 1 group) |

## c. One visit?
**One visit if 95262 is completed inside and 96335 / 95263 are offered there** (Wowhead lists no ender for 95262 and
no giver for 96335 or 95263, which reads as "inside"). **QuestieDB's Sully row says the opposite for 95262/95263** (he
ends 95262 and starts 95263). If 96335 only opens after 95262 is handed in to Sully, the key quest needs **a second
visit, "only if the chain opened"** - and 96337 / 96377 (11,800 XP) hang on it. Settle this in game or on the Wowhead
quest pages before the chapter is written. A failed key or journal drop never sends him back.

## d. Levels
Inside: **no levels in the data** (all rank 1, levels None): The Questioner, Overseer Wrex, Katerina the Cleaner,
Blazeroar, Tidemistress Ca'zass, Zarla Ober, Commander Folkar (Horde NPC), trash Alcaz Chaplain / Jailer, Defias
Truthfinder / Mercenary / Bounty Hunter, Renegade Conjurer, Strashaz Soldier / Enchantress. Quest level 53 everywhere,
reward item level 55. **Run level: about 52-53 by the quest level (unverified)**. Lowest level at which every pickup can
be accepted: **48** (96772 at 46).

## e. Places
Before: Stormwind z1519 (Shaw 78.3,70.7), Dustwallow Marsh z15 (Theramore 66.2,45.1 and Sully 63.5,42.3, the Mage
Tower), Alterac Mountains z36 (Lan'dalock 15.3,73.9). Instance: Alcaz Island, Dustwallow z15 (entrance not in the
data). After: Dustwallow z15 (Sully: 95262?, 95263, 96381), Westfall z40 (Connery's Trunk 43.4,67.9), Stormwind z1519
(Renzik 78.3,71.1 for 96377; Shaw for 95264), Alterac Mountains z36 (Lan'dalock, 96772).

## f. Totals
- Required (normal + one-kill, dungeon category): 95262 6,550 + 96381 5,250 + 96335 1,300 + 95263 1,300 + 96337 5,250 +
  96377 6,550 + 96772 6,550 = **32,750 XP** (of which 13,100 hangs on the Questioner's key: 96335, 96337, 96377).
- Grind/luck: **0**.
- Lead-ins outside: 95194 + 95196 + 95198 = **3,900 XP**. Follow-up 95264: 1,300 XP + 80s (Courier's Clasp).

## Gear summary
Best for him: Marshdweller's Pants 56.5 (96381) and Courier's Clasp 45.4 (95264). Nothing for the 2H slot.

## g. In-game test list
1. Where 95262 ends, who gives 96335 and 95263 (inside, or Sully as the DB NPC row says).
2. Where the Alcaz Prison entrance is and whether the way in passes the 59-61 elite Strashaz naga of Alcaz Island.
3. Mob and boss levels inside (none in the data).
4. Who gives the Mason's Note (274077) and when; whether Renzik offers 96377 before the Document Box is in the bags.
5. Ca'zass's Head 273883 drop chance (rate pending); the key (25.67%) and the journal (15.75%) are all-kills figures.
