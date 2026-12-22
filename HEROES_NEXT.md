# Next heroes — proposal for Jovan (2026-12-22, NOT built)

You asked for more heroes. The four we have cover **precision** (Tracker), **sustained fire**
(Big Game Hunter), **close range** (Brush Beater) and **support** (Field Medic). These two fill
the gaps: **control** and **explosives**. Both follow the HEROES.md rules: three paths of six
tiers, upgrades change *how the gun handles and fires* (never raw damage), A/B/C picks at tiers
4–5 (drafted after you approve, like the others), ability on F from the start, own body, melee
(V) and grenade (C). PvP: kit ×0.5 vs hunters, never a stun, slows capped at 30 % for 2 s.

Tiers in *italics* change how the gun fires.

---

## 5. Trapper (crossbow) — Control · ability **Snare Line**

**Role:** stops dinos where the team wants them. Low damage per second, the best
crowd control in the game. Strong with Mortar/Grenadier splash towers, weak alone.

**Gun:** heavy crossbow. Semi, 1 bolt then a 1.1 s reload. Each bolt pierces 1 dino.

**Ability — Snare Line (F, 22 s):** lays a 12-stud wire across the track where you aim. The
first dinos to cross are **held for 1.5 s** (up to 6 dinos; bosses 0.5 s; flyers fly over).
Lasts 10 s or until it has held 6. Against hunters: a 30 % slow for 2 s, never a hold.

| Path | Focus | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|
| **Bolt Work** | handling | Waxed String | Cranequin | *Repeater* | Lever Latch | *Twin Prod* | *Bolt Storm* |
| **Broadheads** | special bolts | Fletching | Barbed Heads | *Tether Bolt* | Bone Splitter | *Through and Through* | *Pin Cushion* |
| **Snares** | ability | Strong Wire | Spare Coils | *Double Line* | Jaw Wire | *Pit Snare* | *Net Field* |

Waxed String: reload ×0.8. Cranequin: bolts fly 40 % faster and further. **Repeater:** a
5-bolt magazine, semi-auto. Lever Latch: fires 20 % faster. **Twin Prod:** each shot fires 2
bolts side by side. **Bolt Storm:** full auto while the magazine lasts, reload ×0.5.
Fletching: half the spread. Barbed Heads: bolts pierce 3. **Tether Bolt:** a hit pins the
dino in place 0.8 s (bosses 0.25 s; 4 s cooldown per dino so it can't be held forever).
Bone Splitter: bolts pierce armour. **Through and Through:** a bolt goes through every dino in a line.
**Pin Cushion:** a dino hit by 3 bolts within 2 s is pinned 1.5 s.
Strong Wire: holds 30 % longer. Spare Coils: cooldown ×0.75. **Double Line:** 2 charges.
Jaw Wire: held dinos can't bite or throw. **Pit Snare:** the wire also catches low flyers
(Pteranodon tier and below; held 0.75 s). **Net Field:** the wire becomes a 10-stud net for
6 s: everything in it moves 50 % slower and up to 8 are held 1.5 s.

**Body:** 90 HP, speed 18 (fastest; parity score 1.074, inside the 1.15 band).
**Melee (V) — Hatchet:** 3 dmg, 0.6 s swing, 6 studs.
**Grenade (C) — Bola:** 6 dmg, wraps up to 3 dinos within 6 studs: 60 % slower for 2 s.

**Why it's fun:** one good Snare Line at a corner saves a run, and it's the first hero
whose ability changes *where* the fight happens. **Risk:** too much hold time can
trivialise rounds; held time has hard caps per dino and bosses take a quarter, to be checked
with value.py/threat.py before release.

---

## 6. Blaster (break-action grenade launcher) — Explosives · ability **Blasting Charge**

**Role:** swarm clearer. Lobbed shells hit a 6-stud area. Weak against single big targets
and **can't hit flyers** until the Shells path gets airburst.

**Gun:** break-action launcher "the Thumper". 1 shell, 1.2 s reload, lobbed arc (aim
higher for range), 6-stud splash, damage per dino a bit under the Field Medic's carbine.

**Ability — Blasting Charge (F, 28 s):** throws a lit charge that blows after 2 s: a
14-stud blast that **knocks every dino caught down one size** (bosses take half). Against
hunters: ×0.5 damage, no knockback.

| Path | Focus | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|---|
| **Breech** | handling | Greased Hinge | Bandolier | *Drum Loader* | Quick Hinge | *Thumper Burst* | *Endless Drum* |
| **Shells** | special shells | Frag Casing | Sticky Shells | *Airburst Fuse* | Shaped Charge | *Scatter Shells* | *Quake Shell* |
| **Fuse** | ability | Short Fuse | Extra Sticks | *Spare Charge* | Wide Blast | *Rockslide* | *Mountain Mover* |

Greased Hinge: reload ×0.8. Bandolier: reload ×0.7 more, shells fly further. **Drum
Loader:** a 6-shell drum, semi-auto. Quick Hinge: fires 20 % faster. **Thumper Burst:** each
click fires 3 shells. **Endless Drum:** the drum reloads one shell at a time while firing, so it
never stops. Frag Casing: splash 6 → 8 studs. Sticky Shells: shells stick to the dino and blow
0.5 s later (no more missing moving targets). **Airburst Fuse:** shells burst in the air, so
they hit flyers. Shaped Charge: splash pierces armour. **Scatter Shells:** each blast throws
3 bomblets. **Quake Shell:** a direct hit staggers dinos within 4 studs 0.5 s (bosses ignore).
Short Fuse: blows after 1.2 s. Extra Sticks: cooldown ×0.75. **Spare Charge:** 2 charges.
Wide Blast: blast radius ×1.5. **Rockslide:** the blast leaves rubble for 6 s that slows 40 %.
**Mountain Mover:** knocks dinos down **two** sizes and pushes bosses back 5 studs.

**Body:** 120 HP, speed 14.5 (slowest, toughest; parity 1.035, inside the band).
**Melee (V) — Shovel Smack:** 4 dmg, 0.9 s, 6 studs, knocks dinos back 2 studs.
**Grenade (C) — Powder Keg:** rolled along the ground, blows after 1.5 s: 18 dmg, 11 studs.

**Why it's fun:** big booms, Compy swarms vanishing, and a real trade-off (no flyers early,
lobbed aim). **Risk:** splash + size knock-down overlaps the Grenadier and Mortar towers; the
gun stays under them in value.py (the kit rule: gun + kit never beat the best tower).

---

## What I need from you

1. **Build both, one, or neither?** (I'd build the Trapper first: it's the most different from
   the current four.)
2. **Names:** Trapper / Blaster, and the ability, path and tier names: keep, or change any?
3. **Unlock price:** the same as the other heroes (75K Amber)? Or a bit dearer as new heroes?
4. **Skins:** each new hero needs a body, a gun model, and later level/premium skins. That's
   about 30–40 more art models for the premium themes. You also asked for **detailed
   animated paid skins**; they could launch with these two.

Names checked against the game's existing names 2026-12-22: none clash (Skewer, Cluster Shell
and Dynamite Rounds were taken, so those were renamed).
