# Custom Items

This pack adds sixteen custom items: three the maid overhaul crafts, three music items from Phonon
Discs, two staff tools for graves, and eight legacy Boss Lairs keepsakes. They are registered items with names, models and built-in
descriptions, so they appear in the creative menu and in JEI. Their tooltips say what each one
does.

## Craftable items

These three are ordinary survival items, crafted at a crafting table. Every recipe is in JEI; press
`R` on the item in JEI to see the layout. All three are in the creative **Tools and Utilities** tab
and are searchable in JEI.

| Item | Item id | What it does |
| --- | --- | --- |
| [[Family Charm]] | `maidoverhaul:family_charm` | Starts a three-day gestation on a maid at favor 10; consumed on success |
| [[Maid Stance Tool]] | `maidoverhaul:maid_stance_tool` | Labels and binds to a maid, then cycles her task with a left click |
| [[Maid Whistle]] | `maidoverhaul:maid_whistle` | Orders your Attack-stance maids onto the hostile under your crosshair |

The description of each item is part of the item itself, so it shows in the creative menu, in JEI
and in a survival inventory. The maid items and their recipes arrive with the maid overhaul
companions.

## Music items

These three are ordinary survival items from Phonon Discs. They are in the creative **Tools and
Utilities** tab and in JEI, with their uses in the tooltip. The recipes are in JEI and described on
[[Phonon]].

| Item | Item id | What it does |
| --- | --- | --- |
| Blank Music Disc | `phonondiscs:blank_disc` | Crafted two at a time from four glass around an amethyst shard; consumed to burn a Custom Music Disc |
| Disc Burner | `phonondiscs:disc_burner` | Carry it and right-click to open the Disc Burner screen; needed to add links and burn discs |
| Custom Music Disc | `phonondiscs:custom_disc` | Burned at a Disc Burner with a library track, then played in a vanilla jukebox; smelts back into one Blank Music Disc |

The vanilla jukebox uses its normal recipe: eight planks around a diamond. Phonon's boombox is
enabled for creative players and operators, but it has no crafting recipe here and a maid cannot
randomly gift one. The Speaker block remains disabled. See [[Phonon]].

## Staff-only grave tools

The two grave tools are not craftable. They are registered on both sides because the item registry
has to match, and they are in the creative **Tools and Utilities** tab and in JEI, with their own
descriptions. Staff get both with:

```
/function frostgrave:admin/give_tools
```

The command needs permission level 2. The held item is the permission: the pack checks the item,
not a permission grade, so give these only to staff.

| Item | Item id | What it does |
| --- | --- | --- |
| [[Grave Returner]] | `gravetools:grave_returner` | Empties a gravestone into its owner's inventory, if the owner is online |
| [[Grave Buster]] | `gravetools:grave_buster` | Destroys a gravestone, its displays and everything stored in it |

## Legacy keepsakes

[[Legacy Boss Trophies and Seals]] covers the eight inert items (`bosslairs:trophy_*` and
`bosslairs:seal_*`) left from the retired Boss Lairs altar. They have no recipe and no source in
survival; no boss drops them now. They are in the creative **Functional Blocks** tab and in JEI so
old saves and creative building still have them.

## Related

- The music system and its controls: [[Phonon]]
- How a grave works: [[Death]]
- Maids, stances and the custom tools: [[Touhou Little Maid]] and [[Maid Combat]]
- What the four bosses that used to drop keepsakes do now: [[Boss Respawn]] and [[Raid Bosses]]
- Where recipes are looked up in game: [[Finding Things Out]] and [[Survival Recipes]]
