# The Custom Layer

Almost every jar in the pack is a stock Modrinth build. What makes this server its own thing is a
small layer written on top: nine datapacks, five server-side mods, and a set of config choices.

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
| `xaero_fairplay` | Applies Xaero's harmful effects to every player without a staff tag, every tick | A minimap mod is on by default; this turns the HUD and cave map off for players and leaves them for staff |
| `frostgrave` | Death handling: keeps your hotbar and worn gear, graves the rest | Vanilla drops everything, and an ordinary grave mod would too |
| `starter_kit` | Hands out the first-join kit through an advancement | Vanilla starts you with nothing |
| `frozen_guide` | `/trigger guide`, with a duplicate check and a one hour cooldown | The field guide is a server invention, so re-issuing it is too |
| `quiet_stamina` | Empties the supported-items tag for Traveling and Untiring | Stamina for Tweakers offers two enchantments that only discount free actions, so they were removed |
| `snow_drops` | A broken snow layer drops nothing unless the tool has Silk Touch | Vanilla drops one snowball per layer, which fills the inventory during a shovel pass |
| `better_combat_compat` | Weapon attributes for modded weapons, chiefly the Naga Fang Dagger | Third-party, not authored here, but repacked to the 1.21.1 format |

## The five server-side mods

Five jars are written for this world. They are server-only: nothing in the client pack depends on
them, and no other server has them.

| Mod | What it does | Why it exists |
| --- | --- | --- |
| **Hand Drinking Chill** | Drinking from a water source with an empty hand costs one body-temperature step for 60 seconds, with one action bar line | Without it, a canteen has no reason to exist in a cold world |
| **Second Wind** | Replaces the Tirelessness effect with a temporary stamina recovery boost, plus a short gate that stops a burst refilling itself | The stock effect broke the stamina budget |
| **Cold Coverage** | Scales freeze damage by how many armour slots are filled, and stops natural regeneration while you are freezing | The stock freeze immunity is one piece of leather, which is not a gradient |
| **Heat Cache** | Reuses the heat scan result for 20 ticks per player | The scan runs per player per tick, and at the old radius it capped the server at about 9 TPS |
| **Regen Gate** | Moves the slow natural-regeneration gate to 6 on hunger and thirst together, so both bars stop healing on the same line | The stock gate leaves a bar that is nearly full unable to heal |

The full numbers for each are in the system page that owns the mechanic: [[Thirst]] for hand
drinking, [[Stamina]] for Second Wind, [[Cold]] for Cold Coverage, [[Heat and Warmth]] for Heat
Cache, and [[Thirst]] and [[Food]] for Regen Gate. Each also has a config file in `server/config/`,
so a value can move without a new mod.

## The one client-side mod

| Mod | What it does | Why it exists |
| --- | --- | --- |
| **Locator Bar Local** | Stops the client accepting Locator Bar's server style packet, so the bar's options menu keeps the player's style and display values, and sets where the bar draws: behind everything by default, in front of everything, or stock | The bar is the player's UI, and the overlap with Jade is the player's to settle |

It ships inside the client pack, in `overrides/mods/`, and runs only on the client. It is tied to
Locator Bar 1.3.0, so a Locator Bar update needs a rebuild, and its source is in
`work/locatorbarlocal/`. See [[The Map]] for what a player can change.

## Config changes that are not the mod default

| What | Here | Stock |
| --- | --- | --- |
| Tough As Nails | 45 seconds before frostbite or heat damage, and snowfall costs no warmth | Much longer damage delay, and snow costs a step |
| Snow depth | 12 layers | The mod's thinner default |
| Powder snow | Off | On |
| Crops and farmland | Kept under snow | The mod's default breaks them |
| Quark Simple Harvest | Off | On, and it would replant for free next to Right Click Harvest |
| Waystones | Costs off, inventory button off, no wild waystones, player-only stones, pets stay home | Paid travel and wild stones are the defaults |
| More Mob Griefing Options | Four mobs re-allowed under the gamerule | The mod enables nothing until you list mobs |
| Locator Bar | Reworked style, Y offset 0 | The mod's default style and offset |
| Simple Fog Control | Terrain fog 45 to 95 percent of view distance, rain 37 to 85 | Thinner stock fog |
| ImmediatelyFast | HUD batching off | Batching is on, and it drew the coordinate text over Jade's tooltip |
| Saros Essentials | Every teleport command is staff-only | Players usually get some of them back |
| sdlink | Access Control on, one account per Discord user | Off until configured |

## What is still stock

The content is the mods' own: Terralith biomes, YUNG and Dungeons Arise structures, Mowzie's bosses,
Farmer's Delight and Youkai's Feasts food, Touhou Little Maid behavior, Aquaculture fish, Wilder
Nature animals, Quark and Supplementaries features. The Touhou Little Maid model packs in
`tlm_custom_pack/` are third-party too, not ours.

If a behaviour is not in the tables above and not on a system page, assume it is the mod's default
and check the mod's own docs, or hover the thing in game.

## Read more

- **Why each change happened:** [[Changelog]]
- **The player-facing summary of the whole layer:** [[Server Settings]]
- **The system a change belongs to:** [[Cold]], [[Heat and Warmth]], [[Food]], [[Stamina]], [[Death]] and [[Thirst]]
- **Which mods the wiki documents itself:** [[Mods Reference]]
