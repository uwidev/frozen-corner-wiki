# Grave Returner

The Grave Returner is a staff-only grave tool. Right-click a gravestone within reach to move its
stored items into the original owner's inventory. The owner must be online. The handoff works from
any distance and any dimension, but the staff member has to be close enough to reach the gravestone
to use the tool.

| | |
| --- | --- |
| Item id | `gravetools:grave_returner` |
| Stack size | 1 |
| Crafted | No recipe |
| Creative and JEI | Tools and Utilities creative tab and JEI |
| Staff source | `/function frostgrave:admin/give_tools` |

The give function hands out both grave tools and needs permission level 2. Any player holding the
item can use it, so give it only to staff. Both sides need the Grave Tools jar, so a client without
the companion was already refused by the registry check.

## Description

The item's built-in gray description reads:

- Right-click a gravestone to send its items
- to the original owner, who must be online.
- The owner can receive them from any distance or dimension.

The item name is aqua, matching the old echo-shard version. It uses the vanilla echo shard texture.

## How to use it

1. Stand within your entity interaction range of a gravestone.
2. Hold the Grave Returner and right-click the gravestone.
3. The tool prints the grave's position, id, owner and age in chat, then checks that the owner is
   online.
4. If the owner is online, the stored stacks go into that player's inventory wherever they are,
   and the grave is removed. If the owner is offline, the grave is kept and chat says "The owner is
   offline, so the grave is kept."

There is no confirmation prompt. The result goes straight to the owner, not to the staff member
holding the tool.

## Limits and warnings

- Only the nearest gravestone in reach is handled, the same search the staff command uses.
- The owner line comes from the pack's generated owner table and falls back to the online player,
  so a stale name in the table still finds a present owner.
- The old component-named echo shard with `custom_data frostgrave_tool` is still accepted by the
  datapack, so a tool handed out before the Grave Tools items existed keeps working.
- This tool only restores the contents. Use the [[Grave Buster]] to destroy a grave, or the
  `/function frostgrave:admin/clean*` console route for cleanup.

## Related

- Death costs, grave contents and the full staff section: [[Death]]
- The destructive counterpart: [[Grave Buster]]
- The other custom items: [[Custom Items]]
