Working papers of the 48-60 route (stage 2 of the 40-60 speed pass), 30 Nov 2026. Record: docs/audit-2026-11-30.md.

pool/                 output of pool_r3.py for quest levels 44-60 (one text file per Wowhead category, _pool.json, _decisions.tsv,
                      _review.txt, _need_*.tsv). Built after the 30 Nov browser pulls.
pool_r3.py            pool_r2.py with required level up to 60 and Shen'dralas no longer skipped
decide_r3.py          decide_r2.py reading overrides_r3.tsv (the round-2 rulings without the "left for round 3" rows; profession gates are out)
compile_r3.py         compiled data/browser/r3_pages_2026-11-30.tsv into data/drop_rates.json and data/wowhead_quest_links.json (already run)
pull_pages.js         the in-page script of the quest / NPC / item page pull (set window.__pqIn first)
needs_r3.py           lists the pages and tooltips a pull needs from the pool
make_chapters.py      writes chapters_r3.json: the round-2 chapters as the head (start 41.8, share 0.8, kill XP on dungeon chapters,
                      Shen'dralas as 47b, five Un'Goro quests deferred) and the draft round-3 chapter rules. It reads the dungeon lists
                      from <dir>/spec_dun_a|b|c/lists.json; here they are specs/lists_a.json, lists_b.json, lists_c.json
plan_r3.py            assigns the kept quests to chapters and writes the route file
route_r3.txt          the draft 42-60 route file; route_r3.out is `python tooling/route_xp.py route_r3.txt --written`
specs/                research specs: shendralas.md and one file per dungeon (Sunken Temple, Alcaz Prison, Blackmaw Hold, the Shaper's
                      Terrace, Blackrock Depths, Blackrock Spire, Dire Maul, Scholomance, Stratholme), each with an in-game test list
zone_diff.py, chapter_xp.py, hashcheck.py   helpers used on 30 Nov (zone pull against the stored files; quest XP per chapter from its own
                      tags; length and hash of a browser download)

State at the end of 30 Nov 2026: decide_r3.py and overrides_r3.tsv carry Braedyn's ruling of that day (a 30-60% drop quest is PLAIN,
marked "DROP30-60"; plan_r3.py keeps it required only up to quest level 56). make_chapters.py holds chapters 58-61 as they were
written (explicit ids) and the draft rules for 62-82; chapter 56 is counted to Tier A only. route_r3.txt is the current 42-60
route file and route_r3.out its route_xp.py output (56 findings left for the chapter specs). writer-brief-common.md is the
common brief every chapter writer reads; the chapter-specific part is in the main session's Agent call (see the audit, part 3).
fix_totals.py, housekeeping_47b.py, wire_wave1.py and wire_61.py are the main session's exact-match edit scripts of that day.

To rebuild after a ruling changes (from the repo root; R = this folder, with the three lists copied to R/spec_dun_a|b|c/lists.json):
  python "R/pool_r3.py" . "R/pool" 44 60
  python "R/decide_r3.py" . "R/pool" data/browser/r3_pages_2026-11-30.tsv
  python "R/make_chapters.py" . "R" "R/chapters_r3.json"
  python "R/plan_r3.py" . "R/pool" "R/chapters_r3.json" "R/route_r3.txt" --list
  python tooling/route_xp.py "R/route_r3.txt" --written

Night of 30 Nov 2026: all chapters 58-82 are written. route_from_chapters.py builds docs/42-60-route-2026-11-30.txt from the
chapter files themselves (plain [QT] = required) and replaces route_r3.txt as the route of record; chapter_xp.py sums a
chapter range. wire_wave2.py to wire_wave5.py, wire_78_carried.py, fix_74_menethil.py and close_round.py are the main
session edit scripts of the later waves (exact-match, run once). specs/ also holds mount_hyjal.md with lists_hyjal.json and
three live boss-loot tooltip pulls the writers scored from (Blackrock Depths, Blackmaw Hold, Dire Maul). The record is
docs/audit-2026-11-30.md, parts 4 to 7.
