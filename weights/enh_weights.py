"""
Kill-speed stat-weight model for a levelling 2H Enhancement Dwarf Shaman in WoW Forever.

Everything is a marginal derivative of "mobs killed per hour" in a steady-state grind loop
(fight -> walk/loot -> fight ... -> drink when the pool is empty), normalised so that
1 melee attack power = 1.0.

Inputs and their provenance are listed next to each constant.  Anything tagged UNCERTAIN is
carried as a parameter so the sensitivity pass can flex it.
"""
from __future__ import annotations
import json, math, copy, sys
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------------------
# 1. Base character
# ---------------------------------------------------------------------------------------
# Shaman class base stats (race-neutral) from wowsims/sod core/stats.go: L25/40/60, and the
# vanilla level-1 line (Orc shaman 24/17/23/18/25 minus Orc offsets +3/-3/+2/-3/+3).
# Str Agi Sta Int Spi
CLASS_BASE = {1: (21, 20, 21, 21, 22), 25: (41, 31, 45, 43, 47), 40: (58, 40, 63, 61, 67), 60: (85, 55, 95, 90, 100)}
DWARF_OFFSET = (2, -4, 3, -1, -1)   # wowsims/sod RaceOffsets

def _quad_through(p0, p1, p2):
    (x0, y0), (x1, y1), (x2, y2) = p0, p1, p2
    # Lagrange quadratic
    def f(x):
        return (y0 * (x - x1) * (x - x2) / ((x0 - x1) * (x0 - x2))
                + y1 * (x - x0) * (x - x2) / ((x1 - x0) * (x1 - x2))
                + y2 * (x - x0) * (x - x1) / ((x2 - x0) * (x2 - x1)))
    return f

def base_stats(level: int):
    out = []
    for i in range(5):
        f = _quad_through((1, CLASS_BASE[1][i]), (25, CLASS_BASE[25][i]), (40, CLASS_BASE[40][i]))
        out.append(f(level) + DWARF_OFFSET[i])
    return dict(zip(("str", "agi", "sta", "int", "spi"), out))

# Shaman base mana by level: wowsims/sod gives 505 @25, 975 @40, 1255 @50, 1520 @60.  Level 1 ~ 55
# (vanilla).  Quadratic through 1/25/40.  UNCERTAIN at 10-20 by maybe +-15%.
# 11 Nov 2026: replaced by the client's per-level table (foreverdb.net/stats/shaman, PlayerExpectedStat, build
# 1.60.1.70888; the quadratic read 180 / 272 / 381 / 646 at 10 / 15 / 20 / 30 against 175 / 260 / 370 / 665). Base mana
# enters the printed pool and fights-per-drink, and Stormstrike's cost (8% of base mana); kills/hour without Stormstrike
# do not depend on it.
_BASE_MANA = [55, 61, 68, 91, 100, 110, 121, 133, 161, 175, 190, 206, 223, 241, 260, 280, 301, 323, 346, 370,
              395, 421, 448, 476, 505, 535, 566, 598, 631, 665, 699, 733, 767, 786, 820, 854, 888, 922, 941, 975,
              1009, 1028, 1062, 1096, 1115, 1149, 1183, 1202, 1236, 1255, 1289, 1323, 1342, 1376, 1395, 1414, 1448, 1467, 1501, 1520]
def base_mana(level):  return float(_BASE_MANA[max(1, min(60, int(level))) - 1])
# Shaman base health: sod 257 @25, 610 @40, 1280 @60; level 1 ~ 50.
_hp_f = _quad_through((1, 50), (25, 257), (40, 610))
def base_health(level): return max(40.0, _hp_f(level))

# Agility -> melee crit.  8 Nov 2026: Forever client PlayerExpectedStat table (build 1.60.1.70862) via
# foreverdb.net/stats/shaman, verified on the character sheet at L21 (9.6% = 0.46 base + 39 Agi / 9.4 + 5% TS).
# Was vmangos/XPOff/wowsims anchors (4.6 @1, 7.7 @19, 10.3 @25), 10-15% too generous below 25.
# 11 Nov 2026: re-read at build 1.60.1.70888 (rows unchanged); 35 and 40 added for the level-40 band (40 was 13.95).
# 3 Dec 2026: 45 / 50 / 55 added for the level-50 band (build 1.60.1.71139; the 40-60 line read 15.35 / 16.8 / 18.25).
_AGI_PER_CRIT = [(1, 6.1), (5, 6.7), (10, 7.3), (15, 8.2), (20, 9.4), (25, 10.3), (30, 11.5), (35, 12.7), (40, 13.9),
                 (45, 15.2), (50, 16.7), (55, 18.2), (60, 19.7)]
def agi_per_crit(level):
    for (l0, v0), (l1, v1) in zip(_AGI_PER_CRIT, _AGI_PER_CRIT[1:]):
        if l0 <= level <= l1:
            return v0 + (v1 - v0) * (level - l0) / (l1 - l0)
    return 19.7
# Intellect -> spell crit: same client table (Int per 1%: 7.8 @1, 10.4 @10, 14.8 @15, 19.3 @20, 23.7 @25, 28.2 @30,
# 59.2 @60), verified at L21 (9.55% = 2.3 base + 45 Int / 20.0 + 5% TS).
# 11 Nov 2026: 35 (33.0) and 40 (38.2) added; the 30-60 interpolation gave 34.2 at 40.
# 3 Dec 2026: 45 (42.9), 50 (48.1) and 55 (53.8) added for the level-50 band (build 1.60.1.71139).
_INT_CRIT = [(1, 1 / 7.8), (10, 1 / 10.4), (15, 1 / 14.8), (20, 1 / 19.3), (25, 1 / 23.7), (30, 1 / 28.2), (35, 1 / 33.0),
             (40, 1 / 38.2), (45, 1 / 42.9), (50, 1 / 48.1), (55, 1 / 53.8), (60, 1 / 59.2)]
def crit_per_int(level):
    for (l0, v0), (l1, v1) in zip(_INT_CRIT, _INT_CRIT[1:]):
        if l0 <= level <= l1:
            return v0 + (v1 - v0) * (level - l0) / (l1 - l0)
    return 0.0169
# Agility -> dodge: XPOff 0.13%/agi @19; ~20 agi per 1% at 60.  Same shape as crit, close enough.
def dodge_per_agi(level): return 1.0 / agi_per_crit(level)

BASE_MELEE_CRIT = 0.46     # 8 Nov 2026: character sheet at L21 (was 1.7, vmangos / wowsims); server-side, not in the client
BASE_SPELL_CRIT = 2.3      # wowsims/sod
MELEE_AP_BASE = lambda level, strength: 2 * level + 2 * strength - 20   # vmangos StatSystem.cpp (shaman)

# ---------------------------------------------------------------------------------------
# 2. Forever spell numbers (foreverdiff.com client diff, Wowhead Forever tooltips)
# ---------------------------------------------------------------------------------------
# Rockbiter AP: foreverdiff shows the value at the rank's training level (R1 29, R2 58, R3 88, R4 129),
# Wowhead shows the tooltip max (R1 50, R2 79, R3 118, R4 194).  Assumed to grow linearly with level
# inside the rank (vanilla behaviour) -- UNCERTAIN, bounded by the two numbers.
# 11 Nov 2026: Wowhead Forever spell pages give the passive aura each rank applies (15568: 88, 15569: 129, 16311: 211 AP)
# = the floor column, and the cast tooltips are rendered for a level-60 viewer (118 / 194 / 355) = the max column. So the
# AP does scale with level; how fast inside a rank is still the convention below. The level-34 rank was (211, 260): the
# 260 was a guess, the tooltip says 355.
# 3 Dec 2026: the level-44 and level-54 ranks (cast tooltips 16315 / 16316 at a level-60 viewer: 522 / 686). Their
# values at the rank's level were NOT read (the passive auras are on the Wowhead spell pages, browser only): 365 and 560
# are ESTIMATES from how far below the tooltip the earlier ranks start (88/118, 129/194, 211/355).
ROCKBITER = [(1, 29, 50), (8, 58, 79), (16, 88, 118), (24, 129, 194), (34, 211, 355), (44, 365, 522), (54, 560, 686)]
def rockbiter_ap(level, frac=None):
    ranks = [r for r in ROCKBITER if r[0] <= level]
    lvl, lo, hi = ranks[-1]
    nxt = [r[0] for r in ROCKBITER if r[0] > lvl]
    span = (nxt[0] - lvl) if nxt else 10
    f = (level - lvl) / span if frac is None else frac
    return lo + (hi - lo) * min(1.0, max(0.0, f))

# Windfury Weapon (11 Nov 2026): each landed hit has a 20% chance of 2 extra attacks with +N melee AP. Passive auras 8233
# (R1, level 30) +46 AP and 8236 (R2, level 40) +119 AP; cast tooltips 8232 / 8235 at a level-60 viewer +104 / +221. Same
# floor/max reading and within-rank convention as Rockbiter. Elemental Weapons adds 13/27/40% to this AP (WCLBox, build
# 1.60.1.70888). R3 (50) max 315, R4 (60) max 433: floors not read yet.
# 3 Dec 2026: R3 (level 50, tooltip 10486: 315) and R4 (level 60, tooltip 16362: 433). R3's value at level 50 was NOT
# read (nether tooltip 10484, the passive, shows no number): 220 is an ESTIMATE (R1 starts at 44% of its tooltip, R2 at
# 54%; anything from about 170 to 300 fits what is known). Braedyn's spellbook tooltip at 50 settles it.
WINDFURY = [(30, 46, 104), (40, 119, 221), (50, 220, 315), (60, 433, 433)]
WINDFURY_PROC = 0.20
def windfury_ap(level, frac=None):
    ranks = [r for r in WINDFURY if r[0] <= level]
    if not ranks: return 0.0
    lvl, lo, hi = ranks[-1]
    nxt = [r[0] for r in WINDFURY if r[0] > lvl]
    span = (nxt[0] - lvl) if nxt else 10
    f = (level - lvl) / span if frac is None else frac
    return lo + (hi - lo) * min(1.0, max(0.0, f))

# Earth Shock (Forever, build 1.60.1.70755 of 3 Nov 2026 raised every rank to about Classic; WCLBox, read 8 Nov):
# R1 L4 21-24 dmg 30 mana, R2 L8 38-41/50, R3 L14 69-74/85, R4 L24 131-140/145.  6 s CD.  In game at L21: R3 71-76
# (a little within-rank level scaling, realPointsPerLevel 0.9).  Beta values were 18/33/49/81.
# 11 Nov 2026: R5 L36 241-256/240 (Wowhead Forever spell 10412: SP mod 0.386), R6 L48 380-402/345 (nether tooltips).
EARTH_SHOCK = [(4, 22.5, 30, 0.154), (8, 39.5, 50, 0.212), (14, 71.5, 85, 0.299), (24, 135.5, 145, 0.386),
               (36, 248.5, 240, 0.386), (48, 391.0, 345, 0.386)]
def earth_shock(level):
    r = [r for r in EARTH_SHOCK if r[0] <= level][-1]
    return dict(dmg=r[1], mana=r[2], coef=r[3])   # coef = vanilla per-rank SP coefficient; Wowhead Forever gives 0.386 at top rank

# Lightning Shield (Forever, WCLBox build 1.60.1.70862, read 8 Nov 2026): per-orb R1 L8 13, R2 L16 24, R3 L24 40,
# R4 L32 64 (Classic 13/29/51/80); mana 45/80/125/180.  3 orbs, SP coef 0.33/orb (UNCERTAIN).
# 11 Nov 2026: R5 L40 96/240, R6 L48 134/305 (nether tooltips 8134, 10431).
LIGHTNING_SHIELD = [(8, 13, 45), (16, 24, 80), (24, 40, 125), (32, 64, 180), (40, 96, 240), (48, 134, 305)]
def lightning_shield(level):
    r = [r for r in LIGHTNING_SHIELD if r[0] <= level]
    if not r: return dict(dmg=0, mana=0)
    return dict(dmg=r[-1][1], mana=r[-1][2])

# Healing Wave efficiency (HP healed per mana): Forever R3 127-150/80, R4 246-289/155, R5 329-382/200 = 1.73-1.78 (WCLBox, 8 Nov 2026).
HEAL_HP_PER_MANA = 1.75
# 11 Nov 2026: R6 L32 465-536/265 = 1.89, R7 L40 656-753/340 = 2.07, R8 L48 929-1062/440 = 2.26 (WCLBox, build 70888).
def heal_hp_per_mana(level):
    if level >= 48: return 2.26
    if level >= 40: return 2.07
    if level >= 32: return 1.89
    return HEAL_HP_PER_MANA

# Talents added 11 Nov 2026 (WCLBox talent page, build 1.60.1.70888; Wowhead Forever spell pages):
#   ss     Stormstrike (tier 4, 15 points): 150% normalized weapon damage (2H: AP x 3.3 / 14), 6 s cooldown, 8% of base
#          mana, +20% on the next Earth Shock (13 Nov 2026: 100% and 8 s, see SS_WEAPON_MULT / SS_COOLDOWN below)
#   iss    Improved Stormstrike 0-2: 50 / 100% chance per Stormstrike of 50% mana regeneration while casting for 15 s
#          (spell 1223031: base value 20, rank curve 50 / 100); the dodge/parry cooldown reset is not modelled
#   flurry 0-5: +6% attack speed per rank for the 3 swings after a melee crit
#   ant    Anticipation 0-3: +2% dodge per rank
#   tf     Tidal Focus 0-5 (Restoration): +1% hit and -1% healing-spell mana per rank (hit applied to melee only)
#   mind   Mindfulness 0-3 (Restoration): 17 / 33 / 50% mana regeneration while casting
#   ils    Improved Lightning Shield 0-3: +5% Lightning Shield damage per rank
#   mq     Mental Quickness 0-2: spell damage +15% of Intellect per rank
#   mw     Maelstrom Weapon 0-5 (3 Dec 2026): see MAELSTROM_PPM below
TALENT_KEYS = ("ts", "md", "sf", "ew", "ak", "ss", "iss", "flurry", "ant", "tf", "mind", "ils", "mq", "mw")
ISS_CHANCE = {0: 0.0, 1: 0.5, 2: 1.0}
MINDFULNESS = {0: 0.0, 1: 0.17, 2: 0.33, 3: 0.50}
FLURRY_PER_RANK = 0.06
# 13 Nov 2026: the class tuning announced 6 Nov went live 12 Nov 2026, 10:45 PST (Blizzard hotfix notes dated 10 Nov, US
# forum topic 2403040 posts 6 and 9; live Wowhead tooltip 17364 and the WCLBox talent page at build 1.60.1.70938 agree):
#   Stormstrike 100% weapon damage (was 150%), cooldown 8 s (was 6 s)
#   Mental Dexterity 33 / 66 / 100% of Intellect as attack power (was 50 / 100 / 150% since the 3 Nov notes)
#   weapon imbues and weapon totems work at the same time (Windfury Totem with Rockbiter or Windfury Weapon)
# Maelstrom Weapon (tier 6, not modelled) changed in the same notes.
SS_COOLDOWN = 8.0
SS_WEAPON_MULT = 1.0
MENTAL_DEXTERITY = {0: 0.0, 1: 0.33, 2: 0.66, 3: 1.0}
SS_NORMALIZED_SPEED = 3.3
# Windfury Totem (13 Nov 2026, nether tooltips 8512 / 10613): each main-hand hit has a 20% chance of 1 extra attack with
# extra attack power; R1 level 32 "95", R2 level 42 "179" as a level-60 viewer sees them (the value at the rank's level
# was not read). Off unless Scenario.wf_totem_ap is set; applied to white swings only.
WINDFURY_TOTEM_PROC = 0.20

# 3 Dec 2026, the level-50 band. All read 3 Dec 2026 at client build 1.60.1.71139.
# Lightning Bolt (nether tooltips 403 ... 15208, level-60 viewer): (level learned, mean damage, mana). 2.5 s cast from
# the level-14 rank on. Spell damage share: 2.5 / 3.5 = 0.714 by the cast-time rule; Forever's own number was NOT read
# (Wowhead spell page, browser only) - Scenario.lb_coef_scale flexes it.
LIGHTNING_BOLT = [(1, 16.5, 15), (8, 30.5, 30), (14, 53.5, 45), (20, 75.5, 60), (26, 112.5, 85), (32, 153.0, 110),
                  (38, 199.0, 135), (44, 247.5, 160), (50, 303.0, 190), (56, 363.5, 220)]
LB_COEF = 0.714
def lightning_bolt(level):
    r = [r for r in LIGHTNING_BOLT if r[0] <= level][-1]
    return dict(dmg=r[1], mana=r[2])
# Maelstrom Weapon (talent 408498, tier 6): each melee attack that deals damage has a weapon speed x 10 / 11.7 / 13.3 /
# 15 / 16.7% chance by rank (WCLBox talent page) = 6 / 7 / 8 / 9 / 10 activations a minute (Blizzard notes of 10 Nov)
# of one stack: -20% cast time and mana on the next Lightning Bolt, 5 stacks, 30 s. Modelled as one instant, free
# Lightning Bolt per 5 stacks; stacks are carried from fight to fight (a drink longer than 30 s loses them: ignored).
MAELSTROM_PPM = {0: 0.0, 1: 6.0, 2: 7.0, 3: 8.0, 4: 9.0, 5: 10.0}
# Water Shield (talent 408510, Restoration tier 3): 3 globes, no mana cost, 10 min; each hit taken (or own spell crit)
# returns 2% of maximum mana and spends a globe, one globe per 3.5 s. Recast between fights. Spell crits are left out.
WATER_SHIELD_GLOBES = 3.0
WATER_SHIELD_ICD = 3.5
WATER_SHIELD_RETURN = 0.02
# Rage of the Farseer (talent 425336, tier 7): +30% attack speed for 25 s, 3 min cooldown. Averaged over the cooldown.
ROTF_HASTE, ROTF_DURATION, ROTF_COOLDOWN = 0.30, 25.0, 180.0

# Expertise: Forever client = rating, 10 rating per 1% at 60 (wowsims/forever #34).  Below 60 the
# TBC/Wrath rating curve is assumed: rating-per-1% = base60 * (L-8)/52 for 10<=L<=60.  UNCERTAIN.
def expertise_pct_per_rating(level, model="tbc"):
    if model == "tbc":
        return 1.0 / (10.0 * max(2, level - 8) / 52.0)
    if model == "flat60":            # no level scaling at all: 0.1% per rating everywhere
        return 0.1
    if model == "point":             # "+6 expertise" = 6 points at 0.25% each, TBC style
        return 0.25
    raise ValueError(model)

# ---------------------------------------------------------------------------------------
# 3. The scenario
# ---------------------------------------------------------------------------------------
@dataclass
class Scenario:
    level: int
    weapon_dps: float
    weapon_speed: float
    gear: dict = field(default_factory=dict)      # str agi sta int spi ap sp exp hitpct critpct
    talents: dict = field(default_factory=dict)   # ts (0-5), md (0-3), sf (0/1), ew (0-3), ak (0-5, +2% Int per rank)
                                                   # + ss, iss, flurry, ant, tf, mind, ils, mq: see TALENT_KEYS
    imbue: str = "rockbiter"                       # "rockbiter" | "windfury" (11 Nov 2026)
    ss_item_bonus: float = 0.0                     # Rage of the Storm: 0.10 (Equip: +10% Stormstrike damage)
    iss_chance: float = None                       # override Improved Stormstrike's chance per rank (tooltip base reads 20%)
    regen_stack: bool = False                      # True: Improved Stormstrike and Mindfulness casting regen add up (cap 100%)
    wf_totem_ap: float = None                      # 13 Nov 2026: Windfury Totem standing next to the fight; the value is the
                                                   # extra AP on its attack (0 to the tooltip's 95 / 179). None = no totem
    mace: bool = False                             # 17 Oct 2026: Dwarf Mace Specialization removed from Forever (Earth Fury);
                                                   # True only in sensitivity.py's "mace spec restored" case
    from_behind: bool = False
    mob_level_delta: int = 0                       # mob level minus player level
    # environment
    walk_seconds: float = 9.0                      # loot + walk between mobs
    mob_hp_per_level: tuple = (1.1, 9.0)           # HP = a*L^2 + b*L  (UNCERTAIN)
    mob_dps_per_level: float = 0.7                 # incoming DPS after armour (UNCERTAIN)
    drink_rate: float = None                       # mana/s from the drink; default by level
    food_hp: float = None                          # HP restored during a drink break by eating in parallel
    shock_coef_scale: float = 1.0                  # multiply the vanilla SP coefficient (Forever unknown)
    ls_coef: float = 0.33
    expertise_model: str = "tbc"
    rockbiter_frac: float = None                   # override within-rank scaling (Rockbiter and Windfury AP alike)
    heal_fraction_floor: float = 0.0
    policy_shocks: object = "max"                  # "max" = one every 6 s, or an integer n per fight (1 = pull only)
    policy_ls: bool = True                         # keep Lightning Shield up
    spirit_regen_scale: float = 1.0                # 1.0 = Forever as read on the sheet 8 Nov 2026 (1.25 x Spirit per 5 s)
    # 3 Dec 2026 (level-50 band); the defaults leave every earlier band exactly as it was
    shield: str = "lightning"                      # "lightning" | "water" (Water Shield; policy_ls = the shield is kept up)
    rotf: bool = False                             # Rage of the Farseer used on cooldown, averaged
    lb_coef_scale: float = 1.0                     # multiply Lightning Bolt's spell damage share (Forever value not read)
    drink_mult: float = 1.0                        # 1.25 = the 1 Dec 2026 hotfix (drinks give 25% more mana)
    mob_damage_mult: float = 1.0                   # 1.2 = the 1 Dec 2026 hotfix (outdoor enemies deal 20% more damage)

    def drink(self):
        if self.drink_rate is not None: return self.drink_rate
        # Refreshing Spring Water 145/18s (L5), Ice Cold Milk 420/21s (L15). 11 Nov 2026 (Forever tooltips): Sweet Nectar
        # 1345/27s (L25; was "Moonberry 1344/30s"), Moonberry Juice 1915/30s (L35), Morning Glory Dew 2821/30s (L45).
        if self.level >= 45: return 2821 / 30
        if self.level >= 35: return 1915 / 30
        if self.level >= 25: return 1345 / 27
        if self.level >= 15: return 420 / 21
        return 145 / 18

    def food(self):
        if self.food_hp is not None: return self.food_hp
        if self.level >= 45: return 2065   # Homemade Cherry Pie (Forever tooltip, 11 Nov 2026)
        if self.level >= 35: return 1338   # Cured Ham Steak / Fine Aged Cheddar (Forever: requires 35)
        if self.level >= 15: return 234    # Freshly Baked Bread etc (Forever tooltips: 234 over 21 s)
        return 59                          # Tough Jerky 59 over 18 s (level 5 food)


def kills_per_hour(s: Scenario, verbose=False):
    L = s.level
    b = base_stats(L)
    g = {k: s.gear.get(k, 0.0) for k in ("str", "agi", "sta", "int", "spi", "ap", "sp", "exp", "hitpct", "critpct")}
    t = {k: s.talents.get(k, 0) for k in TALENT_KEYS}

    Str, Agi, Sta, Int, Spi = (b["str"] + g["str"], b["agi"] + g["agi"], b["sta"] + g["sta"],
                               b["int"] + g["int"], b["spi"] + g["spi"])
    Int *= 1 + 0.02 * t["ak"]      # Ancestral Knowledge, +2% Int per rank (2/5 at 18-19 in the sheet's talent order)

    # --- melee ---
    wf = s.imbue == "windfury"
    rb = 0.0 if wf else rockbiter_ap(L, s.rockbiter_frac) * (1 + 0.0667 * t["ew"])
    # 3 Nov 2026: Blizzard dev notes, Mental Dexterity 50/100/150% of Int (was 33/67/100%)
    # 13 Nov 2026: back to 33/66/100% with the 12 Nov hotfix (MENTAL_DEXTERITY above)
    ap = MELEE_AP_BASE(L, Str) + g["ap"] + rb + Int * MENTAL_DEXTERITY[t["md"]]
    crit = BASE_MELEE_CRIT + Agi / agi_per_crit(L) + t["ts"] + (1.0 if s.mace else 0.0) + g["critpct"]
    crit -= 1.0 * max(0, s.mob_level_delta)   # crit suppression 1%/level (magey)
    d = s.mob_level_delta
    miss = max(0.0, 5.0 + 0.5 * max(0, d) - g["hitpct"] - t["tf"])   # 2H vs same level 5%, +0.5%/level to +2; Tidal Focus
    exp_pct = g["exp"] * expertise_pct_per_rating(L, s.expertise_model)
    dodge = max(0.0, 5.0 + 0.5 * max(0, d) - exp_pct)
    parry = 0.0 if s.from_behind else max(0.0, 5.0 + 0.5 * max(0, d) - exp_pct)
    glance = 10.0 + 10.0 * max(0, d)
    glance_dmg = {0: 0.95, 1: 0.95, 2: 0.85, 3: 0.65}.get(max(0, d), 0.65)
    crit = max(0.0, min(crit, 100 - miss - dodge - parry - glance))
    p_hit = (100 - miss - dodge - parry - glance - crit) / 100
    mult = p_hit + (crit / 100) * 2.0 + (glance / 100) * glance_dmg
    white_dps = (s.weapon_dps + ap / 14.0) * mult
    # 11 Nov 2026. Flurry: a swing is hasted when any of the previous 3 swings crit. Windfury: expected extra damage per
    # landed hit = 20% x 2 attacks, each a white swing with the rank's AP added; the extra attacks do not proc again.
    haste = 1.0 + FLURRY_PER_RANK * t["flurry"] * (1 - (1 - crit / 100) ** 3)
    if s.rotf:   # 3 Dec 2026: Rage of the Farseer averaged over its cooldown (white swings and what they proc)
        haste *= 1.0 + ROTF_HASTE * ROTF_DURATION / ROTF_COOLDOWN
    white_dps = white_dps * haste
    p_land = (100 - miss - dodge - parry) / 100
    swing = s.weapon_dps * s.weapon_speed + ap * s.weapon_speed / 14.0
    wf_extra = wf_dps = wf_ap = 0.0
    if wf:
        wf_ap = windfury_ap(L, s.rockbiter_frac) * (1 + 0.1333 * t["ew"])
        wf_extra = WINDFURY_PROC * 2 * (swing + wf_ap * s.weapon_speed / 14.0) * mult
        wf_dps = haste / s.weapon_speed * p_land * wf_extra
    white_dps = white_dps + wf_dps
    # 13 Nov 2026. Windfury Totem with an imbue on the weapon: 20% per landed white swing of 1 extra white swing carrying
    # the totem's AP. Its procs from Stormstrike and from Windfury Weapon's extra attacks are left out (not known).
    wft_dps = 0.0
    if s.wf_totem_ap is not None:
        wft_dps = (haste / s.weapon_speed * p_land * WINDFURY_TOTEM_PROC
                   * (swing + s.wf_totem_ap * s.weapon_speed / 14.0) * mult)
    white_dps = white_dps + wft_dps
    # Stormstrike: yellow strike (no glancing), can proc Windfury.
    ss_dmg = ss_cost = 0.0
    if t["ss"]:
        y_mult = (100 - miss - dodge - parry + crit) / 100
        ss_dmg = (SS_WEAPON_MULT * (s.weapon_dps * s.weapon_speed + ap * SS_NORMALIZED_SPEED / 14.0) * (1 + s.ss_item_bonus) * y_mult
                  + p_land * wf_extra)
        ss_cost = 0.08 * base_mana(L)

    # --- spells ---
    es = earth_shock(L)
    spell_crit = BASE_SPELL_CRIT + Int * crit_per_int(L) + t["ts"] + (1.0 if s.mace else 0.0)
    spell_hit = 0.97 - 0.01 * max(0, d)
    sp = g["sp"] + 0.15 * t["mq"] * Int          # Mental Quickness
    es_dmg = (es["dmg"] + sp * es["coef"] * s.shock_coef_scale) * (1 + 0.5 * spell_crit / 100) * spell_hit
    es_cost = es["mana"] * (0.55 if t["sf"] else 1.0)
    ls = lightning_shield(L)
    ls_on = s.policy_ls and ls["dmg"] > 0 and s.shield == "lightning"
    ls_dmg_per_fight = (3 * (ls["dmg"] + sp * s.ls_coef) * (1 + 0.5 * spell_crit / 100) * (1 + 0.05 * t["ils"])) if ls_on else 0.0
    ls_cost = (ls["mana"] * (0.55 if t["sf"] else 1.0)) if ls_on else 0.0
    # 3 Dec 2026. Maelstrom Weapon: one instant, free Lightning Bolt per 5 stacks (see MAELSTROM_PPM).
    lb = lightning_bolt(L)
    lb_hit = (lb["dmg"] + sp * LB_COEF * s.lb_coef_scale) * (1 + 0.5 * spell_crit / 100) * spell_hit
    mw_chance = min(1.0, s.weapon_speed * MAELSTROM_PPM[t["mw"]] / 60.0)
    def maelstrom_bolts(T, n_ss):
        if not t["mw"]: return 0.0
        melee_hits = (haste / s.weapon_speed * T + n_ss) * p_land     # white swings and Stormstrikes that land
        if wf: melee_hits *= 1 + WINDFURY_PROC * 2 * p_land            # Windfury's extra attacks
        return melee_hits * mw_chance / 5.0

    # --- fight ---
    a, bcoef = s.mob_hp_per_level
    mob_hp = a * L ** 2 + bcoef * L
    # shocks: one on pull, then every 6 s -> continuous approximation (T+6)/6, self-consistent solve
    T = mob_hp / (white_dps + es_dmg / 6.0 + 1e-9)
    for _ in range(30):
        shocks = (T + 6.0) / 6.0 if s.policy_shocks == "max" else float(s.policy_shocks)
        if s.policy_shocks != "max":
            shocks = min(shocks, (T + 6.0) / 6.0)
        # Stormstrike: one in the first cooldown window, then one per cooldown (mean of floor(T/cd) + 1 = T/cd + 0.5);
        # every shock after the pull shock lands inside a Stormstrike debuff (+20%), one shock per Stormstrike (13 Nov
        # 2026: the cap matters only now that the 8 s cooldown is longer than Earth Shock's 6 s).
        n_ss = (T / SS_COOLDOWN + 0.5) if t["ss"] else 0.0
        ss_shock = (0.2 * es_dmg * min(max(0.0, shocks - 1.0), n_ss)) if t["ss"] else 0.0
        dmg_fight = white_dps * T + shocks * es_dmg + ls_dmg_per_fight + n_ss * ss_dmg + ss_shock + maelstrom_bolts(T, n_ss) * lb_hit
        T = T * mob_hp / dmg_fight
    shocks = (T + 6.0) / 6.0 if s.policy_shocks == "max" else min(float(s.policy_shocks), (T + 6.0) / 6.0)
    n_ss = (T / SS_COOLDOWN + 0.5) if t["ss"] else 0.0
    n_lb = maelstrom_bolts(T, n_ss)

    # --- mana / health economy ---
    mana_fight = shocks * es_cost + ls_cost + n_ss * ss_cost   # LS recast every fight (3 orbs used)
    pool = base_mana(L) + 20 + max(0.0, Int - 20) * 15.0
    # 8 Nov 2026, character sheet at L21: 51 mana per 5 s at 41 Spirit, unchanged when Int went 45 -> 42, no Spirit gear
    # to vary.  Fits 1.25 x Spirit per 5 s = 0.25 mana/s per Spirit with no base term (vanilla 17 + Spi/5 per tick would
    # have read 63).  A level term cannot be excluded from one level; re-read at the same Spirit a few levels on.
    spirit_regen = 0.25 * Spi * s.spirit_regen_scale   # mana per second outside the 5-s rule
    regen_walk = spirit_regen * max(0.0, s.walk_seconds - 5.0)   # last shock lands mid-fight; be conservative
    # 11 Nov 2026: regeneration while casting (the fight plus the 5-second tail). Improved Stormstrike's 15 s buff sees
    # about 2.5 Stormstrikes, so its uptime is 1 - (1 - chance)^2.5; Mindfulness is permanent. Central case: they do not
    # stack (the larger wins); regen_stack adds them. 13 Nov 2026: 15 s / the 8 s cooldown = about 1.9 Stormstrikes.
    iss_ch = (ISS_CHANCE[t["iss"]] if s.iss_chance is None else (s.iss_chance if t["iss"] else 0.0)) if t["ss"] else 0.0
    cast_a, cast_b = 0.5 * (1 - (1 - iss_ch) ** (15.0 / SS_COOLDOWN)), MINDFULNESS[t["mind"]]
    cast_regen = min(1.0, cast_a + cast_b) if s.regen_stack else max(cast_a, cast_b)
    regen_fight = spirit_regen * cast_regen * (T + min(5.0, s.walk_seconds))
    hp = base_health(L) + 20 + max(0.0, Sta - 20) * 10.0
    dodge_me = min(30.0, Agi * dodge_per_agi(L) + 2.0 * t["ant"]) / 100   # Anticipation
    incoming = s.mob_dps_per_level * s.mob_damage_mult * L * (1 - dodge_me) * T
    hp_regen_walk = (0.11 * Spi + 7) / 2.0 * s.walk_seconds

    # Steady-state grind: every fight's net HP loss is eventually healed with mana (Healing Wave, ~1.8 HP per
    # mana), every point of mana spent is eventually drunk back at (drink + Spirit) mana/s.  Pool size and
    # max HP therefore do not enter the steady state at all -- only regen, mana efficiency and damage do.
    # (Food is ignored: it is only free while you are drinking anyway, and modelling that couples pool size
    # to meal frequency, a second-order effect that swamped the numbers in an earlier version.)
    loss = max(0.0, incoming - hp_regen_walk)              # HP lost per fight net of walking regen
    heal_mana = loss / heal_hp_per_mana(L) * (1 - 0.01 * t["tf"])   # mana per fight to heal it back (Tidal Focus)
    # 3 Dec 2026. Water Shield: up to 3 globes a fight, one per 3.5 s while the mob is hitting you, 2% of the pool each.
    # This is the one place where the size of the pool (Intellect) enters the steady state.
    ws_mana = 0.0
    if s.shield == "water" and s.policy_ls and not s.from_behind and s.mob_dps_per_level > 0:
        ws_mana = min(WATER_SHIELD_GLOBES, 1.0 + T / WATER_SHIELD_ICD) * WATER_SHIELD_RETURN * pool
    net_mana = mana_fight + heal_mana - regen_walk - regen_fight - ws_mana   # per fight, >0 means the pool drains
    heal_mana_cycle = heal_mana
    avail = pool - es_cost * 1.5
    k = avail / net_mana if net_mana > 0 else 1e9          # fights per drink (reported only)
    drink_per_fight = max(0.0, net_mana) / (s.drink() * s.drink_mult + spirit_regen)
    drink_time = drink_per_fight * min(k, 1e6)
    cycle = min(k, 1e6) * (T + s.walk_seconds + drink_per_fight)
    kph = 3600 / (T + s.walk_seconds + drink_per_fight)
    buffer = 0.65 * hp
    if verbose:
        return dict(kph=kph, T=T, white_dps=white_dps, ap=ap, crit=crit, es_dmg=es_dmg, shocks=shocks,
                    mana_fight=mana_fight, pool=pool, k=k, spirit_regen=spirit_regen, mob_hp=mob_hp,
                    hp=hp, incoming=incoming, heal_mana_cycle=heal_mana_cycle, mult=mult,
                    Str=Str, Agi=Agi, Sta=Sta, Int=Int, Spi=Spi, rockbiter=rb, spell_crit=spell_crit,
                    drink_time=drink_time, loss=loss, buffer=buffer, imbue=s.imbue, haste=haste, wf_dps=wf_dps, wf_ap=wf_ap,
                    n_ss=n_ss, ss_dmg=ss_dmg, regen_fight=regen_fight, net_mana=net_mana, miss=miss,
                    n_lb=n_lb, lb_dmg=lb_hit, ws_mana=ws_mana,
                    cycle_fight_share=(k * (T + s.walk_seconds)) / cycle)
    return kph


STATS = ["ap", "str", "agi", "int", "spi", "sta", "sp", "exp", "hitpct", "critpct"]

def best_policy(s: Scenario):
    """Pick the shock count / Lightning Shield usage that maximises kills per hour."""
    best = None
    for n in ["max", 3, 2, 1]:
        for ls in (True, False):
            s2 = copy.deepcopy(s); s2.policy_shocks = n; s2.policy_ls = ls
            k = kills_per_hour(s2)
            if best is None or k > best[0] + 1e-9:
                best = (k, n, ls)
    return best

def weights(s: Scenario, h=2.0, optimise_policy=True):
    """Marginal kills/hour per point of each stat, normalised to AP = 1."""
    if optimise_policy:
        _, n, ls = best_policy(s)
        s = copy.deepcopy(s); s.policy_shocks = n; s.policy_ls = ls
    base = kills_per_hour(s)
    out = {}
    for st in STATS:
        s2 = copy.deepcopy(s); s2.gear[st] = s2.gear.get(st, 0.0) + h
        out[st] = (kills_per_hour(s2) - base) / h
    # weapon dps
    s2 = copy.deepcopy(s); s2.weapon_dps += 0.5
    out["wdps"] = (kills_per_hour(s2) - base) / 0.5
    # mace spec bonus: 0 since 17 Oct 2026 (Dwarf Mace Specialization removed); only computed when a scenario
    # restores the spec (sensitivity.py "mace spec restored")
    if s.mace:
        s2 = copy.deepcopy(s); s2.mace = False
        out["mace_bonus"] = base - kills_per_hour(s2)
    else:
        out["mace_bonus"] = 0.0
    ap = out["ap"]
    res = {k: v / ap for k, v in out.items()}
    res["_policy"] = (s.policy_shocks, s.policy_ls)
    return res, base


# ---------------------------------------------------------------------------------------
# 4. Bands
# ---------------------------------------------------------------------------------------
# 11 Nov 2026: the talents of Braedyn's levelling sheet at each band (docs/forever-shaman-leveling-sheet.html; legal on
# Forever's tree per wowsims/forever shaman.json and WCLBox): 10-14 Thundering Strikes, 15-17 Mental Dexterity, 18-19
# Ancestral Knowledge 2, 20 Shamanistic Focus, 21-23 Elemental Weapons, 24 Anticipation 1, 25 Stormstrike, 26-27 Improved
# Ghost Wolf, 28-29 Flurry 2, 30-31 Improved Stormstrike, 32 Spirit Weapons, 33-37 Tidal Focus, 38-40 Mindfulness.
# Improved Ghost Wolf and Spirit Weapons have no term in the model.
SHEET_TALENTS = {
    25: dict(md=3, ts=5, sf=1, ak=2, ew=3, ant=1, ss=1),
    30: dict(md=3, ts=5, sf=1, ak=2, ew=3, ant=1, ss=1, flurry=2, iss=1),
    40: dict(md=3, ts=5, sf=1, ak=2, ew=3, ant=1, ss=1, flurry=2, iss=2, tf=5, mind=3),
}
# Level-40 gear from the 30-60 route plan's picks (weights/tooltips/2026-11-11.json): Wild Headdress, Prisoner Handwraps,
# Apprentice Sorcerer's Slacks, Doomsayer's Robe, Wingborne Boots, Coldwater Ring, Arathi Armbands, Violet Sash, Chainlink
# Towel, Explorers' League Commendation. No shoulders or second ring (the plan names none).
GEAR_40 = dict(str=7, agi=5, sta=20, int=35, spi=85, sp=53)
# Live tooltips 11 Nov 2026. Rage of the Storm 280604: 102-154, speed 3.60, +16 Str +15 Sta, Equip +10% Stormstrike damage
# (the 28 Oct reading was 3.20 speed, +15 Sta +12 Int). Bonebiter 6830: 105-159, speed 3.40, +20 Str +10 Sta.
WEAPONS_40 = {
    "Rage of the Storm": dict(weapon_dps=35.56, weapon_speed=3.6, gear=dict(str=16, sta=15), ss_item_bonus=0.10),
    "Bonebiter": dict(weapon_dps=38.82, weapon_speed=3.4, gear=dict(str=20, sta=10), ss_item_bonus=0.0),
}

def scenario_40(weapon="Rage of the Storm", imbue="rockbiter", talents=None):
    w = WEAPONS_40[weapon]
    gear = dict(GEAR_40)
    for k, v in w["gear"].items():
        gear[k] = gear.get(k, 0) + v
    return Scenario(level=40, weapon_dps=w["weapon_dps"], weapon_speed=w["weapon_speed"], gear=gear,
                    talents=dict(SHEET_TALENTS[40] if talents is None else talents), imbue=imbue,
                    ss_item_bonus=w["ss_item_bonus"])

# 3 Dec 2026: level 50. Talents = the sheet's 41 points at 50: the level-40 set, Improved Healing Wave 2 (41-42, no
# term), Water Shield (43, Scenario.shield), Flurry 5/5 (44-46), Mental Quickness 2/2 (47-48; WCLBox calls it Mental
# Agility), Maelstrom Weapon 2/5 (49-50). Rage of the Farseer comes at 51 and is not in the band.
SHEET_TALENTS[50] = dict(SHEET_TALENTS[40], flurry=5, mq=2, mw=2)
# Gear = what Braedyn wore on 2 Dec 2026 at level 41 (RoadToSixty.lua gear list), weapon aside: Electromagnetic Gigaflux
# Reactivator, Archmagister's Faceted Pendant, Executioner Mantle, Civinad Robes, Sentinel Girdle of the Gorilla (+7 Str
# +7 Int), Infiltrator Pants of the Tiger (+9 Str +9 Agi), Renewing Footpads, Branded Leather Bracers, Seawolf Gloves,
# Seal of Wrynn, Purified Ring, Drape of Shifting Energy; nothing from the two trinkets and the totem. Stats from
# weights/tooltips/2026-11-30.json and three live tooltips of 3 Dec (the two green suffixes, Worgenbane Talisman).
GEAR_50 = dict(str=30, agi=15, sta=22, int=48, spi=40, ap=54, sp=26)
# Bigger Rock on Bigger Stick 112-168, speed 3.40, +14 Str: the one two-hander of the sheet's ladder that is a quest
# reward before 50 (chapter 43). "46 dps drop" = Princess Theradras' Scepter's dps; its speed was not read.
WEAPONS_50 = {
    "Bigger Rock on Bigger Stick": dict(weapon_dps=41.18, weapon_speed=3.4, gear=dict(str=14)),
    "46 dps drop": dict(weapon_dps=46.47, weapon_speed=3.4, gear=dict()),
}

def scenario_50(weapon="Bigger Rock on Bigger Stick", imbue="windfury", shield="water", talents=None, level=50,
                hotfix=True, gear_scale=1.0):
    """Level 50 as Braedyn plays it: Windfury Weapon (his decision of 11 Nov), Water Shield (the sheet), the 1 Dec hotfix."""
    w = WEAPONS_50[weapon]
    gear = {k: v * gear_scale for k, v in GEAR_50.items()}
    for k, v in w["gear"].items():
        gear[k] = gear.get(k, 0) + v
    return Scenario(level=level, weapon_dps=w["weapon_dps"], weapon_speed=w["weapon_speed"], gear=gear,
                    talents=dict(SHEET_TALENTS[50] if talents is None else talents), imbue=imbue, shield=shield,
                    drink_mult=1.25 if hotfix else 1.0, mob_damage_mult=1.2 if hotfix else 1.0)

def band_scenarios():
    return {
        10: Scenario(level=10, weapon_dps=8.33, weapon_speed=2.7,
                     gear=dict(str=1, spi=1),                                   # Coldridge Hammer, rest statless
                     talents=dict(md=1)),                                        # first point: Mental Dexterity
        15: Scenario(level=15, weapon_dps=11.21, weapon_speed=3.3,
                     gear=dict(str=3, agi=2, sta=8, int=2),                      # Mountaineer's Greataxe, Bingles' gloves, Robe of the Keeper
                     talents=dict(md=3, ts=3)),
        20: Scenario(level=20, weapon_dps=19.71, weapon_speed=3.5,
                     gear=dict(str=26, agi=24, sta=14, int=6, spi=16, ap=18),    # Smite's Hammer + the Deadmines/HoT set in the guide
                     talents=dict(md=3, ts=5, sf=1, ak=2)),
        # 1 Nov 2026: bands 25 and 30 added for the 23-31 chapters (Blackfathom, Stockade, Gnomeregan, Razorfen Kraul).
        # Gear sums from weights/tooltips/2026-11-01.json. 11 Nov 2026: talents now the sheet's (25: Elemental Weapons 3,
        # Anticipation 1, Stormstrike; 30: + Flurry 2, Improved Stormstrike 1); they were md 3 ts 5 sf 1 ak 2 (+ ew 3 at 30).
        25: Scenario(level=25, weapon_dps=19.71, weapon_speed=3.5,
                     gear=dict(str=25, agi=22, sta=10, int=8, spi=15, ap=18, sp=5),  # Smite's, Defias Armor/Belt, Gold-flecked, Deepgrave,
                     talents=dict(SHEET_TALENTS[25])),                                # Loch Walkers, Bravo's, Spiritwraith, both rings, Choker
        30: Scenario(level=30, weapon_dps=22.88, weapon_speed=3.3,
                     gear=dict(str=26, agi=12, sta=30, int=8, spi=19, ap=18, sp=25),  # Twilight Maul, Defender's Helm, Naga Gloves, Bands of
                     talents=dict(SHEET_TALENTS[30])),                                # Serra'kis, Thresher Cape + the rest of the 25 set
        # 11 Nov 2026: level 40, Rage of the Storm + Rockbiter (the model's pick, see the tables this file prints).
        40: scenario_40(),
        # 3 Dec 2026: level 50 (see scenario_50). weights/profiles.py BANDS stops at 40, so the guide tooling does not use it.
        50: scenario_50(),
    }

def with_imbue(sc, imbue, frac=None):
    s2 = copy.deepcopy(sc); s2.imbue = imbue; s2.rockbiter_frac = frac
    return s2

def optimum(sc):
    """(kills/hour, verbose dict) at the kill-speed optimum policy."""
    k, n, ls = best_policy(sc)
    s2 = copy.deepcopy(sc); s2.policy_shocks, s2.policy_ls = n, ls
    return k, kills_per_hour(s2, verbose=True)

def compare_row(label, sc):
    k, v = optimum(sc)
    return (f"   {label:46s} kills/h {k:6.1f}  fight {v['T']:4.1f}s  white {v['white_dps']:5.1f} (Windfury {v['wf_dps']:4.1f})  "
            f"AP {v['ap']:4.0f}  Stormstrike {v['ss_dmg']:3.0f} x{v['n_ss']:.1f}  ES {v['es_dmg']:3.0f} x{v['shocks']:.1f}")

if __name__ == "__main__":
    for lvl, sc in band_scenarios().items():
        shield_name = "Water Shield" if sc.shield == "water" else "Lightning Shield"   # 3 Dec 2026: band 50 carries Water Shield
        for pol in ("max", "best"):
            if pol == "max":
                w, kph = weights(sc, optimise_policy=False)
                v = kills_per_hour(sc, verbose=True)
                print(f"\n=== Level {lvl} === policy: shock every 6 s + {shield_name}")
            else:
                w, kph = weights(sc, optimise_policy=True)
                s3 = copy.deepcopy(sc); s3.policy_shocks, s3.policy_ls = w["_policy"]
                v = kills_per_hour(s3, verbose=True)
                print(f"--- Level {lvl} --- policy: kill-speed optimum = shocks/fight {w['_policy'][0]}, {shield_name} {w['_policy'][1]}")
            print(f"   kills/h {kph:.0f}  fight {v['T']:.1f}s  white dps {v['white_dps']:.1f}  AP {v['ap']:.0f} "
              f"(Rockbiter {v['rockbiter']:.0f})  crit {v['crit']:.1f}%  ES {v['es_dmg']:.0f} x{v['shocks']:.1f}/fight  "
              f"pool {v['pool']:.0f}  fights/drink {v['k']:.1f}  fight-share {v['cycle_fight_share']:.2f}  heal mana/cycle {v['heal_mana_cycle']:.0f}")
            print("   naked+gear: Str %.0f Agi %.0f Sta %.0f Int %.0f Spi %.0f" % (v['Str'], v['Agi'], v['Sta'], v['Int'], v['Spi']))
            print("   " + "  ".join(f"{k}={w[k]:.2f}" for k in ["wdps", "str", "ap", "int", "agi", "spi", "sta", "sp", "exp", "hitpct", "critpct", "mace_bonus"]))
    bands = band_scenarios()
    print("\n##### imbue: Rockbiter vs Windfury on the band's scenario (kill-speed optimum policy) #####")
    print("   growth = how far the imbue's AP has grown inside its rank: model = linear to the next rank, floor = the passive")
    print("   aura's base value, max = the level-60 tooltip value")
    for lvl in (30, 40):
        for imbue in ("rockbiter", "windfury"):
            for frac, lab in ((None, "model"), (0.0, "floor"), (1.0, "max")):
                print(compare_row(f"L{lvl} {imbue:9s} growth {lab}", with_imbue(bands[lvl], imbue, frac)))
    print("\n##### level 40 weapon: Rage of the Storm vs Bonebiter (sheet talents, kill-speed optimum policy) #####")
    for imbue in ("rockbiter", "windfury"):
        for weapon in WEAPONS_40:
            print(compare_row(f"{weapon} + {imbue}", scenario_40(weapon, imbue)))
            no_ss = dict(SHEET_TALENTS[40], ss=0, iss=0)
            print(compare_row(f"{weapon} + {imbue}, no Stormstrike", scenario_40(weapon, imbue, no_ss)))
    print("\n##### level 40 weights by weapon and imbue (AP = 1, kill-speed optimum policy) #####")
    for imbue in ("rockbiter", "windfury"):
        for weapon in WEAPONS_40:
            w, kph = weights(scenario_40(weapon, imbue))
            print(f"   {weapon + ' + ' + imbue:30s} " + "  ".join(f"{k}={w[k]:.2f}" for k in ["wdps", "str", "int", "agi", "spi", "sp", "exp", "hitpct", "critpct"]))
    print("\n##### Windfury Totem next to the fight, with the imbue (13 Nov 2026; band 30 stands in for 32) #####")
    print("   totem AP 0 = extra attack with no bonus, 95 = the rank-1 tooltip value; the totem's mana is not charged")
    for lvl in (30, 40):
        for imbue in ("rockbiter", "windfury"):
            k0 = optimum(with_imbue(bands[lvl], imbue))[0]
            row = []
            for tap in (0.0, 95.0):
                s2 = with_imbue(bands[lvl], imbue); s2.wf_totem_ap = tap
                k1 = optimum(s2)[0]
                row.append(f"totem AP {tap:2.0f}: {k1:6.1f} ({100 * (k1 / k0 - 1):+.1f}%)")
            print(f"   L{lvl} {imbue:9s} no totem {k0:6.1f}   " + "   ".join(row))

    # 3 Dec 2026: the level-50 band. Braedyn shocks on cooldown ("Every cooldown"), so that row is the one his Pawn
    # numbers are read from; Spirit is held at 1 in his scale by his word whatever this prints.
    def row50(label, sc, policy=("max", True)):
        s2 = copy.deepcopy(sc); s2.policy_shocks, s2.policy_ls = policy
        w, kph = weights(s2, optimise_policy=False)
        v = kills_per_hour(s2, verbose=True)
        print(f"   {label:58s} {kph:6.1f}  " + "  ".join(f"{k}={w[k]:5.2f}" for k in ["wdps", "int", "agi", "spi", "sp", "hitpct", "critpct"])
              + f"  | fight {v['T']:4.1f}s  bolts {v['n_lb']:.2f}  crit {v['crit']:4.1f}%")
    b50 = scenario_50()
    print("\n##### level 50 (3 Dec 2026): Bigger Rock on Bigger Stick, Windfury Weapon 3 (220 AP, estimated), sheet talents, #####")
    print("##### the gear worn on 2 Dec (Str 30 Agi 15 Sta 22 Int 48 Spi 40 AP 54 SP 26), 1 Dec hotfix; kills/h, weights (AP = 1) #####")
    print("   -- shield and shock policy")
    row50("Water Shield, shock on cooldown  <- his Pawn row", b50)
    row50("Water Shield, one shock per fight", b50, (1, True))
    row50("Water Shield, no shock", b50, (0, True))
    row50("Lightning Shield, shock on cooldown", scenario_50(shield="lightning"))
    row50("Lightning Shield, one shock per fight", scenario_50(shield="lightning"), (1, True))
    row50("no shield kept up, shock on cooldown", b50, ("max", False))
    print("   -- imbue (the level-50 values of Windfury 3 and Rockbiter 6 are estimates)")
    row50("Windfury 3 at its tooltip value (315)", with_imbue(b50, "windfury", 1.0))
    row50("Rockbiter (rank of 44, model growth)", with_imbue(b50, "rockbiter"))
    row50("Rockbiter at its rank floor (365, estimated)", with_imbue(b50, "rockbiter", 0.0))
    print("   -- Maelstrom Weapon and the levels after 50")
    for pts in (0, 2, 5):
        row50(f"Maelstrom Weapon {pts}/5 at 50", scenario_50(talents=dict(SHEET_TALENTS[50], mw=pts)))
    s54 = scenario_50(talents=dict(SHEET_TALENTS[50], mw=5), level=54); s54.rotf = True
    row50("level 54: Maelstrom Weapon 5/5, Rage of the Farseer", s54)
    row50("level 54, one shock per fight", s54, (1, True))
    print("   -- uncertain inputs")
    for scale in (0.5, 1.5):
        s2 = scenario_50(); s2.lb_coef_scale = scale
        row50(f"Lightning Bolt spell damage share x{scale}", s2)
    row50("armour stats x1.3 (better gear by 50)", scenario_50(gear_scale=1.3))
    row50("46 dps drop in place of the quest mace", scenario_50(weapon="46 dps drop"))
    for d in (1, 2, 3):
        s2 = scenario_50(); s2.mob_level_delta = d
        row50(f"mobs +{d} level{'s' if d > 1 else ''}", s2)
    row50("without the 1 Dec hotfix", scenario_50(hotfix=False))
    s2 = scenario_50(); s2.from_behind = True; s2.mob_dps_per_level = 0.0; s2.mob_level_delta = 2
    row50("in a group: behind the mob, no damage taken, mobs +2", s2)
    print("   -- levels 43-48: Water Shield from 43, the sheet's talents of that level, same gear and mace (his 43-49 Pawn row)")
    for lvl, fl, mq in ((43, 2, 0), (45, 4, 0), (48, 5, 2)):
        t = dict(SHEET_TALENTS[40], flurry=fl, mq=mq)
        row50(f"level {lvl}, Water Shield, shock on cooldown", scenario_50(talents=t, level=lvl))
        row50(f"level {lvl}, no shield kept up", scenario_50(talents=t, level=lvl), ("max", False))
    for d in (1, 2):
        s2 = scenario_50(talents=dict(SHEET_TALENTS[40], flurry=4), level=45); s2.mob_level_delta = d
        row50(f"level 45, mobs +{d}", s2)
    print("   -- level 40 as he plays it now (Bonebiter, Windfury Weapon, Lightning Shield), with the 1 Dec hotfix")
    s40 = scenario_40("Bonebiter", "windfury"); s40.drink_mult, s40.mob_damage_mult = 1.25, 1.2
    row50("level 40, shock on cooldown", s40)
    row50("level 40, one shock per fight", s40, (1, True))
