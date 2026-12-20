# Boss Respawn

The four Mowzie's bosses are not once-per-world fights. Kill one and it leaves a record of where it
fell. After three in-game days it comes back at that spot, at full health, ready for another round.
The `Boss Lairs` companion supplies the respawn records; the phases, add waves, enrage and leashes
are on [[Raid Bosses]].

Every kill drops only the boss's own stock loot table, which is never filtered. Bosses no longer
drop trophies or seals; the old items remain legacy keepsakes with no mechanic, with descriptions
and pages on [[Legacy Boss Trophies and Seals]]. The Sculptor is a parkour trial, not one of the
four, and it does not respawn.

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
what the staff command below is for. Forcing a respawn skips only the three-day clock: the same
simulation and no-boss-standing checks still apply.

Naga is lifted out of snow or another solid block when it returns from a lair, so it does not
suffocate.

## No trophies or seals

Bosses no longer drop trophies or seals. Those items belonged to the shelved boss altars; their
registry entries remain so old stacks and existing worlds stay valid, but every kill now drops only
the stock Mowzie's loot. Nothing has to be crafted or spent: the boss comes back on its own. The
eight items still show in the creative Functional Blocks tab and JEI, and their built-in
descriptions say they are retired keepsakes. The names, ids and history are on
[[Legacy Boss Trophies and Seals]].

## For staff

`/bosslairs` is permission level 2, so it does not appear for players. It manages the records:

| Subcommand | What it does |
| --- | --- |
| `/bosslairs lairs` | Lists every lair waiting to restock, with its day count |
| `/bosslairs respawn <boss>` | Wakes the nearest recorded lair within 32 blocks of you in your dimension, ignoring the cooldown. It still needs the area simulated and no same-kind boss standing |
| `/bosslairs respawn <boss> all` | Tries every recorded lair of that boss and reports how many woke; lairs in unloaded chunks stay recorded |
| `/bosslairs seed <boss>` | Writes a record at your own position and starts the clock, for a boss killed before the system ran |
| `/bosslairs forget <boss>` | Drops the records for that boss |

The four ids are `ferrous_wroughtnaut`, `frostmaw`, `umvuthi` and `naga`.

## Related

- The phases, adds, enrage and leashes: [[Raid Bosses]]
- What the bosses do and where they live: [[Mowzie's Mobs]]
- Fighting them: [[Combat]] and [[Combat and Gear]]
- The old keepsakes: [[Legacy Boss Trophies and Seals]]
- What changed and when: [[Changelog]]
