# Boss Lairs

The four Mowzie's bosses are not once-per-world fights. Kill one and it leaves a record of where it
fell. After three in-game days it comes back at that spot, at full health, ready for another round.
The first kill by a player drops that boss's **trophy**, a repeat drops a **boss seal**, and the
boss's own loot table is never filtered, so a repeat kill still drops the gear it always did.

| Boss | First kill by a player | Later kills |
| --- | --- | --- |
| Ferrous Wroughtnaut | Wroughtnaut trophy, plus the stock table (Wrought helm and axe) | Stock table, plus a seal |
| Frostmaw | Frostmaw trophy, plus the stock table (Ice Crystal and the Petiole disc) | Stock table, plus a seal |
| Umvuthi | Umvuthi trophy, plus the stock table (Sol Visage) | Stock table, plus a seal |
| Naga | Naga trophy, plus the stock table (Naga fang) | Stock table, plus a seal |

The Sculptor is a parkour trial, not one of the four, and it does not respawn.

## When the boss comes back

A death starts the clock, and three in-game days later the boss returns where it died, if all of
these hold:

- **The area is being simulated.** In practice that means a player is close enough for the chunk to
  tick. A lair nobody visits waits.
- **No living boss of that kind is near the spot.** The check is 32 blocks, so an unkilled boss
  standing in its arena holds the return.
- **The spot is still the spot.** The boss returns at the recorded death position, not at the
  structure centre.

One death schedules one return. If it dies again, the clock starts again from that death.

A boss killed before this system existed has no record, so it has nothing to come back from. That is
what the staff command below is for.

## Raid mechanics

All four bosses are a static raid tier at 1,024 health and 15 base attack, with no player-count
scaling. The health bands are:

| Health | Phase | What changes |
| --- | --- | --- |
| 676 or more | Base | No phase buff or phase wave |
| 675 down to 338 | Phase one | Speed I and the first add wave |
| 337 or less | Phase two | Strength I, Speed I and the second add wave |

The bands are one-way; healing does not lower the phase. Enrage is separate from health. After 60
seconds of continuous combat, at any health, a boss enrages once with Strength II, Speed I,
Resistance I and a final wave. A boss pulled more than 48 blocks from where it loaded is brought
home and loses its target. One companion bar shows green before phase one, yellow in phase one and
red in phase two or enrage, with `Phase 1`, `Phase 2` or `Enraged` in the name. The stock Mowzie's
bars are off, so there is no longer a second, always-visible bar. The companion bar appears when the
boss has a live target and lingers for five seconds after the target is lost.

Naga has no jungle requirement. It targets survival players within 50 blocks of its home, and a
summoned Naga now gets that 50 block home. The phase adds are Wroughtnaut vindicators, Frostmaw
strays, Umvuthi Umvuthana and Naga cave spiders. Frostmaw's slam and Umvuthi's Solar Beam and
Supernova are stock low-health abilities that unlock below 60 percent, so they arrive late in phase
one.

For preparation, a level-2 beacon (3x3 plus 5x5, 34 blocks) gives Resistance I within 30 blocks, an
enchanted golden apple gives Resistance I for five minutes, and the Mask of Misery gives Resistance I
while worn. A normal Potion of the Turtle Master is Resistance III with Slowness IV; the
glowstone-enhanced version is Resistance IV with Slowness VI. There is no vanilla Potion of
Resistance. With full diamond armour, Resistance I handles ordinary hits and a normal slam, while
Supernova and an enraged slam still need Resistance III or IV. Resistance IV is the comfortable
setting. Three players are the intended group; solo is possible but slow.

## Trophies and seals

Both are keepsakes with no mechanic. They exist to show which fights you have finished.

- **Per player.** The trophy goes to the player who lands the killing blow, once. Everyone else can
  still get their own trophy from their own first kill.
- **The stock loot arrives either way.** A repeat is not a downgrade, it is the same boss, the same
  table, plus the seal.
- **Nothing has to be crafted or spent.** The boss comes back on its own; there is no key and no cost.

## For staff

`/bosslairs` is permission level 2, so it does not appear for players. It manages the records:

| Subcommand | What it does |
| --- | --- |
| `/bosslairs lairs` | Lists every lair waiting to restock, with its day count |
| `/bosslairs respawn <boss>` | Returns a recorded boss immediately, if its area is simulated and nothing is standing |
| `/bosslairs seed <boss>` | Writes a record at your own position and starts the clock, for a boss killed before the system ran |
| `/bosslairs forget <boss>` | Drops the records for that boss |
| `/bosslairs unlock <boss>` | Marks you as already holding that trophy, so your next kill of it gives the seal instead |

The four ids are `ferrous_wroughtnaut`, `frostmaw`, `umvuthi` and `naga`.

## Related

- What the bosses do and where they live: [[Mowzie's Mobs]]
- Fighting them: [[Combat]] and [[Combat and Gear]]
- What changed and when: [[Changelog]]
