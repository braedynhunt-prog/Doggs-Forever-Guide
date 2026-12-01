# Common brief for the writers of chapters 58 and up (30 Nov 2026)

You are a subagent writing ONE new chapter of a WoW Forever levelling guide: a Guidelime addon for Braedyn's Dwarf Enhancement Shaman (2H weapons, mail), Alliance. Do exactly what your brief says. If anything is unclear, blocked or looks wrong, STOP and report back; do not guess and do not widen scope.

Repo root: C:/Users/Braedyn/Documents/WoW Forever Atlas. Addon folder: guide/Guidelime_ForeverShaman/.

## What you may touch
- CREATE exactly one file: the chapter file named in your brief. Change no other file in the repo: not other chapters, not the .toc files, the zip, docs/, tooling/, data/, baselines, lessons files or CLAUDE.md. Other agents are writing the neighbouring chapters at the same time.
- Helper scripts and notes go in your own scratch folder (named in your brief), never in the repo.
- Never run tooling/tip.py, tooling/fetch_tooltips.py, tooling/gear_calls.py, tooling/dungeon_loot.py, tooling/ingest_zone_tsv.py (they rewrite tracked files). No git command that changes anything. Do not commit.
- Never print the .toc files (line 3 is enormous). In Bash never `cd` into a subfolder; use full paths. Give Python Windows-style paths (C:/...). Scripts longer than a few lines: write them to your scratch folder with the Write tool and run them by path; no backslash escapes and no apostrophes inside heredocs. Search names case-insensitively.

## Read first
1. docs/RULES.md - all of it; rules 2, 3, 9, 12, 13, 14, 15 and the "Writing rules" decide what goes in and how a line is written.
2. lessons.md in the repo root (data lessons: which field means what, what went wrong before).
3. tooling/README.txt lines 54-63 (qdb row layout) and the paragraph on route_xp.py.
4. Two finished chapters as models, read in full: 53_TanarisII.lua (a zone chapter) and 54_Maraudon.lua (a dungeon chapter); and the last 12 lines of the chapter before yours and the first 12 of any chapter your brief names.

## Rulings in force (Braedyn, 29-30 Nov 2026)
- As fast as possible, while every new zone, hub and dungeon is done and every dungeon is run with all its quests.
- No profession content, no class-trainer stops. Shaman class quests are in.
- A step is optional ([O]) only for: a dungeon quest that is grind/luck or conditional; a two-handed weapon the gear note calls an upgrade or armour that beats the worn piece by 10 points; a quest whose giver, objective and hand-in are on the path anyway. XP-only side trips are out. Lottery starters under about 1% are out.
- Drop quests: 60% or better is a plain step. NEW 30 Nov: in the chapters of levels 48-56 (58 to about 70; quest level 56 or less) a collection quest at 30-60% is also a plain step, written with its rate and a kill budget ("~35% - budget ~43 kills"). Under 30% it is out, silently, with every quest behind it.
- Level checks from chapter 58 on may name a dungeon to run when a required level is not reached or the mobs are well over him ("sure you can name a dungeon", 30 Nov): one sentence with what a run is worth in kills, worded "your choice, not a step". Name only dungeons the route has opened by then.
- Elites outside dungeons: out, with every quest that needs them, unless the quest is a lead-in of a dungeon quest - then it is an [O] line labelled |cFFFF0000GROUP n+|r.
- Skipped quests are silent: no "don't take X" text.
- Every quest picked up is handed in in your chapter, or your closing check line says in which later chapter it is handed in, or it is abandoned with [QS].

## How a line is written
- ASCII only, LF line endings, no trailing spaces. Use only Guidelime tags that already appear in the existing chapters; invent none.
- Every quest tag carries its title: [QA4101 Cleansing Felwood]. Every step has an explicit [G x,y Zone] (zone names as the existing chapters spell them; tooling/guidelib.py ZID lists the known names). NPC and mob steps carry [TAR<id> Name].
- A step that expects an action carries the tag that holds it: [QA] / [QT] / [QC] / [CI item,count] / [UI item]. Only travel steps are goto-only. A step that collects one of several items of a quest is held with [CI item,count], not [QC id,index].
- Notes, labels and gear calls are [OC] lines. The chapter opens with the title line [N ...], the [D ...] line, [GA Alliance], then the level-check [OC] line (rule 14): the level the chapter wants (from the mob levels of its required steps), the level he arrives at (given in your brief), and what to do first when under it; then an [OC] overview (where he starts, hearth, quest count, XP and money totals), a "Carried in" line, a "Sources" line saying what the data has and what is unverified.
- It ends with a "Check" [OC] line (what was handed in, what is carried and to which chapter), a "Next" [OC] line and the [NX ...] line your brief gives, then the closing `]], "Forever Shaman 30-60")`.
- Kill lines for collections: "Kill [TAR...] for N <item> [QC...] (~rate - budget ~N kills)".
- Shaman gear lines are [OC][A Shaman] lines in the form the model chapters use. Score rewards with weights/score_items.py (parse, usable, score) and PROFILES['enh'].weights(40)[0] from weights/profiles.py, tooltips from weights/tooltips/2026-11-30.json. There is no level-50 weight band yet: do not compare against a guessed worn item; name the best reward for him and its score, and say "take X unless your <slot> is better". Check a score against the tooltip's own "Equip:" lines before you quote it.

## Data (all refreshed 29-30 Nov 2026)
Every id, name, coordinate, level, XP, money and rate you type is looked up in the same step, never typed from memory or from your brief alone.
- tooling/qdb/{quest,npc,object,item}.json = QuestieDB Forever 1.1.7. 0-indexed: quest [0] name [1] startedBy [npcs, objects, items] [2] finishedBy [npcs, objects] [3] requiredLevel [4] questLevel [5] requiredRaces (usable when empty or value & 4) [6] requiredClasses (Shaman 64) [9] objectives [creatures, objects, items, ...] [11] preQuestGroup (all) [12] preQuestSingle (any one) [15] exclusiveTo [17] requiredSkill [18] requiredMinRep [21] next in chain; npc [0] name [3] min level [4] max level [5] rank (1 elite, 2 rare elite, 3 boss, 4 rare) [6] spawns {zoneId: [[x,y],...]} [12] friendly to; object [0] name [3] spawns; item [0] name [1] npc drops [2] object drops [13] vendors. QuestieDB lists the hand-in NPC as starter for item-started quests: read the item tooltip for "This Item Begins a Quest".
- data/zone_<id>.json = Wowhead Forever quest rows pulled 30 Nov: xp, money (copper), level, reqlevel, side (1 Alliance, 2 Horde, 3 both, blank unknown), type, itemchoices, itemrewards. A quest may sit in another zone file: search all of them by id. The XP and money you quote come from here.
- data/drop_rates.json (overall_pct and per-mob count/outof rows; read the per-mob rows when the route kills only some of the droppers), weights/tooltips/2026-11-30.json (item name -> {id, tooltip}; "Dropped by" / "Drop Chance" for single-dropper items), data/wowhead_quest_links.json (Wowhead start / end / side / series for quests QuestieDB leaves unlinked).
- Zone map ids for [G] names and spawn keys: tooling/guidelib.py (ZID). Forever DB spawns are already in Forever map space.
- Roads, boats, flight routes, cave entrances and anything else the data does not hold may be written from general Classic knowledge, but the line must say "unverified".
- Whether he holds a flight path or a bind: grep the earlier chapters for the place name and the [F ...], [P ...], [S ...], [H ...] tags; do not assume.

## Checks you run before reporting (repo root)
- python tooling/check_guide.py : the last line read "26 problems" before the new chapters; report every output line that names your file.
- python tooling/verify.py : report every NEW line that names your file (NEW lines for other chapters are not yours).
- python tooling/tarcheck.py : report its lines for your file.
- Bytes of your file: CR count 0, non-ASCII count 0, no line with trailing spaces.
- python tooling/route_xp.py on a route file in your scratch folder that holds only your chapter ("start <arrival level>", "share 0.8", then "== <n> <title> | wants N | zones <map ids>", the required ids, an "opt:" line): report its problems list. Its "already handed in" lines for your own chapter are expected.
Do not run --update-baseline and do not edit baseline files: list what would need baselining and why.

## Report back (plain text, at most about 60 lines)
- the file and its line count; number of required and optional quest hand-ins, required XP and money (summed from the data for the ids your chapter hands in on plain lines);
- the route of the chapter in 5-8 lines (stops in order, boats and flights), where it ends and the hearth at the end;
- every quest of your brief list that you left out, made optional or moved, with the data value that decided it; every quest you added, likewise;
- anything an EARLIER or LATER chapter must change for yours to work (a pickup that belongs earlier, a hand-in carried on) - you do not make those changes;
- the check results; what would need baselining;
- the in-game test list: every claim your lines rest on that the data cannot confirm;
- anything you were unsure about.
