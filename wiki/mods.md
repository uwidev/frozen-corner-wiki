# Mods Reference

Where the documentation for this server's 97 mods actually lives, and which pages here are authoritative instead.

This server runs about 97 mods. Almost all of them are someone else's work with someone else's
documentation, and there is no reason to rewrite good documentation.

**The rule this wiki follows:** if a mod has proper upstream docs, this wiki links to them and only
documents what this server changes. If the mod's docs are thin, absent, or years out of date, this
wiki carries the explanation instead. Both cases are listed below, so you can tell which pages are
the authoritative version.

## Where the upstream docs are good

| Mod | What it does here | Read it at | State |
| --- | --- | --- | --- |
| Quark | Building, storage, hundreds of small features | [quarkmod.net](https://quarkmod.net) | Current, version-tagged |
| Supplementaries | Sacks, ropes, decoration, gadgets | [Supplementaries wiki](https://github.com/MehVahdJukaar/Supplementaries/wiki) | Current for 1.21.1 |
| Farmer's Delight | Cooking, crops, the Cooking Pot | [Farmer's Delight wiki](https://github.com/vectorwing/FarmersDelight/wiki) | Current |
| Waystones | The only fast travel | [Waystones 1.21.1 docs](https://mods.twelveiterations.com/minecraft/waystones/1.21.1) | Exact version |
| Exposure | Cameras, film, photography | [Exposure docs](https://moddedmc.wiki/en/project/exposure/latest/docs) | Current, very complete |
| Snow Real Magic | Snow layers, melting | [Snow Real Magic](https://github.com/Snownee/SnowRealMagic) | Current |
| Simple Voice Chat | Proximity voice | [Voice chat wiki](https://modrepo.de/minecraft/voicechat/wiki/installation) | Current |
| Mowzie's Mobs | Bosses, structures, their gear | [Mowzie's Mobs guide](https://mc-wiki.net/mowzies-mobs/) | 1.21.1, community-made |

Two caveats on that table:

- **Mowzie's Mobs** link is a community wiki generated from the mod itself, not the author's own text.
  It is accurate about structures, recipes and version changes, which is what you want it for, but
  treat its prose as a fan site rather than an authority.
- Some of these docs are **for the mod in general**, while this server has configured the mod. Where
  they disagree, this wiki is right. [[Travel]] beats the Waystones docs on cost and ownership, for
  example, because the settings are ours.

## Useful, but written for an older version

These are the right pages, just check the version before trusting a number.

| Mod | Link | Drift |
| --- | --- | --- |
| Tough As Nails | [wiki](https://github.com/Glitchfiend/ToughAsNails/wiki) | 23 pages, written before the 1.21 port. The mechanics are right, the numbers may not be. Our [[Cold]] and [[Thirst]] pages win |
| Comforts | [wiki](https://github.com/illusivesoulworks/comforts/wiki) | Edited 2017. Item behaviour still matches, config keys may not |
| Beautify | [wiki](https://github.com/Pandarix/Beautify/wiki) | Edited 2022. Recipes for the decor items are still useful |
| Aquaculture | [wiki](https://github.com/TeamMetallurgy/Aquaculture/wiki) | Edited 2025 but stops around 1.20. Rods and hooks are described, 1.21.1 loot may differ |
| Lootr | [wiki](https://github.com/LootrMinecraft/Lootr/wiki) | Edited 2022. How per-player loot chests work has not changed, the config has |

## Thin or absent, so this wiki is the reference

For these, the official "documentation" is a Modrinth blurb, a stub wiki, or developer notes. The
player-facing explanation lives here.

| Mod | Why it is here instead | Covered in |
| --- | --- | --- |
| Better Combat | Wiki is two pages, one of them an internal test note | [[Combat]] |
| Shield Expansion | README explains the parry idea but gives no tiers or numbers | [[Combat]] |
| Stamina For Tweakers | A long feature and config list, no explanation of play | [[Stamina]] |
| Spice of Life: Onion | Scoring and thresholds live only in the in-game book and config | [[Food]] |
| Touhou Little Maid | Official docs are an intro plus developer guides, largely in Chinese | [[Maids]] |
| Immersive Melodies | Wiki covers config and custom songs only, not instruments | [[Looks and Comfort]] |
| Terralith | Official wiki exists but sits behind a bot check; the reliable link is the [Modrinth page](https://modrinth.com/mod/terralith) | [[The World]] |
| Nature's Compass | Thin, but enough: right-click for the biome list, shift-right-click resets | [[Travel]] |
| Right Click Harvest | Modrinth blurb only, no wiki; the rule is ours | [[Survival Recipes]] |

## No documentation worth linking

These are either self-evident in game or best learned from JEI. Do not go looking for a wiki.

| Mod | What to do instead |
| --- | --- |
| YUNG's Better Dungeons and family | Just go and find them. The Modrinth blurb names the structures |
| Dungeons Arise | Same. 30+ structures, no list anywhere |
| Handcrafted, Chipped, Beautify | JEI. There are thousands of blocks and no catalogue worth reading |
| Jade | Hover at things. That is the mod |
| JEI | Press `R` and `U`. The wiki is for mod developers, not players |
| TrashSlot | Its [own small page](https://mods.twelveiterations.com/minecraft/trashslot) covers the four keys, which is the whole mod |

## The in-game books

For several mods the best documentation is already installed:

- **Cirno's Field Guide** is the short version of this wiki.
- **Memorizable Gensokyo** is the maid mod's own guide.
- Almost every content mod ships a Patchouli book. If you find one in a chest or get one on join,
  it is usually better than anything online.

## Related

- [[Server Settings]] for what is configured differently
- [[Commands]] for what you can run
