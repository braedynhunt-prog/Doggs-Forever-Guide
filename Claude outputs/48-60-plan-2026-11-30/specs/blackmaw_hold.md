# Spec: Blackmaw Hold (new to Forever) - research for round 3 (48-60)

Researched 30 Nov 2026. Sources: QuestieDB Forever 1.1.7, Wowhead Forever rows pulled 30 Nov (`data/zone_16554.json`,
`zone_16.json`, `zone_1657.json`, `zone_36.json`, `zone_361.json`), `data/wowhead_quest_links.json`,
`weights/tooltips/2026-11-30.json` (single-dropper drop chances). QuestieDB zoneOrSort 16554. **No NPC inside has a
level or a spawn in the DB**; the entrance is not in the data. The outdoor Blackmaw elites (Thrall, Berserker 55-57;
Headhunter 55-57; Champion 57) and Legashi Slayers (55-57 elite) stand in Azshara z16 at x34-43 y23-42; Blackmaw
Headhunter and Champion also have one spawn each in Ashenvale z331 (94.5,47.6 / 93.2,46.8). Where the instance door
is, the data does not say.

Gear scores: `profiles.PROFILES['enh'].weights(40)[0]`; **no level-50 band exists yet**. Mail wearable.

## a. Quests in (Alliance Dwarf Shaman)

| id | title | qlvl | req | XP | money | label |
|---|---|---|---|---|---|---|
| 92069 | Claws That Rend, Tusks that Gore | 58 | 45 | 6,200 | 0 | normal, two one-kills |
| 92344 | Get to the Roots of It | 55 | 45 | 5,650 | 1g 34s 19c | normal (ground objects) |
| 92065 | Blackmaw Reclamation | 60 | 47 | 6,600 | 0 | normal, one kill |
| 92066 | The Twin Bears | 55 | 47 | 5,650 | 0 | normal (ground objects) |
| 97173 | Blackmaw Magic | 59 | 52 | 6,400 | 2g 27s 13c | normal, one kill |
| 97327 | Blackmaw Pouches | 60 | 55 | 6,600 | 2g 43s | grind/luck provisional (rate pending) |
| 92070 | A Lost Memento | 55 | 47 | 5,650 | 0 | grind/luck provisional (starter item, rate pending) |
| 92345 | Beneath Nordrassil | 55 | 45 | 560 | 0 | lead-in (outside) |

- **92069 Claws That Rend, Tusks that Gore** (WH side 3): giver/ender Ogtinc (npc 8405, Azshara 42.4,42.6). Claws of
  the Great Bear 249697 from Withermaw (247195) 24.31% over all kills, Tusks of the Unbroken 249696 from Bonesnout the
  Unbroken (247198) 27.29%: single bosses, **one kill each, then abandon**. Rewards (choice): **Wild Malleus 260215
  (2H mace 46.47 dps, 3.40 speed, +13 Str +11 Agi +12 Sta +8 Spi) 709.0** - the best weapon in all four dungeons; Staff
  of Wild Beasts 260214 (2H staff 34.6 dps +19 Spi +52 SP) 635.9; Great Bear Claw 260213 (1H fist, shield set) 522.1.
- **92344 Get to the Roots of It** (Alliance; Horde twin 92343 out): giver/ender Mathrengyl Bearwalker (npc 4217,
  Cenarion Enclave, Darnassus 35.4,8.4). Prerequisite 92345 or 92346 (Horde). 10 Nordrassil Root Cap 250773 from the
  ground object 571511 (no spawns in the DB): normal. No item reward.
  - Lead-in 92345 Beneath Nordrassil (WH side 1, 560 XP; exclusive with Horde 92346): Commander Truesong (npc 239822,
    Talrendis Point, Azshara 11.8,78.4) > Mathrengyl Bearwalker (Darnassus). Truesong is already a guide NPC (chapter
    55, Talrendis Point); 92345 is not in the guide.
- **92065 Blackmaw Reclamation** (WH side 3): giver/ender Gatekeeper Rageroar (npc 236573, Ursolan, Azshara 42.3,20.1;
  the guide's chapter 55 has him at 42.4,20.9). Head of Varrox Bleakhoof 249692 from Varrox Bleakhoof (247234) 4.48%
  over all kills: **one kill, then abandon** (an all-kills figure; quest-only drops read low). Rewards (choice):
  **Engraved Band 260219 (ring +14 Str +10 Spi) 53.0**; Eagle's Head Signet 260217 (ring +14 Agi +8 Int +7 Spi; the
  scorer mis-reads it as Head from the name, the tooltip says Finger) 42.8; Malefactor's End 260218 (ring) 16.7;
  Ouroboros Ring 260216 14.0.
- **92066 The Twin Bears** (WH side 3): giver/ender Lorekeeper Nok (npc 249853, Ursolan 41.3,20.1). Totem of Ursoc
  249694 (obj 570890) and Totem of Ursol 249693 (obj 570888), ground objects inside: normal. Rewards (choice): Wisdom
  of Ursol 279892 (cloak +10 Int +5 SP) **21.9**; Guidance of Ursoc 279891 (cloak +10 Str +4 Sta) 20.0.
- **97173 Blackmaw Magic** (Alliance; Horde twin 97198 out): giver/ender Archmage Timear (npc 31439, Dalaran crater,
  Alterac Mountains 15.4,74.1). Blackmaw Ritual Totem 276893 from Elder Shaman Bloodmane (247209) 28.49% over all
  kills: **one kill, then abandon**. No item reward.
- **97327 Blackmaw Pouches** (WH side 3; req 55): giver/ender Ekkal (npc 235903, Ruins of Eldarath, Azshara 42.0,38.9;
  already a guide NPC, chapter 55). 5 Blackmaw Pouch 273050 from 34 droppers: every boss and trash type inside and
  also the **outdoor** Azshara elites (Blackmaw Thrall 250023 / 280423, Berserker 247237, Headhunter, Champion, Legashi
  Slayer 255347 / 280426, Legashi Satyr 272307 55, Swarming Imp 255247). **Rate pending** (item 273050); labelled
  grind/luck until the rate is known (multi-mob collection). No item reward. 96246 (same title, prerequisite 97327, WH
  xp null) is its repeatable follow-up: out.
- **92070 A Lost Memento** (WH side 3): starts from the item Feathered Charm Necklace 249698, dropped by Impaan the
  Imprisoner 247206, Varrox Bleakhoof 247234 and Legashi trash (Subjugator, Summoner, Felfire Imp, Ritualist,
  Plaguebringer, Swarming Imp, Legashi Slayer, Legashi Satyr - the last three also outdoors). Ender Unele (npc 249855,
  Ursolan 43.2,18.1). **Rate pending** (item 249698); grind/luck until known. Reward: Nama's Cherished Necklace 279893
  (neck +9 Sta, +12 AP, +19 AP vs humanoids) 31.0 counting the humanoid AP, 12.0 without.

**Ursolan caveat (from the guide, 55:88):** the Ursolan givers have no faction in the DB (npc row [12] empty for
Rageroar, Nok, Unele) and chapter 55 treats their quests as "only if they offer them to Alliance". The three Blackmaw
Hold quests from Ursolan (92065, 92066, 92070) are side 3 on Wowhead, which is better evidence than the open-world
Ursolan quests had - still a test item.

## b. Quests out

| id | title | reason (field value) |
|---|---|---|
| 92343 | Get to the Roots of It | Horde: WH side 2, DB races 8589934770 (Nara Wildmane, Thunder Bluff) |
| 97198 | Blackmaw Magic | Horde: WH side 2, DB races 8589934770 (Muln Earthfury) |
| 96246 | Blackmaw Pouches | repeat of 97327: prerequisite 97327, WH xp null |
| 92067 | Feeding Time! | WH xp null, side null; no giver or ender in QuestieDB or Wowhead links; reward a container (Regurgitated Seed Pod 249900). Placeholder or in-instance event - test item |
| 99187 | The Reliquary of Tyr | Horde paladin: DB races 8589934770, class 2 |
| 96088 | In Demand - Titan Relics | req 60, WH xp null (wants the Mark of Xavius from Varrox Bleakhoof among others) |

**86814 Blackmaw Counter-Offensive / 87346 Chieftain Bloodmaw (named in the brief):** neither is a prerequisite of any
Blackmaw Hold quest in the DB, and Wowhead files both under Azshara (category 16), not the dungeon. 86814 (qlvl 55, req
47, 7,050 XP + 40s, WH type 1 group, side 3): plant the Timbermaw War Banner at the Legashi Stronghold, kill Prince
Halanox (235892, 55 elite, Azshara 66.2,19.0) - the quest row says giver Gorn One Eye (Timbermaw Hold, Felwood 65.2,2.7)
and ender Rageroar, but the NPC rows say the reverse (Rageroar starts 86814, Gorn ends it). 87346 (5,650 XP + 1g 34s
19c, WH side blank): Gorn One Eye > Gorn, Bloodmaw's Basher from Chieftain Bloodmaw (9462, 56, Felwood 62.8,7.7). They
are open-world quests for the route planner, not Blackmaw Hold lead-ins.

## c. One visit?
**Yes, at 55**: every quest can be taken by 55 and none needs a second entry. At 52-54 Blackmaw Pouches (req 55) is not
yet open; the pouches also drop from the outdoor elites near Ursolan / the Ruins of Eldarath, so it can be finished
outside the instance later rather than with a second run.

## d. Levels
Inside: **no levels in the data** - bosses Withermaw, Bonesnout the Unbroken, Impaan the Imprisoner, Elder Shaman
Bloodmane, Varrox Bleakhoof, Blackmaw Behemoth (rank 1); rare elites Moontouched Wanderer, Mopes, Tunnelweb Matriarch,
Gortek the Apprentice, Sabella No-Eyes (rank 2; some may be outdoor); trash Unbound Spirit, Legashi Subjugator /
Summoner / Ritualist / Plaguebringer, Felfire Imp, Depraved Owlbeast, Bloated Grizzly, Blackmaw Spearfisher / Shaman /
Druid, Bloodstarved Frenzy, Festering Swarmer, Blackmaw Devotee. Outdoor kin 55-57 elite. Quest levels 55-60, reward
item levels 57-62. **Run level: about 56-57 (by the outdoor kin and the quest levels; unverified)**. Lowest level for
every pickup: **55** (97327); 52 without it (97173); 47 for the Ursolan quests; 45 for 92069 / 92344.

## e. Places
Before: Azshara z16 (Talrendis Point 11.8,78.4 for 92345; Ogtinc 42.4,42.6; Ekkal 42.0,38.9; Ursolan: Rageroar
42.3,20.1, Nok 41.3,20.1), Darnassus z1657 (Mathrengyl 35.4,8.4 - 92345 ends there and 92344 starts there), Alterac
Mountains z36 (Timear 15.4,74.1). Instance: entrance not in the data (Azshara by the outdoor kin; one Ashenvale z331
spawn pair at the Azshara border). After: Azshara z16 (Ogtinc, Ekkal, Rageroar, Nok, Unele 43.2,18.1), Darnassus z1657
(92344), Alterac Mountains z36 (97173).

## f. Totals
- Required (normal + one-kill): 92069 6,200 + 92344 5,650 + 92065 6,600 + 92066 5,650 + 97173 6,400 = **30,500 XP**.
- Grind/luck (provisional, rates pending): 97327 6,600 + 92070 5,650 = **12,250 XP**.
- Lead-in outside: 92345 **560 XP**.

## Gear summary
Wild Malleus 709.0 (92069) is the pick of the round so far: it beats Rageroar's Best Club 631.7 and Bigger Rock on
Bigger Stick 604.5 (guide 55:92) and Da Voodoo's Wildstaff 622.3. Engraved Band 53.0 (92065), Wisdom of Ursol 21.9
(92066), Nama's Cherished Necklace 31.0 / 12.0 (92070).

## g. In-game test list
1. Where the Blackmaw Hold entrance is (Azshara or the Ashenvale border).
2. Do Rageroar, Nok and Unele offer their dungeon quests to Alliance (WH side 3; no NPC faction in the DB)?
3. Mob and boss levels inside (none in the data).
4. Rates: Blackmaw Pouch 273050 and Feathered Charm Necklace 249698 (pending); do pouches drop from the outdoor elites?
5. What Feeding Time! (92067) is.
