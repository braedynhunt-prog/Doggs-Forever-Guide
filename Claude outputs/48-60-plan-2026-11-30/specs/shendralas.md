# Chapter spec: 47b Shen'dralas (between 47 Feralas I and 48 The Hinterlands)

Research subagent, 30 Nov 2026. Read-only; nothing in the repo was changed. This is a spec, not the chapter.

## 0. Data used (all read 30 Nov 2026)

- tooling/qdb/{quest,npc,object,item}.json - QuestieDB Forever 1.1.7 (zone keys: 16651 Shen'dralas, 405 Desolace, 357 Feralas).
- data/zone_16651.json, data/zone_405.json - Wowhead Forever quest rows, `_browser` 2026-11-30 (xp, money, side, level, reqlevel, itemchoices).
- weights/tooltips/2026-11-30.json - item tooltips (Collar 50.21%, Depleted Crystal Heart 19.79%, reward items).
- tooling/client/1.60.1.71139/TaxiNodes.csv + TaxiPath.csv - flight nodes and connections. No UiMap/AreaTable table is pinned.
- Guidelime/Data/MapDB.lua in the `_forever_` AddOns folder: map 2652 = "Shen'dralas" (name only, no size).
- tooling/route_xp.py run on a scratch copy of docs/40-50-route-2026-11-12.txt with 47b inserted (file: scratch `route_with_47b.txt`; output `route_out.txt`). Read-only script.

Scale used for Desolace ride lengths (calibrated today from two flight masters in qdb + TaxiNodes world positions: Baritanas 64.66,10.54 = world 139,1326; Thalon 21.6,74.13 = world -1768,3264): **1 Desolace x-unit = 45.0 yd, 1 y-unit = 30.0 yd**. A 60% mount runs about 11 yd/s (Classic figure). **The Shen'dralas map's size is not in any table we hold**, so distances inside it are given in Shen'dralas map units only.

## 1. Travel in and out, hearth

### Where Shen'dralas joins the open world (evidence)

- **North end, from Desolace's Valley of Bones (south of Magram Village).** Orgrul 253136 is the only NPC with a spawn in both maps: `405: 65.4,84.23` and `16651: 35.71,12.66` (one row in each, the pattern of a point that lies on both maps). His quest texts: "locate Orgrul near the Valley of Bones south of Magram Village" (92841), "report back to Orgrul near the northern entrance to Valley of Bones" (93188). The Valley Bone objects (581734/37/38/39, ~250 spawns) all lie at Shen'dralas x26-36 y12-31, so Orgrul (35.7,12.7) stands at the valley's north end. A second hint: the Magram Necromancer 253272 (a Shen'dralas mob, 134 spawns there) has one Desolace spawn off Magram Village at 66.13,84.3, 0.7 units from Orgrul's Desolace point. Desolace's own Valley of Bones mobs (Undead Ravager 11561, 37-38, x58-66 y81-91; Nascent Undead Ravager 253360, 40-41, x67-68 y81-85) sit around the same point. Chapter 33 already took him there (33:82-83, Undead Ravagers at 63.3,88.6 and the Ghost Magnets at 63.7,91.9; 33:81 calls that area "the Valley of Spears").
  => The way in is at about **Desolace 65.4,84.2 = Shen'dralas 35.7,12.7**. That it is a walkable pass is inferred, **unverified**.
- **A possible west side (Gelkis side).** Nerlokh 253177 stands at Shen'dralas 20.9,22.7; texts: "locate Nerlokh near the Valley of Bones far east of Gelkis Village" (93034), "return to Nerlokh at the southern entrance to Valley of Bones" (93035), "at the entrance of Valley of Bones" (93037, 93122). He has no Desolace spawn. Whether a second way in opens near him is **not in the data**; the chapter must not route through it.
- **Feralas side:** nothing. No NPC or object has spawns in both 357 and 16651 (only zone-wide generic objects: Fishing Rack, Toxin Study, Bruiseweed, Grave Moss). No quest text names Feralas; the texts place the hub "in the Desolace". No flight point: TaxiNodes has nothing between Nijel's Point, Shadowprey (Horde), Thalanaar, Camp Mojache and Feathermoon.

### Way in - compared

(a) **Flight Thalanaar -> Nijel's Point, ride south (recommended).** No direct Thalanaar - Nijel's Point path in TaxiPath; the game routes it through Feathermoon (31->41 630c + 41->37 730c, ~9,060 yd of straight legs) or Theramore (31->32 730c + 32->37 530c, ~10,860 yd). Which one it picks is unverified; both use known nodes (Thalanaar 47:12, Feathermoon 47:19, Nijel's Point 33:16 - chapter 33 is on the chain). Then the ride Nijel's Point 64.7,10.5 -> valley mouth 65.4,84.2: 2,210 yd straight (~3.5 min at 60%), more on the road chapters 33/54 use (south past Kormek's Hut 62.3,39.0, then down the east side). Magram Village (Guardians 39-41 at x65-68 y75-83, centaurs 32-38) lies just north of the valley mouth: pass it on its west side.
(b) **On the ground through Feralas** - rejected: no Feralas-side entrance in the data; the leg from Thalanaar would cross Camp Mojache's ground (Horde, level-55 guards, 47:13) and the Classic Feralas-Desolace road, all unverified.

### Way out
Hearth (or Astral Recall) to Nijel's Point, fly Nijel's Point -> Theramore (direct path 37->32, 530c). Chapter 48 then starts at Baritanas Skyriver instead of Thyssiana; from Theramore on 48 is unchanged.

### Hearth - cheapest overall
- Adarien 252691: subName "Innkeeper", friendly AH, 42.4,69.7, npc flags 128 (vendor only; Classic-style innkeepers carry 135). Berdun Cliffbrew 240482 (55:28) has the same 128 and the guide binds there (also unverified). So a Shen'dralas bind is **possible but unverified**.
- **Recommendation: bind at Nijel's Point on arrival** (Innkeeper Lyshaerya 11103, 66.27,6.55, flags 135, 4 units from the flight master; the bind is the one 33:19 already uses). At the end of the chapter the hearth saves the whole ride out (temple -> valley mouth, ~60 Shen'dralas units, plus 2,210+ yd of Desolace road). Nothing between 47 and 48:23 uses the Feathermoon bind (grep: 47:41 is the last [H] before 48:40, and 48 binds Aerie Peak at 48:23 before it hearths), so losing it costs nothing. Hearth cooldown: 47:41 is the last use, and the Shen'dralas chapter is long; Astral Recall is the fallback (48:40 already offers it).
- A Shen'dralas bind would only help the Gelkis leg (section 3C) and costs a ~47-unit detour to the inn before it; not worth it.

## 2. Level check (rule 14)

"This chapter wants level 43." Every pickup requires 35 (quest row [3] = 35 for all 12). The mobs set the level: Decrepit Pylon Protectors 42-43 (around both pylons), Magram Necromancers 42-43 (Valley of Bones), Bristleback quilboar 42-43 round the eastern pylon (reaction unknown), the garden plants 41-42, Prowlers 41-43, Bears and Blind Screechers 41-42, the Desolace shard guardians 39-41. Arrival 43.4-43.8. route_xp (share 0.65): enters 43.4, leaves 43.7; chapter 48 then enters at 43.7 instead of 43.4. Under 43: nothing waits for a level; take the pylon area slowly and leave the eastern pylon's quilboar alone.

Elites on or near the path (QuestieDB npc row [5] = 1; the Wowhead NPC pages were not read - rank **unverified** per rule 13):
- Corpsefeeder 253394, 45 elite, 105 spawns x34-73 y16-45 (the whole north half: the pylons, Mordent, the valley).
- Magram Necrokhan 253274, 45 elite, 53 spawns x30-51 y22-46 (round the western pylon 43.7,34.3 and Mordent 35.2,46.6).
- Nascent Pylon Protector 276401, 43 elite, 47 spawns x33-64 y35-88 (middle of the map and round the temple).
- Outcast Necrokhan 253275, 45 elite, 76 spawns x27-50 y62-89 (Outcast ground west of the temple; Vindael is at x42).
- Kog'thug the Brave 253527, 43 elite, 72.7,31.2, with Bristleback Bodyguards 263718 (42-43, x66-73 y31-37): 8 units south of the eastern pylon.
- Quolga the Wise 255678, 42-43 elite, 58.1,14.8.
- Not elite but worth a line: Orgrul 253136, 45, Horde-friendly ("H"), standing in the valley mouth at 35.7,12.7 - probably attacks you (unverified). Hagiak 253851, 45, 59.3,53.9.
- Town guards: Pylon Protector 252695 (61 elite, 11 in the temple x46-49 y70-81) and Shen'dralas Protector 255759 (60 elite, x41-53 y52-85) have no faction in qdb; presumed friendly (unverified).

## 3. Step order

XP and money from data/zone_16651.json; NPC and object positions from qdb (zone 16651 unless marked Desolace). Distances in Shen'dralas units ("u").

### Head
- [N 43-44 Shen'dralas], [D ...], [GA Alliance], level-check [OC] (section 2), intro [OC]: start at Thyssiana in Thalanaar after chapter 47, hearth = Feathermoon -> binds Nijel's Point here. 12 quests, 26,890 XP, 30s quest money. Sources [OC]: givers, hand-ins, objects and mobs from the DB; the map join, the Desolace road, the pylon power-up, the Ancient Mana Crystals and the sword ritual are not in it.
- Carried in [OC]: Rhapsody's Kalimdor Kocktail 1452 (to 48), Screecher Spirits 3520 (to 51), All's Well That Ends Well 95327 (to 48), Consolation Prize 95472 if offered (to 48): nothing of them is done here.

### A. In
1. At [TAR4319 Thyssiana], Fly to [F Nijel's Point] [G89.5,45.9 Feralas] (two legs, the game routes it; unverified which).
2. At [TAR11103 Innkeeper Lyshaerya], bind [S Nijel's Point] [G66.3,6.5 Desolace] (Feathermoon's bind from chapter 47 ends here; chapter 48 binds Aerie Peak).
3. Ride south on the chapter-33 road past Kormek's Hut, then down the east side, west of Magram Village, to the Valley of Bones [G65.4,84.2 Desolace] (2,210 yd straight; road unverified). Undead Ravagers 37-38 / Nascent Undead Ravagers 40-41 in the valley.
4. Into Shen'dralas at the north end of the valley [G35.7,12.7 Shen'dralas]. Orgrul (45, Horde) stands here - keep clear. Magram Necromancers 42-43 are thick here (20 spawns x31-36 y5-16).
   - Slot for the optional Tattered Journal line (see section 5) goes here.

### B. Loop 1 - the pylons (entry -> 23 u -> 32 u -> 45 u)
5. At the Shen'dralar Pylon (object 577959), [QA92914 Strange Pylons] (3,600 XP + 30s) [G43.7,34.3 Shen'dralas]. Decrepit Pylon Protectors (252711, 42-43, 30 spawns x40-78 y21-39) round both pylons; Necrokhan and Corpsefeeder elites (section 2).
   - The quest has two starter objects (577959 here, 577960 at the eastern pylon) and an exploration trigger "Eastern pylon found" at 72.76,23.11. Start at the western one; whether starting at the eastern one completes it at once is unverified.
6. Ride east to the eastern pylon [QC92914] [G72.8,23.1 Shen'dralas]. Bristleback Retreat: Nomads, Skullcrushers, Snortsnouts, Thornweavers (42-43, ~227 spawns x53-77 y12-46; hostile or not is not in the data), Frightened Bristleback Children x67-73 y21-27, Kog'thug (43 elite) 8 u south.
7. At [TAR253471 Mordent Evenshade], [QT92914] (3,600 XP + 30s) [QA96010 Fragments of the Pylons] (2,450 XP: one Pylon Fragment at the Magram village, one Pylon Shard at the Gelkis village, both in Desolace) [G35.2,46.6 Shen'dralas]. Mordent is 60 "elite" but friendly (AH). Evenshade's Journal (object 613713) lies beside him, no quest.

### C. Desolace leg - the shards (objects only spawn in Desolace)
8. Back north out of the valley [G35.7,12.7 Shen'dralas] (34 u).
9. Loot the Pylon Shard object 607122 at Magram Village for the [CI255656,1 Pylon Fragment] [QC96010] [G68.1,78.9 Desolace] (~200 yd from the valley mouth). Guarded: Magram Guardian 255560 (39-41, normal) 0.1 from it, 45 of them at x65-68 y75-83; Magram Stormers/Maulers/Windchasers 33-36 round it; Khan Jehn 5601 (37-42) 2.6 away.
10. Ride west to Gelkis Village (~1,450 yd, ~2 min): loot the Pylon Shard object 607123 for the [CI255657,1 Pylon Shard] [QC96010] [G36.2,85.6 Desolace]. Guarded: Gelkis Guardian 255561 (39-41) 0.2 from it, 17 at x34.6-36 y82-88; Gelkis Stampers/Outrunners/Windchasers 32-34. Uthek the Wise (36.2,79.3) is a Gelkis quest NPC, nothing for us.
11. Ride back east to the Valley of Bones and in (~1,315 yd + 34 u) [G35.7,12.7 Shen'dralas].
12. At [TAR253471 Mordent Evenshade], [QT96010] (2,450 XP) [QA96018 Powering the Pylons] (3,600 XP; he gives a Pile of Pylon Parts, item 271882) [G35.2,46.6 Shen'dralas].

### D. Loop 2 - powering the pylons (Mordent -> 33 u -> rifts -> 44 u -> 32 u -> 45 u)
13. South to the temple: take the Mana Sieve (object 584729) [CI255662,1 Mana Sieve] [G46.0,78.1 Shen'dralas].
14. Collect Ancient Mana Crystals with the sieve. **Not in the data**: QuestieDB 96018 has no objectives, no "Ancient Mana Crystal" item exists (only Coalesced Mana Crystal 255667, no source). Likely target: Unstable Mana Rift 264149 (level 40, friendly-flagged, 80 spawns x33.6-71.9 y32.5-87.8) - unverified. Write it as a text step with a [G] in the rift spread (e.g. 45,55) and no hold tag, or hold the whole thing on the last pylon step's [QC96018].
15. Empower the western pylon [G43.7,34.3 Shen'dralas] (qdb has a kill-credit NPC 263435 "[DNT] Kill Credit: Western pylon repaired").
16. Empower the eastern pylon [QC96018] [G73.3,23.1 Shen'dralas] (kill credit 263436 "Eastern pylon repaired"). How the power-up is applied (the Pile of Pylon Parts? the sieve?) is unverified.
17. At [TAR253471 Mordent Evenshade], [QT96018] (3,600 XP) [QA93016 A Brief History Lesson] (360 XP) [G35.2,46.6 Shen'dralas].
18. At [TAR253471 Mordent Evenshade], [QT93016] (360 XP: speak with him) [QA93394 Meeting the Magister] (360 XP) [G35.2,46.6 Shen'dralas]. (93016 starts and ends at Mordent; two lines keep check_guide simple.)

### E. The temple
19. Ride south to the temple (~31 u); at [TAR254656 Magister Kirandis], [QT93394] (360 XP) [G47.4,76.5 Shen'dralas].
20. At [TAR254578 Mithera], [QA93341 Forlorn Gardens] (1,800 XP: examine the pedestal in the Forlorn Gardens) [G53.3,76.0 Shen'dralas].
21. At [TAR254717 Vindael] (Blacksmith), [QA93450 Phantasmal Problems] (860 XP) [G42.0,79.0 Shen'dralas]. The Unfinished Masterwork Sword (object 613223) lies beside him at 42.1,78.8.
22. [O] At [TAR255486 Historian Biraxas], [QA99257 A Heart of Crystal] (3,600 XP) [G46.0,78.2 Shen'dralas] - carried to chapter 54 (see section 5).
23. Phantasmal Problems: "usher [the sword] into the spirit realm" and bring back the Phantasmal Blade (item 258735, the objective). **How is not in the data** (no object, NPC or spell linked). Hold with [CI258735,1 Phantasmal Blade] or [QC93450]; position = the sword at 42.1,78.8.
24. At [TAR254717 Vindael], [QT93450] (860 XP) [QA93546 Spectral Iron Ore] (2,550 XP: 10 ore with Vindael's Spectral Pickaxe 259229) [G42.0,79.0 Shen'dralas].
    - 93451: see section 6. Suggested [OC] beside this line: "If Vindael offers Phantasmal Problems a second time, take it and do it the same way (Wowhead lists a second quest 93451; it is not in the DB, unverified)". Do not tag 93451.

### F. Gardens trip 1 - ore and the pedestal (temple -> ~24 u east)
25. Mine 10 Spectral Iron Ore [CI259226,10] [QC93546] from the Spectral Iron Deposits on the way east: object 613764 (26 spawns x39.9-55.3 y63.9-86.5, round the temple) and 613761 (37 spawns x28.6-72.5 y35-90.4) [G52,72 Shen'dralas]. Stay east of x48: west of the temple is Outcast ground (Outcast Necrokhan 45 elite, Scouts/Marauders 41-43).
26. Examine the pedestal in the Forlorn Gardens [QC93341] [G70.3,79.7 Shen'dralas] (trigger "Pedestal examined" 70.29,79.74). Garden plants 41-42 all round (x58-74 y57-82).
27. Back to [TAR254578 Mithera] (17 u), [QT93341] (1,800 XP) [QA93362 What They've Done to My Peonies] (3,600 XP) [QA93594 Word of the Woods] (360 XP: find Woodwyrd) [G53.3,76.0 Shen'dralas].
28. At [TAR254717 Vindael] (11 u), [QT93546] (2,550 XP) [QA96060 Tempered Expectations] (3,450 XP: kill 8 wildlife with the Phantasmal Blade, item 271992) [G42.0,79.0 Shen'dralas].

### G. Gardens trip 2 - plants, Woodwyrd, wildlife
29. Kill Rowdy Rose 254566, Terrible Tulip 254567 and Malevolent Marigold 254572 (all 41-42, normal) in the Forlorn Gardens [QC93362] [G66,72 Shen'dralas]. Spawns: Rose 59 x58.5-74.1 y64.8-82.1; Tulip 56 x58.5-73.9 y66.6-81.6; Marigold 37 x63.0-69.4 y57.3-75.0. **The counts are not in qdb** (objective rows carry no number) - in-game.
30. At [TAR254674 Woodwyrd] (60 elite, friendly AH) in the gardens, [QT93594] (360 XP) [QA93404 Rot and Regret] (5,700 XP at the hand-in in chapter 54, requires 35: a Vial of Earth Song Water from Maraudon) [G69.7,71.8 Shen'dralas].
31. On the way back west, use the Phantasmal Blade on 8 wildlife [QC96060]: Prowlers 255207 first (41-43, 54 spawns x28.9-59.2 y43.1-83.9), then Bears 263681 (41-42, x30-65 y45-86) and Blind Screechers 255174 (41-42, x30-66 y35-87). Which mobs count as "wildlife" is **not in the data**. Whether the blade is a Use item ([UI271992]) is unverified.
32. Prowlers drop the Partially Digested Collar (50.21%, tooltip 30 Nov): "Kill [TAR255207 Prowler] until the Partially Digested Collar drops (~50% - budget ~2 kills); right-click it [QA93568 Partially Digested Collar] (3,900 XP)". The 8 blade kills cover the budget.
33. At [TAR254578 Mithera], [QT93362] (3,600 XP) [G53.3,76.0 Shen'dralas].
34. At [TAR254717 Vindael], [QT96060] (3,450 XP) [G42.0,79.0 Shen'dralas]. Gear [OC]: choices Phantasmal Shiv 272181 (MH dagger 16.67 dps), Spectral Magister's Commission 272180 (1H sword), Greatsword of Great Pasts 272179 (2H **sword**, 32.50 dps, +14 Str +9 Int). A shaman cannot use swords (Classic; the 2H skills are axes/maces/staves - check SkillRaceClassInfo before writing it): take the Greatsword for the vendor (1g 72s 16c, the best sell).
35. At [TAR255385 Liranne], [QT93568] (3,900 XP) [G47.5,65.6 Shen'dralas] (north edge of town, 11 u from the temple).
36. Hearth to [H Nijel's Point] (or Astral Recall; neither ready: ride north out of the Valley of Bones and up the road, ~60 u + 2,210 yd).
37. Check [OC]: handed in here: 92914, 96010, 96018, 93016, 93394, 93341, 93362, 93594, 93450, 93546, 96060, 93568. Carried out: Rot and Regret 93404 to Woodwyrd in chapter 54; A Heart of Crystal 99257 if taken, to chapter 54; plus the chapter-47 carries. Quest money 30s. Hearth = Nijel's Point. No new flight path.
38. Next [OC]: chapter 48 starts at Baritanas Skyriver, Nijel's Point, with the flight to Theramore. Then [NX 43-44 The Hinterlands].

Required step order (quest ids): 92914, 96010, 96018, 93016, 93394, 93341, 93450, 93546, 93362, 93594, 96060, 93568 (+ 93404 picked up, + [O] 99257 picked up).
**Required XP: 26,890** (3,600 + 2,450 + 3,600 + 360 + 360 + 1,800 + 3,600 + 360 + 860 + 2,550 + 3,450 + 3,900), money 30s - equals the brief. route_xp agrees (12 quests, 26,890, 30s) and lists no prerequisite or zone problem for 47b or for 93404 in 54.

## 4. Out, silent in the chapter (reasons for the build record)

- Gelkis chain (93034 Valley of Bones, 93035, 93037, 93041, 93045, 93058, 93062, 93122, 93125, 93128) and Magram chain (92841, 92844, 92846, 92847, 92873, 92893, 92894, 93066, 93188, 93196): reputation chains (Gelkis/Magram), most side 2 or blank on Wowhead; rule 15 "no Gelkis or Magram reputation grind".
- Hagiak's Long-Term Solutions 93072 and Threat of Starvation 93129 (side 3): their only prerequisite is Bristleback Retreat 93066 (side 2, Horde; pre = 92893+92894, the Magram chain).
- Mana Mania 99258 (4,450 XP, pre 99257): group elites per the brief, no reward (zone row itemchoices empty).
- Corpsefeeder's Carapace 93574 (4,850 XP, side blank, ends at Kog'thug; no starter in qdb): Corpsefeeder is 45 elite; rewards score 38.1 / 15.9 / 12.5 (brief) - no 10-point upgrade.
- Agamaggan's Blood 93604 (Razorfen Downs, ends Kog'thug), Not on Squealing Terms 93606 (to Quolga), Forlorn Necklace 93609 (item-started, to Mithera; prerequisite chain behind 93604 per the brief): out pending Braedyn.
- Passing the Blame 93601: see section 5 - out unless 93604 comes in.
- Tattered Journal 93644: pending its drop rate (section 5).
- Rokren's Going Home 93125 (escort, Gelkis rep text), Checking Things Out 93122: Gelkis chain.

## 5. Chapter 54 and the conditional lines

### Rot and Regret 93404 in chapter 54 (Maraudon)
Data: qdb zone 2100; objectives = item 258296 Vial of Earth Song Water from object 612179 "Earth Song Splash" (**no spawn in qdb**) plus a creature objective naming Woodwyrd 254674 himself (probably the hand-in; odd). Ends at Woodwyrd 69.7,71.8 Shen'dralas. Wowhead: Type Dungeon (81), level 49, requires 35, 5,700 XP, no money; choices Overgrown Cuffs 272186 (leather wrist +7 Agi +7 Sta +14 AP) or Thornplated Cord 272187 (plate - unusable). The Cuffs need a score (score_items on weights/tooltips/2026-11-30.json) before the gear line is written.

Lines that change in 54_Maraudon.lua (current numbering):
- 54:3 [D]: add the vial for Woodwyrd and the ride into Shen'dralas on the way back.
- 54:6: "Five normal quests, 25,900 XP and 1g 40s" -> six, 31,600 XP (+5,700), 1g 40s.
- 54:7 Carried in: add Rot and Regret (93404, Woodwyrd, chapter 47b).
- After 54:31 (the label list): new [OC] "Rot and Regret (93404) - the Vial of Earth Song Water from the Earth Song Splash - normal. 5,700 XP at Woodwyrd in Shen'dralas". Where the Splash is: not in the data; Classic name points at Earth Song Falls (the inner falls) - unverified.
- In the inner-falls block 54:56-66: new step "Fill the Vial of Earth Song Water at the Earth Song Splash [QC93404]" (no [G], as the other inside lines) and "[O]No vial: abandon Rot and Regret [QS93404]" (one run, never a re-run). The [O] line without [G] adds one cosmetic "optional step without [G]" finding; also every later line shifts, so tooling/check_guide_baseline.txt lines 20-24 (54:44, 54:66) must be re-baselined.
- 54:69 "Back to Nijel's Point" text and after 54:71 (the Pariah at 50.4,86.7): ride east to the Valley of Bones (Pariah -> valley mouth 65.4,84.2 is ~680 yd), in at 35.7,12.7 Shen'dralas, to Woodwyrd (~68 u), [QT93404] with the gear call, back out (~68 u), then north on the road to 54:73 (Willow, Kormek's Hut), 54:75, 54:77 as now.
- 54:78 Check line: add 93404.
- Route file: 54's id line gains 93404 and its zones gain 16651.

### Passing the Blame 93601 (390 XP + 6s, Woodwyrd -> Kog'thug the Brave 72.7,31.2)
From Woodwyrd: via Kog'thug to the valley mouth = 40.7 + 41.4 = 82 u; straight to the mouth = 68 u. **A detour of about 14 u** plus Kog'thug's camp (43 elite chief, Bodyguards 42-43, quilboar whose reaction is unknown). XP-only breadcrumb into 93604. Out under rule 15 unless Braedyn takes Agamaggan's Blood (then it is that quest's required prerequisite, quest row [12] of 93604 = 93601).

### A Heart of Crystal 99257 (optional)
**Mismatch with "on the path"**: it needs 93394 done (preQuestSingle [93394]), so it opens only at the temple after loop 2, but its only dropper, Decrepit Pylon Protector 252711 (42-43, normal, 30 spawns x39.9-78.4 y20.7-39.4), lives round the pylons in the north; giver and hand-in (Biraxas 46.0,78.2) are in the temple. Inside 47b it costs a separate trip north and back (~90 u). Cheaper: pick it up in 47b (step 22) and do it on chapter 54's return - the ride from the valley mouth (35.7,12.7) to Woodwyrd passes the western pylon's Protectors; then Biraxas is a ~24 u detour before the ride out (Woodwyrd -> Biraxas -> mouth 92 u vs 68 u). Line: "[O]Kill [TAR252711 Decrepit Pylon Protector] round the western pylon for the Depleted Crystal Heart [QC99257] (~20% - budget ~5 kills, then abandon) [G43.7,34.3 Shen'dralas]", "[O]At [TAR255486 Historian Biraxas], [QT99257] (3,600 XP)", "[O]No heart after 5 kills: abandon A Heart of Crystal [QS99257]". It fails the rule-15 "about 5 map units" test either way - main session to decide. In the route file its id belongs in 54's opt line (counted where it is handed in).

### Tattered Journal 93644 (if the rate is 60% or better)
Item 260347 (row [4] startQuest = 93644) drops from Magram Necromancer 253272 (42-43; 134 Shen'dralas spawns x27-64 y5-73, 20 of them in the valley mouth x31-36 y5-16; 13 in Desolace round Magram Village) and Outcast Necromancer 11559 (39-40, 4 Desolace spawns). Ends at Mordent; 3,900 XP + 65s, no prerequisite. If kept: one [O] line at step 4 ("Kill [TAR253272 Magram Necromancer] in the valley until the Tattered Journal drops (~N% - budget ~M kills); right-click it [QA93644 Tattered Journal]") and [QT93644] on step 7 at Mordent. The necromancers are on the entry path (rule 15 on-path test passes). Not in today's tooltips file.

## 6. Mismatches between the brief and the data

1. **Fragments of the Pylons 96010 sends you out of Shen'dralas.** Its two objects are in Desolace only: Pylon Shard 607122 at 405:68.1,78.9 (Magram Village, gives item 255656 "Pylon Fragment") and Pylon Shard 607123 at 405:36.2,85.6 (Gelkis Village, item 255657 "Pylon Shard"), guarded by Magram/Gelkis Guardians 39-41. The brief called all 12 quests hub quests.
2. **Powering the Pylons 96018** has no objectives in qdb; its text and the two kill-credit NPCs (263435/263436 "Western/Eastern pylon repaired") mean a second trip to both pylons after the Mana Sieve (temple, 46.0,78.1). The Ancient Mana Crystals have no item or source in the data.
3. **Order constraint:** Forlorn Gardens 93341, Phantasmal Problems 93450 and A Heart of Crystal 99257 all have preQuestSingle [93394] - Mithera, Vindael and Biraxas open only after the whole pylon chain. Word of the Woods 93594 and What They've Done 93362 need 93341; Rot and Regret 93404 needs 93594.
4. **Phantasmal Problems 93451:** a Wowhead zone row only (level 42, req 35, 860 XP, money 0, side blank, no rewards); no QuestieDB row; QuestieDB chains 93450 -> 93546 directly (93450 [21] next = 93546; 93546 [12] = [93450]). How the sword reaches the spirit realm is in neither source. 93451 may be a second half or a variant; not counted (+860 XP possible).
5. **Partially Digested Collar 93568:** QuestieDB gives no starter at all (quest row [1] = None, item 259461 row [4] = None); only the tooltip says "This Item Begins a Quest". Its objective is the collar itself. route_xp accepted it; check_guide's handling of a [QA] with no DB starter should be watched.
6. **A Heart of Crystal 99257** cannot be on the path inside 47b (section 5).
7. **Passing the Blame 93601** is a ~14 u detour on chapter 54's return (section 5).
8. Rot and Regret 93404's objective object (Earth Song Splash 612179) has **no spawn**; the quest also lists Woodwyrd as a creature objective.
9. Mordent Evenshade and Woodwyrd are rank 1 ("elite") in qdb but friendly (AH); Adarien's flags are 128, not the usual innkeeper 135.
10. The garden-plant counts (93362) and the wildlife definition (96060) are not in qdb.
11. The 29 Nov audit (docs/audit-2026-11-29.md:192) said 11 quests / 26,530 XP; the brief's 12 / 26,890 is that plus Word of the Woods (360) - consistent. Everything else in the brief checked: ids, names, quest levels (93341 L43, 93450 L42, 93404 L49, 93604 L45), required level 35 for all, NPC ids and spawns (Mordent 253471 35.2,46.6; Kirandis 254656 47.4,76.5; Mithera 254578 53.3,76.0; Woodwyrd 254674 69.7,71.8; Vindael 254717 42.0,79.0; Liranne 255385 47.5,65.6; Adarien 252691 42.4,69.7; Nerlokh 253177 20.9,22.7), Prowler 255207 at 50.21%, Decrepit Pylon Protector 252711 at 19.79%, Kog'thug end of 93601, 93601 390 XP + 6s.
12. Aside (not ours to fix): tooling/tugs_diff.py line 34 maps 16593 to "Shen'dralas"; 16593 is Zephras Isle (guidelib ZID) and Shen'dralas is 16651. 33:81 calls Desolace x58-65 y82-92 "the Valley of Spears"; the Shen'dralas texts call the area south of Magram Village the Valley of Bones.

## 7. Everything else that changes when 47b goes in

- **47_FeralasI.lua**
  - 47:3 [D] "... Ends at Thalanaar for the flight to Theramore." -> "... for the flight to Nijel's Point."
  - 47:58 `[OC]|cffffffffNext|r  -  Feralas I is done (about level 43.4 on quest XP). Chapter 48 starts here at Thyssiana with the flight Thalanaar - Theramore` -> chapter 47b, flight to Nijel's Point.
  - 47:60 `[NX 43-44 The Hinterlands]` -> `[NX 43-44 Shen'dralas]`.
  - 47:57 (Check line, "Hearth = Feathermoon. New flight paths: Thalanaar, Feathermoon") stays true.
- **48_Hinterlands.lua**
  - 48:5 level check "You arrive at about 43.4" -> about 43.7 (route_xp).
  - 48:6 `you start at Thalanaar after chapter 47 with the hearth at Feathermoon. Thalanaar - Theramore by flight, ...` -> "you start at Nijel's Point after chapter 47b with the hearth at Nijel's Point. Nijel's Point - Theramore by flight, ...".
  - 48:10 `At [TAR4319 Thyssiana], |cFFfff8a3Fly to [F Theramore]|r [G89.5,45.9 Feralas]` -> `At [TAR6706 Baritanas Skyriver], |cFFfff8a3Fly to [F Theramore]|r [G64.7,10.5 Desolace]` (direct path 37->32).
  - 48:23 `(the Feathermoon bind from chapter 47 ends here; chapter 49 binds Booty Bay)` -> "the Nijel's Point bind from chapter 47b ends here".
  - 48:2 [N 43-44 The Hinterlands] can stay (route_xp: 43.7 -> 44.1). 48:3 [D] "Back east by Theramore" stays.
- **54_Maraudon.lua**: section 5 (54:3, 54:6, 54:7, after 54:31, inside 54:56-66, 54:69-71, 54:78).
- **TOCs** (both `Guidelime_ForeverShaman.toc` and `Guidelime_ForeverShaman_Forever.toc`): insert `47b_Shendralas.lua` after line 70 (`47_FeralasI.lua`), before line 71 (`48_Hinterlands.lua`); bump the version and line-3 Notes; rebuild the zip; release.
- **tooling/guidelib.py**: no change. Chapters are read with `sorted(glob('[0-9]*.lua'))` (line 183), and `47_FeralasI.lua` < `47b_Shendralas.lua` < `48_Hinterlands.lua` in that sort. 47b is a route chapter, so it must NOT go into ALTERNATES. "Shen'dralas" is already in ZONES and ZID (16651), and Guidelime's MapDB knows map 2652 "Shen'dralas", so `[G x,y Shen'dralas]` works with the tooling.
- **docs/40-50-route-2026-11-12.txt**: insert before `== 48 The Hinterlands`:
  ```
  == 47b Shen'dralas | wants 43 | zones 405 16651
  92914 96010 96018 93016 93394 93341 93362 93594 93450 93546 96060 93568
  opt:
  ```
  and in 54: `zones 440 405 2100 16651`, add `93404` to the id line, `99257` to its opt line (and 93601 if it comes in). Run on a scratch copy today: no new problems (the 185 listed are all "already handed in", the same count as the unchanged file); levels 47b 43.4->43.7, 54 enters 46.4, round ends 48.8 (48.5 with required levels enforced; 5 Un'Goro quests still blocked).
- **[NX] links**: 47:60 -> Shen'dralas; 47b ends `[NX 43-44 The Hinterlands]`. 46:72 `[NX 43-44 Feralas]` unchanged.
- **Standalone copies**: RULES lists only 26d copying a chapter-47 line (47:13), which does not change. No standalone chapter copies 48 or 54. No copy edits.
- **Variants** (skyborne_warrior, skyborne_druid) have explicit 1-30 chapter lists; nothing to add, but run build_variant.py for both after the edit (8 Nov lesson).
- **Baselines**: tooling/check_guide_baseline.txt lines 20-24 name 54:44 and 54:66; inserting lines above 66 shifts them, and the new 54 [O] abandon line adds a cosmetic finding.
- **RULES.md / CLAUDE.md** text "chapters 27-57" and the Shen'dralas line under rule 15 ("Shen'dralas comes in with its open quests only") - a doc note that 47b exists; "there is no chapter 36" style list.

## 8. In-game test list (what the data cannot confirm)

1. The Desolace <-> Shen'dralas join at Desolace 65.4,84.2 / Shen'dralas 35.7,12.7 is walkable; whether a second way in opens near Nerlokh (20.9,22.7) on the Gelkis side.
2. The flight Thalanaar -> Nijel's Point routes itself (via Feathermoon or Theramore) and its length.
3. Orgrul (45, Horde-friendly) at the valley mouth: hostile to Alliance or not.
4. Bristleback quilboar round the eastern pylon and Kog'thug's camp: hostile or neutral.
5. The elite ranks (Corpsefeeder, Magram/Outcast Necrokhan, Nascent Pylon Protector) from qdb row [5] only; Wowhead NPC pages not read.
6. Strange Pylons: which pylon you click first; whether starting at the eastern one completes the exploration at once.
7. Powering the Pylons: what the Ancient Mana Crystals come from (Unstable Mana Rifts?), how many, and how a pylon is empowered.
8. Phantasmal Problems: how the sword is "ushered into the spirit realm"; whether Vindael offers 93451 as a second step.
9. What They've Done to My Peonies: kill counts per plant.
10. Tempered Expectations: which mobs count as wildlife; whether the blade is a Use item.
11. The Partially Digested Collar drops only once and starts the quest on right-click.
12. Adarien binds (not used by this spec); town guards friendly.
13. Desolace road from Nijel's Point to the Valley of Bones (as chapters 33/54, unverified).
14. Chapter 54: where the Earth Song Splash is inside Maraudon; Woodwyrd takes the vial; the Overgrown Cuffs score.
15. Greatsword of Great Pasts: confirm the shaman cannot equip a two-handed sword (SkillRaceClassInfo) before the vendor call is written.
