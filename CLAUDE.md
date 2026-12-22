# Dino Hunters

(Repo and folder still say `storm-split` / `~/Fortnite`, the working name before the
dinosaur theme.)

Co-op (2–10 player) dinosaur-hunting tower defense for **Roblox**, built solo by Jovan as a first game. BTD6-style towers
with three upgrade paths, splitting enemies, and one original twist: the player's weapon *is*
the hero — each weapon type grants an ability and levels on an in-round track and a permanent
mastery track.

Originally designed for Fortnite/UEFN; moved to Roblox because UEFN is Windows-only. The game
design in the PDF still holds; its UEFN-specific sections don't. Old UEFN material is in
`archive/uefn/` — don't use it.

## Files

- `Storm-Split-Design-Doc.pdf` — the game design
- `Storm-Split-Balance.xlsx` — every number. Source of truth.
- `ARCHITECTURE.md` — code structure, ownership rules, phase plan. **Read before changing code.**
- `DIRECTION.md` — how Jovan decides: his taste and past calls. Read before any design call.
- `GAUNTLET.md` — the multi-agent build loop (Director, Builder, Dino agent, Tester) and its rules.
- `RECAP.md` — what the loop built, what to playtest first, and the questions for Jovan.
- `DECISIONS.md` — design calls made while Jovan was away, for his review.
- `UPGRADES.md` — the approved vision for every tower's paths, tier names and abilities.
  Build tower mechanics to match it.
- `HEROES.md` — the approved hero design: free pick, three upgrade paths per hero about how
  the gun handles and fires. More heroes will be added later.
- `VISION.md` — scale and modes: ~10-player chaotic co-op, difficulty levels, and the
  battle modes Camp Clash (team battle) and Bone Rush (battle royale), Casual and Ranked.
- `SETUP.md` — Mac setup: Studio, Rokit, Rojo, MCP
- `src/` — Luau, synced into Studio by Rojo (`default.project.json`)
- `tools/export_constants.py` — spreadsheet → `src/shared/Config.luau`
- `tools/test/` — headless specs (`*.spec.luau`) and their Lune runner (`run.luau`)
- `tools/value.py`, `tools/threat.py` — balance models (tower value and pacing; dino threat)
- `tools/studio/mcp.py` — command-line access to Studio's built-in MCP server (playtests)

## Rules

1. **Never hand-edit `src/shared/Config.luau`.** Change the spreadsheet and re-export.
2. **No gameplay numbers in behaviour code.** They belong in the spreadsheet. Visual-only
   values (colours, part sizes) are fine inline.
3. **Server authoritative.** Clients request; the server validates and acts. Never trust a
   price, damage value or result sent from a client.
4. **One mutator per piece of state** — see the ownership table in ARCHITECTURE.md §4.
   Only `Enemies` touches enemies. Only `Economy` touches cash.
5. **Nothing spawns enemies directly.** Everything goes through `Enemies.enqueue()` and the
   capped queue.

## Commands

```bash
rojo serve                              # live-sync src/ into Studio
python3 tools/export_constants.py       # after any spreadsheet change
tools/check.sh                          # static type-check of src/ (luau-lsp via Rokit)
tools/test.sh                           # compile guard (tools/compile.luau) + headless specs (Lune) + audit
python3 tools/audit.py                  # spreadsheet vs UPGRADES/HEROES/DIRECTION/VISION + dead columns
```

On this Mac `/usr/bin/git` and `/usr/bin/python3` may fail on the Xcode licence; use
`/Library/Developer/CommandLineTools/usr/bin/` instead. No Excel licence: the user edits the
spreadsheet in Numbers and **Export To → Excel** (see SETUP.md). Claude can edit it with
openpyxl directly — the exporter always recalculates formulas itself (pycel, Excel rules),
so no Numbers step.
Verify every spreadsheet change by diffing `Config.luau`.

## Status

Phase 1 written and verified headlessly (map, enemies with splitting and the live cap, Scout
towers, 40-round wave runner, lives, HUD). Confirmed running in Studio 2026-09-28: enemies
follow the track and towers fire.

Phase 2: `Economy` (shared cash + lives), `Shop` (one validated RemoteFunction for
build/sell), build phase with a Start button. Buy/sell/income confirmed in Studio 2026-09-28.
The map starts empty; Starting cash (450) buys 2 Scouts or 1 mid-priced tower. Chiller and
Quartermaster are listed but not sold until their phase 5 behaviours exist.

Pads were dropped the same day at the user's request: towers go **anywhere off the track,
never overlapping**, placed with a ghost preview (`Shared/Placement` is the one rule, used by
the client ghost and enforced by the server). Confirmed in Studio 2026-09-28.

Phase 3 written 2026-09-28 and statically checked, not yet playtested: upgrade buttons in the
tower panel (crossover rule shared via `Shared/Upgrades`), cost added to the sell refund, tier
label, crown at tier 3 and glow at tier 5, and a `Range x` spreadsheet column so range paths
grow range.

Phase 3 playtested and confirmed 2026-09-28. Then the user asked for specialised, named
paths (attack speed, anti-armour, support…) instead of generic +% tracks: the approved design
is `UPGRADES.md`, tier names are in the spreadsheet (Tower Upgrades, column M) and shown in
the tower panel.

Phase 3b written 2026-09-28, not yet playtested: armour (no damage without a piercing
upgrade), boss flag, and the Scout/Sniper/Grenadier abilities — multi-shot, line pierce,
bonus vs armoured/bosses, mark, stun, knockback, burn patches, cluster bomblets, support
auras. Numbers are seeds in the spreadsheet; expect a tuning pass.

Phase 3b playtested 2026-09-28: cash flow good, "a little easy". The user set the scale
vision (`VISION.md`), and phase 3c was written the same day, not yet playtested:
difficulty levels on a new `Difficulty` sheet (Easy = the current baseline, Normal, Hard,
Chaos — HP, density, speed, promotion to tougher tiers, cash, lives), per-player scaling
(`Tuning`, CO-OP), tower owners, a Pops leaderboard, and owner-only selling.

Phase 3c playtested 2026-09-28 ("difficulty works"). Phase 4 written the same day, not
yet playtested: the player is the hero (design doc §02). Three weapon types (Precision,
Sustained, Ordnance), five named tiers each, bought with team cash under the tower crossover
rule; weapons are hotbar Tools; shots are validated and aimed server-side; abilities from
tier 2 — Mark, Overdrive, Airburst. Weapon reach/armour/air/splash and ability strength
are new Weapons-sheet columns.

Gunplay pass (user request): holding a weapon = first person with a crosshair (spread per
shot, hit/kill marker); panels or unarmed = third person with a free mouse; V toggles.
Shots send the camera ray and the server hits the in-range enemy nearest that ray, so
flying enemies are hittable.

Balance watch (design doc): the player must never out-damage their own towers — test round
25 with no towers bought.

Phase 4 v1 and first-person gunplay confirmed in Studio 2026-09-29 ("working perfectly").
The user then redesigned the hero (`HEROES.md`), written the same day, not yet playtested:
picking a hero is free (switch until Start, upgrades refunded); Pistol / Assault Rifle /
Shotgun each have three named upgrade paths about handling and fire modes, not damage;
magazines + reload, server-side recoil, semi/auto/burst, dual guns, pellets vs slug (damage
per shot is conserved across pellets), pierce, ricochet, burn/splash/knockback/mark rounds,
scope, Spin-Up, Belt Fed. Spreadsheet: `Heroes` and `Hero Upgrades` replace `Weapons`.

Hero redesign playtested and confirmed 2026-09-29. Then split hero select (H, by Start —
heroes only, closes on pick) from hero upgrades (U, bottom right) at the user's request:
choosing a hero must not show upgrades.

Phase 5 written 2026-09-29, not yet playtested: Chiller and Quartermaster are for sale.
Chiller chills enemies in range (slow, brittle damage amp, armour strip with Shatter,
lingering with Permafrost) and Freeze pulses hard stops; Quartermaster pays round income
(Yield, Storm Bank interest), drops chests players collect (Airdrop), and discounts upgrades
/ raises refunds for towers in range (Logistics). Also fixed: burning patches dealt no damage
since the hero redesign (Hazards.step was never called).

Camera rule (user, 2026-09-29, for PvP fairness): first person for everyone, always; third
person only while placing a tower, then snap back (gun re-equipped). Menus free the mouse via
Modal buttons instead of switching view. The V toggle was removed.

Phase 5 playtested 2026-09-29 (Chiller slow buffed; Dragon's Breath ignite reworked twice:
now a fire that passes to split children and ticks 35% of the shot). Studio-only K = +1000
cash for testing.

Levels (confirmed in Studio 2026-09-29): heroes +25% and towers +10% damage per
level, one level per 5 rounds cleared, banner + "Lv" on the HUD. Planned: hero XP from pops
drives levels instead (HEROES.md) — levels are already per player.

Phase 6 written 2026-09-29, not yet playtested: `Progression` saves Storm Cores, mastery
per hero and highest round (DataStore; session-only + "offline" status when unpublished, and
a failed load never overwrites a save); mastery badge on the leaderboard. Reworked the same
day to the user's Cores economy (`VISION.md`): solo pays only for a clear (Easy 50 / Normal
100 / Hard 150 / Chaos 200), multiplayer losses pay 5, winners the clear reward; everyone
starts with Pistol + Scout/Sniper/Grenadier; Rifle/Shotgun 75, Chiller 100, Quartermaster
150 Cores; you can only place towers you own but can upgrade anyone's. Competitive buy-ins
(10-20, pot split 72/23/5 in battle royale) come with the battle modes. Level 10/15 ability variants deferred (user choice).
Studio keys: K cash, J cores + unlocks (disables saving for that session), L knocks half the HP off the tower nearest you (Step 2 testing).

Home screen (user request, confirmed in Studio 2026-09-29): `Main` is now a match
loop — Lobby (home screen, no characters, host picks mode/track/difficulty, Play) → Building
→ Playing → result screen with Cores earned → board reset → Lobby. Unlocks, mastery and hero
picks survive the reset. Team Battle / Battle Royale show as coming soon.

Theme (2026-09-29): **Dino Hunters** — step 1 (reskin) written, not yet playtested: every
tier is its own dinosaur species that **shrinks** one size per emptied HP share instead of
splitting (total HP per species = the old split-chain HP, so balance is unchanged; bosses now
walk). Blocky dino models (`Shared/DinoLook`), hunting names for towers/heroes/abilities,
Amber currency, dirt-trail map. Title and currency live in `Shared/Theme`; internal keys
unchanged.

Step 2 + wide polish (gauntlet loop, 2026-09-30 → 10-01, Jovan away). It was statically
checked and headless-tested (130 specs, `audit.py --strict` 0, `threat.py` 0) but **never
playtested**. Dinos bite, and the mid/high tiers throw dodgeable projectiles with a warning
ring. Players have 100 HP and heal 25 per round. Towers have HP: at 0 they're **Trampled** and
need a repair from the tower panel. New: the Field Medic hero, the Field Hospital and the
Armory. The polish pass covers the Amber payout fix, a per-path audit, the readability and
theme fixes, and the threat model. Design calls are in `DECISIONS.md`; the summary is
`RECAP.md`.

Round 2 (gauntlet loop, 2026-10-01): a balance pass and the **Hunt Board**. Statically
checked and headless-tested (214 specs, `audit.py --strict` 0, `threat.py` 0, `value.py`
bars met) but **never playtested**. Balance (spreadsheet only, each change backed by
`tools/value.py`): Supply Camp upgrades now pay for themselves in about 7–10 rounds, and
the round-11, round-21 and round-31 difficulty cliffs are smoothed by previewing new species
a few rounds early; no cash multipliers changed. Hunt Board (G, home screen only): the
**Daily Haul** log-in calendar (100 Amber a week, never resets) and **Bounties** (3 daily,
3 weekly, one free Swap each), saved by `Progression` with pure rules in `Shared/Bounties`
and `Shared/Profile`; the exporter enforces "logging in never beats playing". A **Tester**
agent role was added to playtest in Studio through `tools/studio/mcp.py`; its first run
(PLAN T31) waits for Studio's "Enable Studio as MCP server" switch.

Round 3 (gauntlet loop, 2026-10-02, Jovan's direction in `DIRECTION.md`): the two leftovers
of Phase 6. Statically checked and headless-tested (245 specs, `audit.py --strict` 0,
`threat.py` 0, `value.py` no new findings) but **never playtested**. **Mastery ability perks:**
mastery 10 and 15 give each hero an ability perk, the stronger at 15 (Sticky Dart / Spare
Dart, Hunting Horn / Long Rally, Wide Flare / Smoulder, Far Reach / Stocked Kit), on the new
`Mastery Perks` sheet; the exporter enforces "15 beats 10" and a worth cap; the free first
upgrade (10) and cooldown −30% (15) stay. **Hero XP:** each hunter has their own level; a
cleared round banks 100 XP plus a take-down bonus of at most 15, banked only on the clear;
the level is never below the old every-5-rounds curve and never more than one above it;
towers stay on the old curve; XP is per match and never saved (`Shared/HeroXp`, `HEROES.md`).
Marks no longer stack: the stronger wins.

Round 4 (gauntlet loop, 2026-10-02 → 10-06, Jovan's answers in `DIRECTION.md`). Statically
checked and headless-tested (406 specs, `audit.py --strict` 0, `threat.py` 0, `value.py` bars
met) but **never playtested**. Renames (take-downs are **Bones**; Trophies reserved for
ranked), Linebreaker ×2, Hard starts with 850, bigger PLAY and Hunt Board row, softer boss
throws on towers; **one health pool per dino with pierce-through** (`Shared/SizeBreaks`) and
a notched boss bar; Chaos as a gun-skill mode; **small mastery perks** (6–19) and **hero tier
6**; a saved **overall player level** (`Shared/PlayerLevel`) with cosmetics and titles,
the Profile screen (P) and a level leaderboard (This-server fallback unpublished); and **four
new towers**, all on sale: Storm Coil, Falcon Roost, Tar Pit (on the track) and Harpoon
Ballista (Amber 300/200/250/300; Falcon Roost and Tar Pit can't be damaged). Summary in
`RECAP.md` "Round 4"; calls in `DECISIONS.md` #118–#206.

Studio playtests (2026-10-06 → 10-08, `PLAYTEST.md`): the Tester drove Studio through the
MCP. Run 1 (rounds 1–4: 35 pass, F1–F3) and Run 2 (27 pass, F4) closed T31/T38/T60/T70;
every fail is fixed.

Phase 7 (gauntlet loop, 2026-10-06 → 10-08): the battle modes, **Camp Clash (team battle)**
and **Bone Rush (battle royale)**. Built and headless-tested (587 specs, `audit.py --strict`
0) and **playtested in Studio solo with Studio-only stand-in camps** (Run 3: 41 pass, 2
cosmetic fails fixed in T86b; Run 4 re-checks T86b). Camps on copies of the track with build
zones and a crossing strip, lockstep rounds, raiding (hunters shoot rival towers to
Trampled), hunter vs hunter at ×0.5 with Camo Cover, elimination + spectate, Final Stampede
(overtime), Casual payouts, **Ranked** with an Entry fee into the Amber Hoard (saved escrow,
refunds; **Practice Hunt** when unpublished), Trophies with 8 arenas and a Trophy board, a
perk-parity bar. Not testable by the Tester: hunter-vs-hunter and second-player steps
(Jovan's Clients and Servers script, `RECAP.md` "Phase 7"); real stakes, saved Trophies and
world boards (need a published place). Calls: `DECISIONS.md` #208–#243.

Phase 8 "Ready to publish", batch 1 (2026-10-08): built and headless-tested (619 specs) and
**playtested in Studio** (Run 5: 23 pass, 0 fail). A publish checklist and multi-client guide
(`SETUP.md`); every Studio cheat behind `Shared/StudioOnly` (refused on a live server); saves
through `Shared/SaveStore` with retries and a **session lock** (`Shared/Profile`), specced
against a fake store; `value.py --battle` pacing report; **battle rounds 60 → 120 s** (battles
reached only round 9–11; now ~60–80 min, Jovan to confirm); Tectonic Slam damage ×24.76 → 34;
a Studio-only **stand-in hunter** for solo PvP tests, plus "Start at round N" and "Stand-ins
hold". Calls: `DECISIONS.md` #244–#248. N7 (release "Stand-ins hold" mid-battle) done.

Phase 8 batch 2, match length and joiners (2026-10-09 → 10-12, Jovan's 2026-10-09 answer in
`DIRECTION.md`): built and headless-tested (682 specs) and **playtested in Studio** (Run 7:
27 pass, F8 fixed; Run 7b: 9 pass, 0 fail). `Shared/Pace` + `Shared/BattleLoop`: every
round has fewer, tougher dinos (same effective HP, cash and Fence at stake), so co-op's 40
rounds take ~34 min; battles play every 3rd round (casual, round 40 at ~12 min) or every 2nd
(Ranked, ~17.4 min) with skipped income paid, then Final Stampede in Camp Clash until a hard
clock (15:00 casual, 30:00 Ranked); a tie-break chain so no result is a tie; Ranked seats
lock at the start, casual battles seat late joiners until round 30 with catch-up cash;
Ability tempo ×2; per-side live cap; battle Fence drains at most 4/s. Calls: `DECISIONS.md`
#249–#270; summary `RECAP.md` "Phase 8 batch 2". N15 (an out side logs "out" instead of its
peak) is accepted as a log-only tidy-up for the next Builder commit that touches `Battle`.

Phase 9, the 4× towers and A/B/C upgrades (2026-10-13 → 10-20, Jovan's 2026-10-13 answer in
`DIRECTION.md`; calls `DECISIONS.md` #274–#360; summary `RECAP.md` "Phase 9"): **built and
released**, 845 headless specs green, **playtested in Studio** (Run 8: 18 pass, F9 fixed;
Run 9: 17 pass, cut off by a usage limit, F10 fixed; Run 10: 13 pass after the F11 boot fix,
cut off after R10-15; Run 10b passed). What's in:
- **A/B/C picks** at tiers 4 and 5 of every tower and hero path (`Shared/OptionPick`, picks
  in match state, server-validated; hero tier 6 stays one capstone). 180 new B/C options on
  the existing paths (132 tower + 48 hero), plus the 4× towers' own; each held to
  `value.py --options`' bars (no dead option, no must-pick). Raider options (`PvP effect`)
  mainly hit enemy hunters, always with a dino effect.
- **The seven 4× towers**, all released (Amber / cash): Amber Resin Cannon (`Shared/Resin`,
  500 / 800), Raptor Pen (`Shared/Raptor`, 500 / 600), Bone Totem (`Shared/Totem`, 450 / 600),
  Spotter Blimp (`Shared/Blimp`, 400 / 600), Meteor Beacon (`Shared/Meteor`, 600 / 600;
  Extinction Event fires itself), Volcano Vent (`Shared/Vent`, 600 / 600) and Ranger Station
  (`Shared/Ranger` + `RangerPosts`, 500 / 600). Raptors and rangers are walkers
  (`Shared/Walker` + server `Walkers`): own counter outside the 130 dino cap, `Walker cap
  total` 96 → 24 per side (9 per camp in a 10-camp Bone Rush).
- **Co-op leak cap** (N22, #357): a non-boss leak costs at most a quarter of the starting
  Fence; build-phase HUD buttons hide while placing or setting posts (N23).
- **F11 boot crash** (`Server.Towers` over 200 top-level locals) fixed; `tools/test.sh` now
  runs `tools/compile.luau` (the real Luau compiler + a local-headroom check) first.
Studio aids: `firenow <TOWER>`, `fossils`, `walkers`, `charge`, `standinpick`.

Phase 10, bodies, kit, Hunters' Outpost, training, pets, skins, store (2026-10-20 → 10-22,
Jovan's answers in `DIRECTION.md` "Phase 10 answers"; calls `DECISIONS.md` #363–#420; summary
`RECAP.md` "Phase 10"): **built**, 967 headless specs green, **playtested in Studio** (Run 11:
8 pass, stalled; Run 12: 10 pass, F12 fixed; Run 13: 19 pass, F13/F14 fixed; Run 14: 17 pass,
F13b fixed except narrow windows; Run 15 running). What's in:
- **Big Amber ×1000** (`tools/amber_rescale.py`, save migration stamped `amberScale`,
  `Theme.formatAmber` K/M/B everywhere; exporter: every Amber cell a multiple of 1000).
- **Hunter bodies** (`Hunter Stats` sheet, `Shared/HunterStats`, parity bar ≤ 1.15) and a
  **melee (V) + grenade (C) per hunter** (`Hunter Kit` sheet, `Shared/HunterKit`, `Melee`,
  `Grenade`, server `Kit`; PvP ×0.5, no stun/knockback on hunters; raids rival towers like the gun).
- **Hunters' Outpost** (`Shared/Outpost`, server `Outpost`): the Lobby is a walkable camp, third
  person there only, 10 Campsites, docked home panel. **Training** (`Shared/Training`, server
  `Training`, `Training.client`): four account-wide stats at four stations, online only,
  Finish now 2,000 Amber a minute.
- **Eggs and pets** (`Pets`/`Eggs` sheets, `Shared/Pets`, server `Pets`, `Pets.client`): three
  eggs, six rarities, fusing, five pet species with one small effect each; hatch timers run in
  real time (#396).
- **Skins + decorations** (`Skins` sheet, `Shared/Skins`, `Shared/Decor`, `Counter.client`):
  hunter / weapon / tower-set skins, Display Towers, 7 Campsite decorations; `bestClear` saved
  for the Wanted Poster (#417).
- **Store** (`Store` sheet, `Shared/Store`, server `Store`): products + passes, idempotent
  receipts; ids blank until publishing, so it shows "The store opens when the game is published".
- **`Shared/SafeArea`** keeps every control clear of Roblox's top bar and chat window (F13/F13b).
Studio aids: `trainskip`, `studiopet`, `studioSkins`.

Next: Tester Run 15 → fixes if any. Then it waits on Jovan (`RECAP.md` "Phase 10", "What I
need from you"): a private publish per `SETUP.md` with the Store ids filled, the feel of the
kit / training / pets, his answers to the Phase 10 asks, his multi-client script, then T95/T96.

Phase 11, art pass (2026-10-26 → 11-11, `RECAP.md` "Phase 11", calls `DECISIONS.md` #421–#455): every model approved and its runtime written (1019 specs, Studio smoke tests); **waits on Jovan's Open Cloud key** to upload, then a Tester run with the art on.

## Open issues

- Leak cost is effective HP (BTD6-style); co-op non-boss leaks are now capped at 25% of the
  starting Fence (#357) — watch it in Run 10b and Jovan's play.
  Battle length is settled (batch 2): ≤ 15 min casual, ≤ 30 min Ranked, ~34 min co-op.
- Unlocking everything = 5,325,000 Amber (×1000) ≈ 29.8 h on Normal: Jovan confirmed the pace.
- Windows under ~540 px wide: Start / H / M now drop under Roblox's chat window and are
  clickable end to end (#470). On small portrait windows (e.g. 375×667) an open shop panel may
  cover them (it closes with its key and X). Check on a real phone after publishing.
- Scout Range path has range *and* its old damage/rate boosts — likely too strong; trim.
- Folder is still named `~/Fortnite`.
