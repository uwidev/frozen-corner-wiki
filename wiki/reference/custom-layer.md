# The Custom Layer

Almost every jar in the pack is a stock Modrinth build. What makes this server its own thing is a
small layer written on top: our datapacks, server-side mods, companions, and a set of config
choices.

A datapack is not a mod. It is server-side game data, so there is nothing to install on your client,
and it changes what a mod or vanilla does underneath. When a mod's own documentation disagrees with
this server, the datapack or the config is usually the reason. This page is the inventory, so you can
tell which behaviour is the mod's and which is ours. The mechanical detail lives on the system pages
and [[Server Settings]].

## The datapacks

| Datapack | What it changes | Why it exists |
| --- | --- | --- |
| `cozy_rules` | The gamerules, the world border and the toughness tags: biome tiers, heating and cooling blocks, hot food, and an empty `freeze_immune_wearables` | The stock rules would drop your inventory, let creepers grief and give leather one-piece freeze immunity |
| `winter_climate` | 153 biome definitions set to a temperature of -1.0 | The winter mod's own biome modifier does not land in this pack, so this is what actually makes the world cold |
| `xaero_fairplay` | Applies `xaerominimap:no_minimap_harmful` and `xaeroworldmap:no_cave_maps_harmful` to every player without a staff tag, every tick | The minimap HUD and the cave view are turned off for players and left for staff. The minimap jar is installed because it registers the HUD effect |
| `frostgrave` | Death handling: keeps your hotbar and worn gear, graves the rest | Vanilla drops everything, and an ordinary grave mod would too |
| `starter_kit` | Hands out the first-join kit through an advancement | Vanilla starts you with nothing |
| `frozen_guide` | `/trigger guide`, with a duplicate check and a one hour cooldown | The field guide is a server invention, so re-issuing it is too |
| `quiet_stamina` | Empties the supported-items tag for Traveling and Untiring | Stamina for Tweakers offers two enchantments that only discount free actions, so they were removed |
| `snow_drops` | A broken snow layer drops nothing unless the tool has Silk Touch | Vanilla drops one snowball per layer, which fills the inventory during a shovel pass |
| `waystone_conversion` | 15 crafting recipes from a waystone and two dyes, and 15 stonecutter cuts back to the waystone | The two items are separate with no conversion, so changing your mind meant crafting again |
| `wandering_traders` | One trader at the start of each in-game day for two days, then a day off, on natural ground near each player | Vanilla's spawner makes a visit rare and can fail; this gives it a rhythm people can plan around |
| `cfc_bosses` | The `cfc:bosses` tag that lists the four respawning bosses | The companion reads a tag instead of hardcoding names |
| `maid_tamed_regen` | Adds `touhou_little_maid:maid` to Mob AI Tweaks' `tameable_with_no_regeneration` tag | Mob AI Tweaks' tamed-mob regeneration was healing maids on top of their own slow heal |
| `better_combat_compat` | Weapon attributes for modded weapons, chiefly the Naga Fang Dagger | Third-party, not authored here, but repacked to the 1.21.1 format |
| `skelun_xp_reward_system` | Pays XP for cutting, digging, farming, harvesting, mining and travelling | Third-party, not authored here; the official 1.21.1 datapack for the flat XP change |
| `revault` | Reopens each trial vault for a player after 18 hours (normal) or 72 hours (ominous); the wait counts server-running time and the vault smokes while that player waits | Third-party, not authored here. Stock vaults open once per player ever, so a chamber would otherwise stop rewarding the same player |

## The server-side mods

These jars are written for this world. They are server-only: nothing in the client pack depends on
them, and no other server has them.

| Mod | What it does | Why it exists |
| --- | --- | --- |
| **Hand Drinking Chill** | Drinking from a water source with an empty hand costs one body-temperature step for 60 seconds, with one action bar line | Without it, a canteen has no reason to exist in a cold world |
| **Second Wind** | Replaces the Tirelessness effect with a temporary stamina recovery boost, plus a short gate that stops a burst refilling itself | The stock effect broke the stamina budget |
| **Cold Coverage** | Scales freeze damage by how many armour slots are filled, and stops natural regeneration while you are freezing | The stock freeze immunity is one piece of leather, which is not a gradient |
| **Heat Coverage** | Scales hyperthermia by how many armour slots are filled, and stops natural regeneration while the heat counter runs | TAN tags hyperthermia as armour-proof, so a full set was worth nothing against the Nether |
| **Boss Lairs** | Records every boss death and brings the boss back at the spot after a cooldown; no trophy or seal drops, and the eight old keepsakes remain registered with descriptions as [[Legacy Boss Trophies and Seals]] | A finite boss list would otherwise run out forever |
| **Heat Cache** | Reuses the heat scan result for 40 ticks per player | The scan runs per player per tick, and at the old radius it capped the server at about 9 TPS |
| **Regen Gate** | Moves the slow natural-regeneration gate to 6 on hunger and thirst together, so both bars stop healing on the same line | The stock gate leaves a bar that is nearly full unable to heal |
| **Enchantment Gate** | Lowers the enchanting table's second-row requirement to at most level 10 and top-row requirement to at most level 20, while each offer is still rolled at its original power | Vanilla uses the same number for the gate and the offer power, so clamping it directly would weaken the enchantment |
| **Rain Bees** | Lets bees leave the hive, pollinate and deliver nectar in rain only under a roof, so a covered hive and flowers fill with honey; open sky and night stay vanilla | The winter pins the rain state on, so honey could not be made at all, and requiring a roof keeps the greenhouse a build instead of a setting |
| **Snow Thaw** | Gives the full `minecraft:snow_block` a random tick; block light above 11 turns it into an eight-layer Snow Real Magic stack, and chunk-tick accumulation is refused above the same line | Vanilla snow blocks have no random tick and Snow Real Magic never melts them, so the bottom of a deep drift stayed under a glowstone; the 12-layer depth is kept |
| **Boat Guard** | Normalizes a one-sided paddle call on a mob boat when Mob AI Tweaks' two boat flags are set, so pillagers and Plunderers can use boats without the recursion crash; the stock Mob AI Tweaks jar is untouched | Mob AI Tweaks 1.11.7 recurses on mob boats with `illagers_use_boats=true`; this keeps the setting until upstream fixes it |
| **Spawner Guard** | Refuses blacklisted spawn eggs (wither, Ender Dragon, warden, elder guardian, the five Mowzie's bosses and TLM Spell's Stellar Witch when installed) on monster and trial spawners for a survival non-operator; ordinary eggs work, creative players and operators keep vanilla behaviour, and egg gifting is untouched | A gifted wither egg could turn a farm spawner into an infinite wither spawner with no permission check; the blacklist keeps the destructive results out without banning ordinary eggs |
| **Recipe Guard** | Drops a recipe-book placement hint whose recipe type differs from the type being looked up, so altar recipes at a crafting table place their ingredients but produce no result | Vanilla trusted a mismatched hint and let TLM altar recipes craft for free without the altar or its power cost |
| **Maid Overhaul** | Ten-level favor curve and stats, favor events, child and gestation, stances, Defend task, Snow task full snow blocks, combat scaling with weapon-native cadences and favor-scaled reach, defense tuning, HUD sender, same-owner friendly fire guard, four advancements, and the three craftable [[Custom Items|maid items]] with descriptions | The owner wanted maids to progress past four favor levels and to have a clear combat role on this server |
| **Raid Bosses** | Phases, per-boss adds, enrage, leash, combat-gated boss bars, Wroughtnaut window and chip damage, shield cap, max-health ceiling lift and Naga poison change | Mowzie's config exposes only static health and attack multipliers, not phases, adds, enrage or a leash |
| **Sign Locks** | Locks vanilla containers and doors with `[Private]` and `[More Users]` signs, owner UUID records, hopper and automation guards, piston and explosion protection, redstone doors and Carry On compatibility | The owner wanted storage protection without a land-claim plugin. See [[Storage]] |
| **Item Share** | Turns the share word in chat or `/share` into a hover card of the held item, with an optional client keybind | Item cards are useful for trading and showing gear, and the server sends them without a client jar |
| **SQLite JDBC Driver** | The stock Xerial sqlite-jdbc 3.53.2.1 jar with only a NeoForge manifest, so `DriverManager` can open GriefLogger's SQLite database | GriefLogger 9.1.0 no longer registers its driver for other mods, which had disabled the rollback addon |

The full numbers for each are in the system page that owns the mechanic: [[Thirst]] for hand
drinking, [[Stamina]] for Second Wind, [[Cold]] for Cold Coverage and Heat Coverage, [[Heat and Warmth]] for Heat
Cache, [[Thirst]] and [[Food]] for Regen Gate, [[Experience]] for Enchantment Gate and XP Cost Display,
[[A Flower Room]] for Rain Bees,
[[Boss Respawn]] for Boss Lairs, [[Raid Bosses]] for Raid Bosses, [[Touhou Little Maid]] and [[Maid Combat]] for Maid Overhaul and Maid
Overlay, [[Storage]] for Sign Locks, [[Inventory]] for Carry On, [[Commands]] for Item Share, and
[[Everlasting Winter]] for Snow Thaw and the snow depth, [[Combat]] for Boat Guard, [[Touhou Little Maid]] for Recipe Guard and [[Server Settings]] for Spawner Guard. Each also has a config file in
`server/config/`, so a value can move without a new mod.

SQLite JDBC Driver has no config of its own; it only makes the driver visible to the rollback
addon.

## The both-sides companions

| Mod | What it does | Why it exists |
| --- | --- | --- |
| **Grave Tools** | Registers the [[Grave Returner]] and [[Grave Buster]] items with their names, lore and models; the behaviour still lives in `frostgrave` | A datapack cannot add an item to the registry, so JEI and the creative menu cannot list one |
| **XP Cost Display** | Shows the enchanting table and anvil prices in XP, and removes the anvil's misleading chat lines | The stock client still draws level prices, including Too Expensive at 40 levels, while the server charges XP |
| **Phonon Discs** | Disables Phonon's Speaker block, leaves the boombox usable without a crafting recipe, adds Blank Music Disc, Disc Burner and Custom Music Disc, the Disc Burner screen for links and local uploads (name filter, sort and uploader-or-operator delete), and jukebox playback with seek and volume controls; playback position, inserter and shared volume are saved in the jukebox | The Speaker is disabled and the boombox is creative/staff-only, while burned discs play from vanilla jukeboxes with server-streamed audio |

Grave Tools is required on both sides: the item registry has to match, or a client without it is
refused. The items are inert, and `frostgrave` matches their ids. Tools handed out before the ids
existed, an echo shard and a nether star with the old custom data, still work. Its source is in
`work/gravetools/`, and the tools are described in [[Death]].

XP Cost Display is optional on the client. Its server half sends Flat EXP Costs' values over an
optional channel, and its client half draws the prices. A client without it still joins and sees
the vanilla level display, while the server charges the same XP. Its source is in
`work/flatxpdisplay/`, and [[Experience]] describes the rules.

Phonon Discs is required on both sides: it registers three items and runs the server audio and the
client burner and jukebox screens, so a client without it is refused. Its source is in
`work/phonondiscs/`, and [[Phonon]] describes what a player can do with it.

## The client-side mods

| Mod | What it does | Why it exists |
| --- | --- | --- |
| **Locator Bar Local** | Stops the client accepting Locator Bar's server style packet, so the bar's options menu keeps the player's style and display values, and sets where the bar draws: behind everything by default, in front of everything, or stock | The bar is the player's UI, and the overlap with Jade is the player's to settle |
| **Boss Lairs Client Stub** | Registers the four legacy trophies and four legacy seals on the client, with the same descriptions, so registry sync accepts a server running Boss Lairs | The server jar cannot hand items to a client that has no registry entry for them |
| **Maid Overlay** | Draws the maid combat HUD and Jade and maid GUI status rows, registers the three custom maid item stubs, and adds those items to the creative tab | The server sends the HUD data; the client needs the drawing code and the creative tab entry so JEI and remote clients see the items |
| **Raid Bosses Client** | Lifts the same max-health ceiling on the client so Jade and the health bars show the real boss health | A client clamps max health at 1,024, so the real 1,200, 1,600 and 2,800 values would show as 1,024 |
| **Item Share Keybind** | Sends the hovered or held stack to the server when you press the share key in a container; a focused text box keeps the key | The chat share works without it, but a key inside a container needs a client keybind |

They ship inside the client pack, in `overrides/mods/`, and run only on the client. Locator Bar Local
is tied to Locator Bar 1.3.0, so a Locator Bar update needs a rebuild, and its source is in
`work/locatorbarlocal/`. See [[The Map]] for what a player can change with it. Grave Tools and Phonon Discs are in the
both-sides section above because those jars have to run on the server as well. Every crafted and
staff-only item is collected in [[Custom Items]].

## Config changes that are not the mod default

Where a setting changes how a system plays, the system page owns the value. The player-facing table
of everything that differs from a stock modded world is [[Server Settings]]. The pages that carry
the most settings are [[Cold]] (temperature delay and the armour gradient), [[Heat and Warmth]]
(the heat reach), [[Experience]] (the XP curve and enchanting gates), [[Travel]] (waystones),
[[The Map]] (fair play and Locator Bar), [[Storage]] (Sign Locks), [[Maid Combat]] (the maid
tuning) and [[Raid Bosses]] (the boss fight). Client defaults are on [[Looks and Comfort]].

## What is still stock

The content is the mods' own: Terralith biomes, YUNG and Dungeons Arise structures, Mowzie's bosses,
Farmer's Delight and Youkai's Feasts food, Touhou Little Maid behavior, Aquaculture fish, Wilder
Nature animals, Quark and Supplementaries features. The Touhou Little Maid model packs in
`tlm_custom_pack/` are third-party too, not ours.

If a behaviour is not in the tables above and not on a system page, assume it is the mod's default
and check the mod's own docs, or hover the thing in game.

## Read more

- **Why each change happened:** [[Changelog]]
- **The bosses that come back, and how their fights escalate:** [[Boss Respawn]] and [[Raid Bosses]]
- **The player-facing summary of the whole layer:** [[Server Settings]]
- **The system a change belongs to:** [[Cold]], [[Heat and Warmth]], [[Food]], [[Stamina]], [[Death]], [[Thirst]] and [[Experience]]
- **The music system:** [[Phonon]] for the Disc Burner, jukebox playback and controls
- **Which mods the wiki documents itself:** [[Mods Reference]]
