# Dino Hunters: the world expansion (Jovan's vision 2026-12-24 + proposal)

Status: **vision recorded, proposal awaiting Jovan's OK on the ✋ items.** Nothing here is
built yet except where it says so. Today there is **one map** (Serpentine, a single
hard-coded track in `Shared/Track`).

## Jovan's direction (his words, condensed)

- **~8 maps**, each with its own track and obstacles (like BTD), all different environments:
  tropical forest, mountains, winter mountains, **two-plus ocean maps** (a tropical one and an
  icy one; Megalodon in "the deep ocean and tropical"), and more.
- **Water units:** water dinos, water towers and a **water hero**. One water tower per class:
  a **support boat** (speccable into support *or* damage), a **missile/cannon setup**, an
  **aircraft carrier** (the other damage type), and a **submarine** (damage, its own paths).
- **More dinos per biome.** Winter = **Ice Age** creatures (mammoths, saber-tooths… think the
  Ice Age films). Ocean = water reptiles and animals: the **icy ocean** uses animals of cold
  seas, the **tropical coast and deep ocean** use warm-water ones; Megalodon in both warm
  ones. The other biomes get one or two map-specific dinos; today's eight stay universal.
  Winter and ocean maps come **later in difficulty**, so they carry the special dinos.
  Keep adding more after release.
- **A boss at the end of every map**, health and difficulty scaling with the selected
  difficulty, getting **more mythical map by map**: from the **Great T-Rex** (a huge T-Rex,
  basically a big regular enemy) up to the **Kraken** (icy ocean's final boss). Cool attacks
  and animations.
- **Map 1 is easy for a new player on Easy, a challenge on Normal.**
- **An animation + VFX sweep** so the game feels more satisfying ("stimming"). Paid
  **detailed animated skins** too (from the Phase 10 answers).
- **Heroes:** build them all, one at a time (Trapper, Blaster, then the water hero).

## ✋ 1. The eight maps (order = difficulty)

| # | Map | Biome | Track and obstacles | Map-specific dinos | Boss |
|---|---|---|---|---|---|
| 1 | **Serpentine Plains** (today's map, re-dressed) | grassland | four snaking lanes, a few boulders | none (the eight universal) | **Great T-Rex** |
| 2 | **Jungle Run** | tropical forest | river crossing, giant trees that block line of sight | Spinosaurus (wades the river), Microraptor (gliding swarm) | **Titanoboa Queen** |
| 3 | **Ridge Pass** | mountains | switchbacks up a slope, a tunnel (dinos hidden inside), cliff ledges for towers | Pachyrhinosaurus (charger), Quetzalcoatlus (big flyer) | **Thunder Roc** |
| 4 | **Ashfall** | volcano | two tracks that merge, lava vents that block tiles | Pyroraptor (fast), Dimetrodon (heat-sail tank) | **Magma Dragon** |
| 5 | **Coral Coast** | tropical coast | a beach lane + a water lane, islands and piers | warm sea: Ichthyosaur, Elasmosaurus, Mosasaurus, Archelon, **Megalodon** | **Tidal Hydra** |
| 6 | **Frostfang Peaks** | winter mountains | icy switchbacks, an avalanche zone, frozen lake | Ice Age: Dire Wolf, Smilodon, Woolly Rhino, Glyptodon, Megaloceros, Teratornis, **Woolly Mammoth** | **Ymir, the Glacier Mammoth** |
| 7 | **The Abyss** | deep ocean | mostly water lanes around a sunken wreck, few platforms | warm deep: Dunkleosteus, Helicoprion, Kronosaurus, Liopleurodon, **Megalodon** | **Leviathan** |
| 8 | **Glacier Sea** | icy ocean | ice floes, frozen channels, a cracking ice sheet | cold sea: prehistoric giant penguin, Leopard Seal, Walrus, Narwhal, Steller's Sea Cow | **The Kraken** (final) |

You listed two ocean maps (tropical, icy) and also a deep ocean. This plan has all three; say if you'd rather fold the deep ocean into one of the others and add a land map (swamp, desert canyon).

## ✋ 2. The boss ladder (more mythical each map)

Every boss has a health pool and attacks that scale with the difficulty, an entrance
(camera shake, roar, the music changing), phases at 66 % and 33 % health, and its own animations.

1. **Great T-Rex:** a huge T-Rex. Stomp shockwave (stuns towers nearby), roar (speeds dinos).
2. **Titanoboa Queen:** a giant prehistoric snake. Coils round a tower to squeeze it, a lunge strike, sheds a skin that blocks shots.
3. **Thunder Roc:** a legendary storm bird (a flying boss). Lightning dives, wind gusts that push hunters back.
4. **Magma Dragon:** the first true myth. Fire-breath sweep, lava pools, flies between phases.
5. **Tidal Hydra:** three heads, each with its own health bar. Cut one off and two grow back unless you burn the stump. Water spouts.
6. **Ymir, the Glacier Mammoth:** a mountain-sized mammoth with a glacier on its back. Avalanches, freezes towers, ice-age dinos ride down on it.
7. **Leviathan:** a giant sea serpent. Dives under the map and rises anywhere, makes whirlpools that pull boats in.
8. **The Kraken:** the final boss. Tentacles grab towers and boats, ink that blinds towers, and it smashes the ice sheet.

## ✋ 3. Water rules (proposal)

- **Water maps have water lanes** (dinos swim them) and **water zones**. Water towers are placed only on water, land towers only on land, islands and piers.
- **Diving:** some sea dinos dive now and then. While under, only towers with **Sonar** can hit them: the Submarine, the support boat's Sonar path, and the water hero. This is new: a hidden-dino mechanic like BTD's camo. You turned camo down once (#407), so say yes or no.
- **Land dinos never enter water, and sea dinos never leave it.** Bosses can do both.

## 4. The water towers (one per class)

| Tower | Role | Path 1 | Path 2 | Path 3 |
|---|---|---|---|---|
| **Patrol Boat** | support *or* damage | **Gunboat** (deck gun, damage) | **Supply Barge** (income, repairs nearby towers) | **Sonar Skiff** (reveals divers, range aura) |
| **Coastal Battery** | missile / cannon | **Big Guns** (heavy shells, anti-armour) | **Rocket Rack** (missile salvos, splash) | **Flak Battery** (anti-air) |
| **Aircraft Carrier** | air damage (a 4× tower) | **Fighter Wing** (strafing runs) | **Bomber Wing** (carpet bombing a lane) | **Helicopter Deck** (choppers that hover and hunt divers) |
| **Submarine** | underwater damage | **Torpedo Tubes** (single target, pierce) | **Depth Charges** (splash, hits divers) | **Missile Sub** (surfaces, long-range missiles) |

Each gets six named tiers with A/B/C picks at 4 and 5, like every tower (UPGRADES.md style).

## 5. The water hero

**Spearfisher** (pneumatic speargun): it swims fast and has Sonar built in. Ability
**Riptide**: a current that drags dinos back along a water lane (bosses half). It works on
land maps too (Riptide becomes a short knock-back wave). Paths are planned when we reach the
water phase.

## 6. Build order (my recommendation)

| Phase | What | Why this order |
|---|---|---|
| **12** | Heroes: **Trapper**, then **Blaster** (HEROES_NEXT.md) | you said start now; they fit today's map |
| **13** | **VFX + animation sweep** (hit sparks, take-down bursts, Amber pops, muzzle flashes, ability effects, light screen shake with a setting, dino walk / attack / death animations, sounds) | it lifts everything that already exists, and every new dino, boss and map gets built to the new standard instead of being redone |
| **14** | **Map framework:** maps as data instead of one track; biome dressing; obstacles that block line of sight; map select + unlocks; a difficulty scale per map; boss framework; **Great T-Rex**; map 1 tuned (easy on Easy, a challenge on Normal) | everything after it needs this |
| **15** | Maps 2–4 (Jungle Run, Ridge Pass, Ashfall) + their dinos + bosses | land first: no new systems |
| **16** | **Water:** water lanes, swimming + diving, water placement, the 4 water towers, the **Spearfisher**, Coral Coast + The Abyss, warm-sea dinos, Tidal Hydra, Leviathan | the biggest new system |
| **17** | **Ice Age:** Frostfang Peaks + Glacier Sea, ice-age + cold-sea dinos, Ymir, **the Kraken** | last and hardest, as you asked |
| after | animated paid skins, more dinos after release | |

**Scale, honestly:** that's about 40 new creatures, 8 bosses, 4 towers, 3 heroes and 7 maps,
each needing Blender art and your approval of the previews. It's many weeks of work. It all
fits the current tools (spreadsheet, exporter, specs, Blender pipeline, Studio tester), and
I'll recap after each phase like before.
Publishing doesn't have to wait for this. The game can go live with Serpentine and get maps
in updates, which is how BTD grew. Your call.

## ✋ Questions for Jovan

1. The **map list and order** (table 1): OK? Keep three oceans, or two plus another land map?
2. The **boss ladder** (section 2): OK, or any swaps?
3. **Diving dinos** that only Sonar can hit: yes or no?
4. **Unlocking maps:** clear the previous map on any difficulty (my pick), or on Normal?
5. **Publish first** with one map and add the rest in updates, or wait for all of it?
