# Storm Split — Vision

What the game is growing into (user direction, 2026-09-28). `UPGRADES.md` covers the towers;
this covers scale, difficulty and modes. Build toward it; don't paint the code into a corner.

## Open and chaotic co-op

- **Up to ~10 players** in one match, all building and fighting on the same map. The more
  players, the more enemies — it should feel open and chaotic, not like a solo game with
  spectators.
- **Difficulty levels.** The current balance is **Easy** — the baseline. Harder levels scale
  enemy **density** (more enemies in the same time) and **troop difficulty** (tougher enemy
  tiers show up sooner), plus HP, speed, income and the Fence. Numbers live on the spreadsheet's
  `Difficulty` sheet.
- **Player-count scaling** on top of difficulty: every extra player adds enemy density, a bit
  of HP, and starting cash to the shared pot (spreadsheet `Tuning`, CO-OP).

## Battle modes (built in phase 7: Camp Clash, Bone Rush)

**Team battle.** Two or three teams, each with its own side of the map and its own track.
Players can cross onto other sides, but can only build towers on their own team's side.
Teams attack each other's towers; the focus is surviving longer than the other teams.

**Battle royale.** Every player for themselves. Winner is whoever gets the most **Bones**
(take-downs credited to their towers).

**Competitive and ranked (Jovan, 2026-10-02; DECISIONS #139).**
Mastery perks stay on in competitive modes; other perks may be buffed so a money advantage
isn't too big (maxed players are the audience). Ranked uses a **Clash Royale-style trophy
system**: the word **Trophies** is reserved for it (take-downs are **Bones**).

**As built (phase 7, 2026-10-08; playtested solo in Studio, DECISIONS #208–#243).**
- **Camp Clash (team battle):** 2 or 3 camps, each on a copy of the track, joined by a
  crossing strip; build only in your camp; same dinos per camp, rounds in lockstep. Hunters
  raid by shooting rival towers to Trampled (×0.35) and shoot rival hunters (×0.5, Camo Cover
  3 s on respawn). A camp is out at Fence 0. Last camp wins; Final Stampede after round 40.
- **Bone Rush (battle royale):** a camp each (2–10); most Bones wins; ends at ≤1 alive or
  round 40; the last alive gets +10% Bones.
- **Casual / Ranked** in one server (Ready on the home screen). Ranked: Entry fee 15 Amber
  into the Amber Hoard (Camp Clash: winners split; Bone Rush 72/23/5), saved escrow with
  refunds, Trophies (±30; Bone Rush by placement), 8 arenas with floors and a first-reach
  cosmetic, a Trophy board. Unpublished it runs as Practice Hunt.
- **Fairness:** perk parity between heroes within 15% (exporter); the maxed-vs-new edge is a
  report, not a cap (#235).

**Match length, joiners, strength gap (Jovan, 2026-10-09; built in Phase 8 batch 2, #249–#270).**
- **How long a match lasts.** Every round has fewer, tougher dinos (same fight, less time).
  | Mode | Rounds | Round 40 at | Then | Hard ceiling |
  |---|---|---|---|---|
  | Solo / co-op | all 40 | ~34 min | victory | 30–40 min (no clock) |
  | Casual Camp Clash | every 3rd (1, 4 … 40) | ~12 min | Final Stampede | 15:00 clock |
  | Casual Bone Rush | every 3rd | ~12 min | match ends | 15:00 clock |
  | Ranked Camp Clash | every 2nd (2, 4 … 40) | ~17.4 min | Final Stampede | 30:00 clock, overtime included |
  | Ranked Bone Rush | every 2nd | ~17.4 min | match ends | 30:00 clock |
  Skipped rounds still pay the cash you'd have earned. Hero abilities recharge twice as fast.
- **No ties.** Every queue uses one tie-break chain (Fence, Bones, damage, clear time, then a
  coin flip seeded by the match), and the results say what decided it.
- **Joiners.** Ranked seats lock when the match starts; nobody joins mid-match. Casual
  battles seat late joiners up to round 30 (Camp Clash: the camp with the fewest hunters;
  Bone Rush: a spare plot with the lowest standing Bones and the best standing Fence). Co-op
  keeps drop-in. Every joiner gets catch-up cash (what they missed × 1.1) so they help their
  camp and can still fight for a placing; they're never staked or ranked.
- **The strength gap is intended.** Competitive is for maxed players, like Clash Royale's
  level-based trophy road. Quick play keeps the gap on purpose: a new player who meets a
  maxed hunter of another class should think "I need to unlock that one". Power is never
  levelled in either queue; only perk parity *between heroes* is kept.
- **Needs publishing:** real Entry fees and saved Trophies, the world boards, 10 real players'
  load. A lobby place with cross-server matchmaking by Trophies comes after publishing
  (phase 8, #240).

## Theme: Dino Hunters (user, 2026-09-29)

The game is **Dino Hunters**. Enemies are dinosaurs; the player is a dinosaur hunter; towers,
weapons and abilities are hunting gear. The permanent currency is **Amber** (was Storm
Cores). Chosen from the user's research on Roblox metas (brainrot rejected as played out;
germs, weather, slime, asteroids, candy considered).

**Each tier is its own species**, and a dino doesn't turn into a different enemy when hit:
it **shrinks one size** (same species, lower stats) until it's gone at its smallest size.

| Tier | Species | Notes |
|---|---|---|
| 1 | Compy | tiny, one size |
| 2 | Raptor | |
| 3 | Pachycephalosaurus | |
| 4 | Ankylosaurus | armoured |
| 5 | Gallimimus | fast |
| air | Pteranodon | flying |
| boss | Triceratops | ground boss |
| boss | T-Rex | ground boss (the finale) |

Towers: Hunting Blind (Scout), Longshot Perch (Sniper), Mortar Pit (Grenadier), Tranq
Station (Chiller; slow = tranquilizer darts), Supply Camp (Quartermaster). Heroes: Tracker
(pistol), Big Game Hunter (rifle), Brush Beater (shotgun). Abilities: Tracking Dart (was
Mark), Rally Cry (Overdrive), Flare Strike (Airburst).

**Build order (user):** step 1 reskin — names, colours, dino shapes, the shrink rule, balance
kept. Step 2 combat — below.

### Step 2: the dinos fight back (built 2026-10-01, headless-tested, not yet playtested; see `RECAP.md`)

- Dinos **bite** towers and players within reach as they walk the track. **Mid and high
  tiers also have ranged / projectile attacks**; the higher the tier, the deadlier. Smaller
  sizes hit softer.
- **Players have 100 health** and heal a flat **25** for every round cleared. Death =
  respawn after Respawn time.
- **Towers have health.** At 0 a tower is **knocked out until repaired**: it stops working
  but keeps its upgrades. Players repair towers from the tower's upgrade menu, for cash.
- More ways to heal and protect: a new **healer hero class** (Field Medic, with a healing
  ability), a new **healing tower** (Field Hospital), and a new **support tower** (Armory)
  that gives towers and players in its radius damage resistance.

## Amber economy (user, 2026-09-29; was "Storm Cores")

Cores are the permanent currency: they buy tower and hero unlocks and hero mastery.
Mastery 10 and 15 give small ability perks, sized to stay fair in the battle modes
(`HEROES.md` "Mastery"); hero XP is per match and never saved.

**Casual modes (no buy-in, only pay out):**
- Solo: pays only for **clearing a track** — Easy 50, Normal 100, Hard 150, Chaos 200. Each
  track is its own level with its own rewards.
- Multiplayer: losers get a flat **5**; winners get more (co-op: the clear reward above).
- Casual battle royale: 1st gets a lot, 2nd a decent amount, 3rd slightly more than
  participation (numbers TBD).

**Competitive modes (stakes):** every player pays a **10–20 Core buy-in** into a pot.
- Team modes: the pot is split among the winning team.
- Battle royale: 1st gets **72%**, 2nd **23%**, 3rd **5%** of the pot, each rounded down.
- Competitive always pays more than the casual version.

**Unlocks (Cores):** everyone starts with the Pistol hero and the Scout, Sniper and
Grenadier towers. Other heroes and towers — Chiller, Quartermaster and everything added
later — are bought with Cores. You can only place towers you own, but you can pay to
upgrade a teammate's tower of a type you don't own.

**The 4× towers and A/B/C upgrades (Jovan 2026-10-13; Phase 9, built and released
2026-10-20).** Seven late-game towers at 400–600 Amber (Amber Resin Cannon, Raptor Pen,
Bone Totem, Spotter Blimp, Meteor Beacon, Volcano Vent, Ranger Station; 3,550 Amber for all
seven, 5,325 for every unlock in the game ≈ 30 h on Normal, #355). Every tower and hero path
has an **in-game A/B/C pick at tiers 4 and 5** (BTD6-plus build choice; no dead option, no
must-pick). Big tower moments **fire themselves** (no tower buttons; players stay busy with
the gun). Raider options mainly hit enemy hunters in battles but always do something real
to dinos. Details: `UPGRADES.md`, `HEROES.md`, `TOWERS_LATER.md` "As built".

**Daily Haul and Bounties (round 2, 2026-10-01; built, headless-tested, not yet playtested).**
They live on the **Hunt Board** (G, home screen only). All numbers are on the `Daily Haul`
and `Bounties` sheets and the REWARDS levers on `Tuning`.
- **Daily Haul** (the log-in reward): one claim per UTC day, 5 / 5 / 10 / 10 / 15 / 15 / 40
  Amber over seven days (100 a week), then it loops. A missed day pauses it; it never resets.
- **Bounties** (earned by playing matches): 3 daily (10 + 15 + 20 = 45 Amber) and 3 weekly
  (40 + 60 + 80 = 180 Amber). One free Swap per day and per week. A finished bounty is
  claimed on the Hunt Board; one left unclaimed is paid at the reset.
- **Logging in never beats playing.** The exporter refuses a sheet that breaks any of these:
  each Haul day is below the Easy clear reward; the Haul week is at most 2× the Easy clear;
  the daily bounties together are below the Easy clear; each weekly is below the Chaos
  clear and the weeklies together are at most the Chaos clear (DECISIONS #71).
- A perfect week adds up to 595 Amber (Haul 100 + dailies 315 + weeklies 180), of which
  only the Haul's 100 comes from logging in (DECISIONS #81).

**Overall player level, cosmetics and titles (round 4, 2026-10-02; built, headless-tested,
not yet playtested; DECISIONS #118–#124, #177–#187).** Separate from the hunter level and
saved: each match adds the hero XP of the rounds you cleared plus a clear bonus (10× the
Amber clear reward), won or lost; leavers get nothing. No cap ("infinite for now"); level n
→ n+1 costs 500 + 50(n−1), at most 10,000. In solo, take-downs count ×2 toward it; co-op is
unchanged. **Rewards are cosmetics and titles only, never gameplay power:** a common
cosmetic most levels 2–99, a rare one + a title every 10 levels to 100, legendary animated
sets + titles at 150 and 200, then a title every 50 levels. Equipped on the Profile screen
(P, Lobby only). A **level leaderboard** shows the top 50 across servers once the place is
published; unpublished it falls back to "This server".

## What the code needs for those modes

Some of this is cheap now and expensive later, so it's built early:

| Need | Status |
|---|---|
| Every tower knows who built it (owner) | ✅ phase 3c |
| Bones (take-downs) credited per player (leaderboard) | ✅ phase 3c |
| Difficulty and player-count scaling | ✅ phase 3c |
| Towers with HP that can be damaged and destroyed | ✅ Step 2 (dinos trample them and players repair them; players damaging towers comes with the battle modes) |
| Cash per team / per player instead of one pot | ✅ phase 7 (`Economy` per side, `Shared/Ledger`) |
| Map sides: build zones per team, several tracks | ✅ phase 7 (`Shared/Sides`, zone check in `Placement`) |
| Network scale for 10 players (ARCHITECTURE.md §7): clients move enemy copies locally | measure first with Studio's multi-client test |

## Phase 10: hunter bodies, Base Camp, AFK training, pets, skins, big Amber, store (Jovan, 2026-10-20)

Jovan said **"yes"** to the brainstorm below and added to it (verbatim in `DIRECTION.md`
"Phase 10 answers"). ~30 h on Normal to max out is right, and slow on purpose: impatient
players can get ahead with microtransactions. **Pay-to-win is acceptable**; competitive is a
"competitive mode" in a fun game, where people grind or pay to flex skins, pets, gun and tower
skins. Plan: `PLAN.md` "Phase 10"; calls `DECISIONS.md` #363–#390.

- **Hunter bodies:** each hunter class has its own Max HP and walk speed (body parity bar), plus
  **a melee and a grenade** of its own. PvP: ×0.5, no stun/knockback on hunters.
- **AFK-trained stats** (saved, account-wide, small, capped, on top of the class base): punching
  bag → melee reach (slightly, +20 %), treadmill → speed (+15 %), tonic/vitamin crafting →
  health (+10 %), throwing range → grenade range (+30 %). Full speed at the station in Base
  Camp, slower away; Amber or Robux finish a level. No AFK Amber.
- **Pets** from eggs (Amber; hatching sped up with Amber), rarities, fusing, one small support
  effect, die with their hunter, shown off in the pet pen.
- **Skins:** hunter, weapon and tower skins beside the existing cosmetics; towers and hunters
  stay readable.
- **Base Camp:** a walkable hub in the same place for now (the lobby place later), with player
  plots (decoration towers + pet pen), training stations, incubator, shop.
- **Bigger Amber numbers** (default ×100), every price and payout together.
- **Store:** Developer Products and Game Passes that buy time, Amber and cosmetics; same caps
  for everyone; live only once published.

**Built (2026-10-22, `RECAP.md` "Phase 10", #391–#420).** What changed from the sketch above:
Base Camp is the **Hunters' Outpost** with 10 **Campsites** (3 Display Towers, 3 decorations,
a Hatchling Pen); stations Raptor Dummy / Raptor Chase / Herb Kitchen / Coconut Toss; training
is **online only** (full at the station, half elsewhere in the game, nothing logged off); pets
have **six rarities up to Mythic** (Mud / Speckled / Golden eggs; egg timers do run offline);
Amber is **×1000** with K/M display; the store sells Amber packs, Hatch now, Finish this level,
skin bundles and three passes, all hidden until the ids are filled after publishing.

## Future ideas — brainstorm (Jovan, 2026-10-13) — GO given 2026-10-20, planned as Phase 10

Jovan wanted "some if not all of this"; on 2026-10-20 he said "yes" to all of it (above).

- **Pets** as support for hunters. A pet **dies with its hunter**, so in PvP nobody has to
  shoot two targets. Pets have **rarities**, can be **fused**, and can be **shown off**.
- **Eggs**: pets hatch from eggs; **Amber can speed up hatching**.
- **Base camp / social hub** where players "flex": towers set up as **decoration**, a
  **pet pen**, cosmetics on show.
- **AFK farming**: a stat system players can AFK-farm, or AFK-farm Amber (popular on Roblox).
- **Bigger Amber numbers**: raise Amber prices and payouts into huge "cash numbers" (also
  popular). Would mean rescaling every Amber price and reward together (the spreadsheet
  holds them all, and the exporter's "logging in never beats playing" checks must scale too).

Notes for whoever plans it: the hub is most likely its own place reached by teleport, which
only works once the game is published (like the lobby place in Phase 8); pets would be one
more saved collection in `Progression`/`Profile`; anything that affects combat must respect
PvP parity rules (pets support, never out-damage a hunter).

## World expansion (Jovan 2026-12-24)

8 maps (biomes incl. tropical/deep/icy ocean, winter = Ice Age), water towers + water hero, biome dinos, a boss per map rising in "mythicalness" from the Great T-Rex to the Kraken, a VFX/animation sweep, more heroes. Full vision + proposal: `WORLD.md`.
