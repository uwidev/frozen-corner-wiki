# Server Settings

How this server differs from a stock modded world, in one table. Most of the rows below are
implemented by our own datapacks, server-side mods and companions rather than by a mod's config, so
[[The Custom Layer]] is the inventory behind this page.

| Layer | Stock modded world | This server |
| --- | --- | --- |
| Climate | the winter mod's own defaults | permanent winter, generated biome temperatures, 12 layer snow depth, and Snow Thaw: light melts the full block and keeps new snow off inside the light radius |
| Rules | vanilla defaults | keep inventory, mob griefing off with four per-mob exceptions, no fire spread, no insomnia, 12000 wide border, and a survival non-operator cannot change a monster or trial spawner with a blacklisted spawn egg; ordinary eggs work |
| Death | inventory drops | hotbar and worn gear kept, the rest in a grave, 20 percent experience and 10 percent gear wear |
| Experience | vanilla level curve and level prices | 100 XP per level; enchanting 100, 200 or 300 XP, one, two or three levels; the second row asks for at most level 10 and the top row at most level 20, while the offer keeps full strength; anvil 100 XP per level of cost; table rows and anvil show the XP price |
| Travel | open teleport commands | waystones only, teleport commands are staff only |
| Maps | full minimap and cave map | minimap installed but force-disabled; the world map cave view is disabled and the surface map shares every player position, direction from the Locator Bar, whose style and placement the pack lets you set |
| Cold | the mod's base temperature | the tiers plus thirst, armour coverage, heat sources and hot food |
| Combat | vanilla cooldowns | Better Combat, weapon attributes, a stamina budget, a reworked potion, new ordinary mob moves from Mob AI Tweaks, maids at weapon-native cadence with reach up to five blocks, and illagers that can use boats |
| Bosses | one-off fights | the four Mowzie's bosses return at the spot where they died after three in-game days, with raid phases, player-scaled adds and enrage, only their stock loot and no trophy or seal; the Ender Dragon is a four-stage raid that scales with the players fighting it |
| First join | empty inventory | a starter kit and an in-game field guide |
| Trading | vanilla merchant stock limits | villager and wandering trader offers never lock, and prices do not climb with repeat buying. One wandering trader arrives at the start of each in-game day for two days, then one in-game day passes with none; a new one each day, on natural ground near you, and no replacement if it is lost |
| Storage | chests open to anyone | Sign Locks lets you lock containers and doors with `[Private]` signs and share them with `[More Users]`; see [[Storage]] |
| Music | Phonon's Speaker block and boombox | the Speaker block is disabled; the boombox works for creative players and operators without a crafting recipe; burned custom discs play in craftable vanilla jukeboxes with shared seek and volume; see [[Phonon]] |
| Client | mod defaults | thicker fog, softer snowfall, a Christmas texture pack |

## The gamerules, in plain terms

| Setting | Value | What it means for you |
| --- | --- | --- |
| Keep inventory | On | You do not drop everything on death |
| Mob griefing | Off, with four exceptions | Creepers do not take your builds, endermen do not take your walls. Villagers, sheep, allays and piglins keep their own work |
| Fire spread | Off | A campfire or a stray lava flow will not burn the forest |
| Insomnia | Off | No phantoms |
| Natural regeneration | On, except while freezing or overheating, and slow healing stops below three icons on either bar | Food is your healing, but not while the cold or the heat is on you, and not when hunger or thirst is nearly empty |
| Sleeping | 30 percent of players | With up to three online, one sleeper is enough |
| Persistent animals | Off | Wild animals despawn when left far from players, so herds do not pile up. Bred, named, leashed, tamed or fed animals stay. |
| Animal cap | 15 per area | Enough for food, not a farm of lag |
| World border | 12000 wide, centred 0 0 | 6000 blocks from spawn in every direction |
| Difficulty | Normal | Starvation stops at half a heart |
| PvP | On | Behave accordingly |
| View distance | 8 chunks | Modest, for smoothness |
| Chunk loading | only while a player is nearby | a player can keep up to 49 chunks loaded with craftable chunk loaders, paused after seven days offline; mobs still spawn only near players |

### The four exceptions

`mobGriefing` is still off, so creepers, endermen, ghasts, withers, silverfish, ravagers, rabbits,
foxes and snow golems cannot change blocks. Four mobs are exempt, because their block and item work
is their job rather than damage:

- **Villagers** farm again. A farmer harvests and replants a crop it can reach, any villager picks up
  dropped food, and that pickup is what breeding needs.
- **Sheep** eat grass, which is how a sheared sheep regrows wool.
- **Allays** collect items, and collecting is also how they duplicate.
- **Piglins** pick up gold, which is how bartering starts.

Nothing else moved: a creeper still hurts, it just does not demolish anything.

## What is deliberately absent

- **No land claims.** There is no protection mod on NeoForge for this purpose. The safety net is
  etiquette, an audit log, and backups.
- **No economy.** No shops, no currency, no daily chores.
- **No grind meta.** There is no optimal path to solve.
- **No usable minimap.** It is installed but force-disabled. Covered in [[The Map]].
- **No teleport commands** for players. Covered in [[Travel]].

## About the version

The world is Minecraft **1.21.1** on NeoForge **21.1.268**. Use the client pack from the launcher; do
not assemble your own mod list.

## Related

- [[The Custom Layer]] for the datapacks and server mods behind these settings
- [[Commands]] for what you personally can run
- [[Fair Play]] for the social rules behind the missing protection mod
