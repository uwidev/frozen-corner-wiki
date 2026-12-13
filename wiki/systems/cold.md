# Cold

The cold is the main system of this server. It comes from **Tough As Nails**, but the tiers,
the armour coverage and the grace periods are tuned here, so trust this page over the mod's own
documentation.

Cold is a gradient, not a switch. Every biome sits on one of five tiers, and the tier decides how
much you suffer.

| Tier | Where | What it costs |
| --- | --- | --- |
| Freezing | Snowy plains and taiga, ice spikes, frozen peaks, and Terralith's wintry biomes | Frostbite after 45 seconds |
| Chilly | Most of the overworld | Frost slow, no damage |
| Mild | Hot, dry overworld biomes: desert, badlands, savanna | Nothing |
| Warm | Soul sand valley in the Nether | Nothing |
| Hot | Nether wastes, crimson forest, warped forest, basalt deltas | Overheating after 45 seconds |

**Night drops the tier.** A chilly biome becomes freezing after dark, and a freezing one stays
freezing. Mild biomes stay mild, so a desert is the one safe place to spend a night outdoors.

**Caves below y 50 are milder than the surface.** If you are freezing, digging in can save you.

**An untagged biome is icy, not neutral.** If a Terralith biome is not on any list, it defaults to
the cold end. Treat strange biomes as cold until proven otherwise.

## The two layers of cold

This is the part most players get wrong. There are two separate effects, and two separate answers.

**Frost slow** makes you sluggish. Heat and wool stop it.

**Frost damage** is the health you lose. Armour softens it, it does not stop it. While you are
freezing, natural healing stops too, so food will not out-heal the frost; warmth is what restores it.

A full armour set leaves a fifth of the damage, and it does not stop the slow either. To stop the
slow you need warmth: a heat source nearby or wool clothing. See [[Heat and Warmth]].

## Frostbite

Freezing and overheating are the only tiers that hurt. You get **45 seconds** at freezing before frostbite starts draining health, which is enough time to run for shelter, light a fire or dig into a cave.

While you are freezing, **natural regeneration is suppressed**, so the damage accumulates rather than
being healed between hits. Food does not outheal frostbite. Getting warm restores regeneration, which
is why the answer is heat or armour rather than eating more.

Regeneration **effects** still heal, but a passive one is weakened in the cold. The Spice of Life
diversity buff heals at a tenth of its rate while you are freezing, so it is a cushion rather than a
cure: it buys minutes, not immunity. Golden apples and potions are not affected.

New players and respawns get **3 minutes of climate clemency**, during which none of this applies.
Use it to get a base started.

## Overheating

The hot end is the same shape in reverse. The Nether's four hot biomes run at **hot**, soul sand
valley is **warm**, and the hot dry overworld biomes stay **mild**: the pack tags desert, badlands,
savanna and their Terralith cousins as neutral, so they are not heat sources. The Nether is the only
hot place in the world.

Hot starts the 45 second clock, and while it runs **natural regeneration is suppressed**, so food
does not out-heal the heat. The damage is Tough As Nails' `toughasnails:hyperthermia`, 1 HP every
two seconds, and this server scales it with the same armour coverage as the cold.

The answers are the mirror of the cold ones:

- **Leaf armour** is the cooling set. Two pieces cool you one step, from hot to warm, which is
  safe for general travel; four cool you two, which is full protection at the cold end. It is a
  heat kit only: the same pieces chill you in a cold biome, so change before you leave.
- **Soul fire, soul campfires and soul lanterns** (including the Chipped variants and the two soul
  sconces), **packed ice, blue ice** and a **powder snow cauldron** are cooling blocks. They work
  within the same sixteen blocks as heat.
- **Fire Resistance** stops hyperthermia entirely, so one potion is a three minute answer.
- **Ice cream** gives Internal Chill, a powder snow bucket in hand is a step of cooling, and the
  **Thermoregulator** block burns ice and snow for the same.

The screen edges glow while the heat is on you and the hearts switch to the overheat sprite. That
is the warning that the clock ran out, not the damage itself.

## Armour coverage

Armour is a coverage gradient, not a one-piece switch. Leather no longer grants immunity on its own,
because this server disabled that.

| Armour pieces worn | Freeze damage taken |
| --- | --- |
| 4 | 20 percent |
| 3 | 25 percent |
| 2 | 30 percent |
| 1 | 50 percent |
| 0 | 100 percent |

The material does not matter. Leather, wool, leaf, iron, chain, gold, diamond and netherite all count
the same. Wear four of anything before you go somewhere cold, but plan on a heat source as well: the
last fifth is deliberate, so a set alone never makes the cold free.

## Signs you are in trouble

- Your screen edges start to frost and your movement slows. That is the slow, not the damage.
- A damage tick with no attacker near you, in a freezing biome, is frostbite.
- The temperature bar sits at the freezing end and the action bar warns you.

Turn around and get warm. Food will not out-heal the frost while you are freezing; heat is in
[[Heat and Warmth]], and the habits that keep this from happening are in [[Six Habits]].

## Read more upstream

**Upstream:** the [Tough As Nails wiki](https://github.com/Glitchfiend/ToughAsNails/wiki) explains
the mod's own body temperature system across 23 pages. It predates the 1.21 port, so where a number
differs, the one on this page is the server's.
