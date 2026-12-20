# Legacy Boss Trophies and Seals

The Boss Lairs companions still register eight items from the retired boss altar: one trophy and
one seal for each of the four bosses. They are inert keepsakes. No boss drops them, no recipe makes
them and no block or command uses them.

| | |
| --- | --- |
| Item ids | `bosslairs:trophy_<boss>` and `bosslairs:seal_<boss>` |
| Stack size | 64 |
| Crafted | No recipe |
| Creative and JEI | Functional Blocks creative tab and JEI |
| Obtained in survival | Not any more |

## The eight items

| Boss | Trophy | Seal |
| --- | --- | --- |
| Ferrous Wroughtnaut | `bosslairs:trophy_ferrous_wroughtnaut` (Trophy Ferrous Wroughtnaut) | `bosslairs:seal_ferrous_wroughtnaut` (Seal Ferrous Wroughtnaut) |
| Frostmaw | `bosslairs:trophy_frostmaw` (Trophy Frostmaw) | `bosslairs:seal_frostmaw` (Seal Frostmaw) |
| Umvuthi | `bosslairs:trophy_umvuthi` (Trophy Umvuthi) | `bosslairs:seal_umvuthi` (Seal Umvuthi) |
| Naga | `bosslairs:trophy_naga` (Trophy Naga) | `bosslairs:seal_naga` (Seal Naga) |

The Sculptor is a parkour trial, not one of the four bosses, and never had a trophy or seal. The
altar block and the two relic items from the earlier Boss Lairs build are gone; the summon altar
work lives only on a shelved git branch.

## Description

Every trophy's built-in gray description reads:

- A trophy from the retired boss altar.
- No boss drops it now; it is kept only for old saves.

Every seal's built-in gray description reads:

- A seal from the retired boss altar.
- No boss drops it now; it is kept only for old saves.

Their models and English names ride in the `BossLairs.zip` resource pack instead of the jar.

## Where they can still be found

- **Old saves.** Stacks made before the altar was retired remain valid items; keep them as
  souvenirs. They have no use.
- **Creative mode.** Both jars register the items, and the client stub puts all eight in the
  **Functional Blocks** creative tab. JEI searches them by name.
- **Not from bosses.** Every boss death drops only the boss's stock Mowzie's loot table, which the
  companions never touch. There is no boss drop, chest, trade or crafting route for these items on
  this server.

## Why the items still exist

The server companion records boss deaths and returns the boss to the death spot; the client stub
still registers the same eight item ids so registry sync accepts the server. Removing the client
entries would refuse clients, and removing the items would invalidate old stacks. The descriptions
were added so anyone who finds an old stack or sees one in JEI knows what it is and why nothing
uses it.

## Related

- Boss respawn: [[Boss Respawn]]
- Raid phases, adds and leashes: [[Raid Bosses]]
- The overall custom layer: [[The Custom Layer]] and [[Custom Items]]
- The bosses that still drop their stock loot: [[Mowzie's Mobs]]
