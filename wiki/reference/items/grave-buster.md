# Grave Buster

The Grave Buster is a staff-only grave tool. Right-click a gravestone within reach to destroy the
grave, its displays and everything stored in it. There is no undo, and the owner is not asked.

| | |
| --- | --- |
| Item id | `gravetools:grave_buster` |
| Stack size | 1 |
| Crafted | No recipe |
| Creative and JEI | Tools and Utilities creative tab and JEI |
| Staff source | `/function frostgrave:admin/give_tools` |

The give function hands out both grave tools and needs permission level 2. Any player holding the
item can use it, so give it only to staff. Both sides need the Grave Tools jar, so a client without
the companion was already refused by the registry check.

## Description

The item's built-in gray description reads:

- Right-click a gravestone to destroy it
- and everything stored inside.
- This cannot be undone.

The item name is light purple, matching the old nether-star version. It uses the vanilla nether
star texture.

## How to use it

1. Stand within your entity interaction range of a gravestone.
2. Hold the Grave Buster and right-click the gravestone.
3. The tool prints the grave's position, id, owner and age in chat, then destroys the grave and
   everything stored in it.
4. Chat warns "Grave destroyed. Its items are gone." as the grave is removed.

There is no confirmation, no second click and no recovery from the tool. If the owner needs the
items, use the [[Grave Returner]] instead.

## Limits and warnings

- Only the nearest gravestone in reach is handled, the same search the staff command uses.
- The old component-named nether star with `custom_data frostgrave_tool` is still accepted by the
  datapack, so a tool handed out before the Grave Tools items existed keeps working.
- Five of the `/function frostgrave:admin/clean*` commands also destroy graves, and `clean_all`
  only runs after a second call within 30 seconds. This tool is the single-grave action.

## Related

- What the other grave commands do: [[Death]]
- The safe counterpart: [[Grave Returner]]
- The other custom items: [[Custom Items]]
