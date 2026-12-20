# Boss Lairs

The four Mowzie's bosses are not once-per-world fights. Kill one and it leaves a record of where it
fell. After three in-game days it comes back at that spot, at full health, ready for another round.
The `Raid Bosses` companion supplies the phases, add waves, enrage and leashes below; `Boss Lairs`
supplies the respawn records.
Every kill drops only the boss's own stock loot table, which is never filtered. Bosses no longer
drop trophies or seals; the old items remain legacy keepsakes with no mechanic, with descriptions
and pages on [[Legacy Boss Trophies and Seals]]. The Sculptor is a
parkour trial, not one of the four, and it does not respawn.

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

## Raid mechanics

All four bosses have fixed health and attack, with no scaling on their stats. Their health and
attack are 1200/20 (Wroughtnaut), 2800/12 (Frostmaw), 2800/5 (Umvuthi) and 1600/12 (Naga). The
health text and bars show the real maximum, not a 1,024 clamp. The two health bands are
fractions, so the exact numbers differ by boss:

| Phase | Threshold | What changes |
| --- | --- | --- |
| Base | Above 66 percent | No phase buff or phase wave |
| Phase one | At or below 66 percent | Speed I and the first player-scaled add wave |
| Phase two | At or below 33 percent | Strength I, Speed I and the second player-scaled add wave |

A boss saved from an older build upgrades once when it next joins: its health is filled to the tuned
maximum, any stored phase, enrage, combat clock and raid effects are cleared, and a persistent
marker keeps the fill from repeating. Damage taken afterwards is preserved across reloads. A boss
killed before the upgrade returns through Boss Lairs as a fresh tuned entity.

The health and attack values stay fixed. Phase and enrage add counts are balanced for three nearby
players and scale with alive non-creative, non-spectator players within 19.2 blocks (80 percent of
the default 24 block leash). Fewer than three nearby players reduce the waves proportionally; more
increase them logarithmically, with each doubling above three adding half the configured count.
For example, six nearby players turn base 2 and base 3 entries into 3 and 5 adds instead of the
old linear 4 and 6, and ten nearby turn them into 4 and 6. Each configured entry rounds up, spawns
at least one and caps at 32. The baseline of three is the player count where configured counts stay
unchanged, not a minimum or cap.

The base add counts at three nearby players are:

| Boss | Phase 1 | Phase 2 | Enrage opening wave |
| --- | --- | --- | --- |
| Ferrous Wroughtnaut | 1 vindicator | 2 vindicators | 2 vindicators |
| Frostmaw | 2 strays | 2 strays | 3 strays |
| Umvuthi | 2 Umvuthana | 2 Umvuthana | 3 Umvuthana |
| Naga | 2 cave spiders | 2 cave spiders | 2 cave spiders |

Every enrage also repeats that wave every 40 seconds while the boss has a live target. Each phase
and enrage wave is scaled by nearby players using the rules above.

The bands are one-way; healing does not lower the phase. Enrage is separate from health. After 300
seconds of continuous combat, at any health, a boss enrages once with Strength II, Speed I,
Resistance I and an opening wave. It stays enraged until it dies. After the opening wave, the
scaled enrage add wave repeats every 40 seconds while the boss has a live target. Losing the target
before enrage resets the trigger clock; while enraged, losing the target resets the wave timer. A
boss pulled more than 24 blocks from where it loaded is brought home and loses its target.
The Naga is exempt, because that pull fired during its swoop; it keeps its stock 50 block home and
target range. Frostmaw also gets a 16 block home so its stock wander stops drifting away. Naga has
no jungle requirement. It targets survival players within 50 blocks of its home, and a summoned
Naga now gets that 50 block home. Umvuthi no longer heals while it has no target; its healer cranes
and their Sunblock invulnerability are still stock.

The original Mowzie's stylized bars are back for Wroughtnaut, Frostmaw and Umvuthi. The companion
hides them while the boss is idle and shows them when combat starts. Naga has no original bar, so it
keeps the companion bar, green before phase one, yellow in phase one and red in phase two or enrage,
with `Phase 1`, `Phase 2` or `Enraged` in the name. The stock bars do not show phase colours or
labels; the action-bar messages announce phases and enrage. Naga's bar appears when it has a live
target and lingers for five seconds after the target is lost.

### Minimum kit

The tier is tuned for a three-player group, and this is the reliable minimum loadout: full diamond
armour with Protection II on all four pieces and Feather Falling II on the boots, a Sharpness II
sword with Unbreaking II, a Shield Expansion diamond shield with Unbreaking II, a Power II bow with
Unbreaking II and arrows, golden apples and cooked food. An axe with Sharpness II is optional, and
no Resistance is required. Without Protection II the biggest slams can one-shot a full-health
player, so lower armour is not the minimum. The same kit works solo, but the fight is longer and
each wave still spawns at least one add per entry. There is no per-hit player cap.

- **Ferrous Wroughtnaut:** the shield, Protection II and a Sharpness II sword or axe. Block the
  vertical slam with the shield, then hit during the recovery; a hit from behind is the big one.
- **Frostmaw:** the shield and Protection II, plus the baseline Feather Falling II boots for the icy
  terrain. Use the recoveries after its swipes, slam and ice breath.
- **Umvuthi:** Protection II and golden apples. A fire resistance potion is a sensible extra, not a
  requirement, if you leave the Supernova telegraph. Kill the healer cranes.
- **Naga:** Protection II and the bow. Use the bow while it flies, or hit it as it spits or swoops;
  a hit during those attacks drops it to the ground for the sword window. Milk clears the poison and
  is optional.

The largest single hit is the enraged Frostmaw slam, about 8.6 hearts after Protection II; its
ordinary slam is about 4.5 hearts and its phase two slam about 6.4. Fire and magic still bypass
armour, and Umvuthi's burn is fire ticks, so do not stand in Supernova. Resistance is a bonus, not a
requirement. A level-2 beacon (3x3 plus 5x5, 34 blocks) gives Resistance I within 30 blocks, an
enchanted golden apple gives Resistance I for five minutes, and the Mask of Misery gives Resistance
I while worn. A normal Potion of the Turtle Master is Resistance III with Slowness IV; the
glowstone-enhanced version is Resistance IV with Slowness VI. There is no vanilla Potion of
Resistance.

Wroughtnaut takes only 10 percent of entity damage outside the recovery of its vertical axe slam,
or 15 percent from behind, and those hits do not stagger or interrupt it. During the recovery it
takes normal damage from every direction without being staggered. A hit from behind is the
exception: it does four times normal damage, staggers the boss and ends the slam. Only that behind
hit causes hitstun. Its health is 1200, so a group can hit from all sides in the window while the
behind hit remains the large finisher. Frostmaw is never invulnerable; use the
recovery after its swipes, slam and ice breath. The Wroughtnaut's slam and Frostmaw's smash used to
destroy a raised shield in one hit because Mowzie's calls a hardcoded 400 durability break; that path
is now capped at 100, so a shield survives several blocks, while Shield Expansion's normal wear
still applies. A still-blocking shield takes Mowzie's own break once; if Shield Expansion's stamina
stop lowers it on the same hit, the companion applies the capped break to that captured shield. Umvuthi's Sunstrike is a ground telegraph; Solar Beam and Supernova unlock below 60 percent
health. Its Solar Flare knockback is still stock. Naga flies; hit it while it spits or swoops and it
falls to the ground, then use that grounded window for sword damage. A Naga that respawns from a
lair is lifted out of snow or another solid block so it does not suffocate.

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

- What the bosses do and where they live: [[Mowzie's Mobs]]
- Fighting them: [[Combat]] and [[Combat and Gear]]
- What changed and when: [[Changelog]]
