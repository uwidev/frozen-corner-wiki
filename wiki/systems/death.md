# Death

Death here costs you a walk and a little progress, not your gear. This is the `frostgrave` system,
written for this server.

## What you keep

When you die, you keep:

- Your **hotbar**
- Your **worn armour**
- Your **offhand**
- Your **keepsakes**: maid items, written books, maps, photographs, film and the field guide

These stay on you. You do not have to find them.

## What goes into the grave

The rest of your main inventory goes into a **grave where you fell**. Click it to get everything back.
The stone over it carries your name, so two graves near each other are easy to tell apart.

- Only **you** can open your grave.
- The grave holds the items, so they are not lost, just inconvenient.
- If you die somewhere you cannot get back to, the items wait. They do not vanish on a timer.

## Finding the grave

The grave is placed where the items actually are, which is not always where you died: in a cave, in
a ravine or under a low roof it rises until it sits in open air, so it can end up above the spot you
remember. That is why a death also puts a **Grave Compass** in your inventory.

- The **Locator Bar** draws the grave as a waypoint, tinted red and marked `†`.
- The **compass needle** points at the same place, so you can follow it when the bar is hidden.
- The compass tracks the grave itself, not the death spot, so a grave that rose out of a cave
  points to where it really is.
- It is a normal compass otherwise. It is yours to keep, drop or store.

Retrieving the grave removes the compass, so it cannot point at something that is already empty.
The next death removes the old compass first, so only your newest grave ever has one. Items that stay
with you (hotbar, armour, offhand, keepsakes) never go into the grave and are not behind this.

## What death actually costs

Two things, and both are permanent:

| Cost | Amount | Detail |
| --- | --- | --- |
| Experience | **20 percent** of banked points | Applies to points in completed levels, not partial progress |
| Gear durability | **10 percent** of remaining durability | On worn armour, mainhand and offhand only |

A note on the experience: because every level is 100 XP, the cost is always about a fifth of your
completed levels (see [[Experience]]). At level 10 you drop to about level 8, at level 30 to level
24, and at level 50 to level 40. The death message tells you the exact number, for example "You lost
600 experience points (level 30 to 24)."

A note on the durability: it takes a share of what the item **has left**, not of its maximum. A
fresh diamond chestplate loses 52 of its 528 points. A half-worn one loses half that. A piece nearly
broken loses one or two points. Under the default settings a death can never break a piece outright,
because it always leaves a proportion behind. You will not see a chat message about this; the
durability bars are the only sign.

Items in the grave are never damaged, and items without durability are skipped entirely.

## For staff

Two grave items run the awkward cases, handed out with `/function frostgrave:admin/give_tools`. Both
print the grave's position, id, owner and age before they act, and both have built-in descriptions
and entries in the creative Tools and Utilities tab and JEI.

- **[[Grave Returner]]** (echo shard): moves the stored stacks into the owner's inventory from any
  distance and any dimension. The owner has to be online, because an offline player has no inventory
  to fill; otherwise the grave is kept and chat says so.
- **[[Grave Buster]]** (nether star): destroys the grave, its displays and everything stored in it.
  There is no undo.

The tools match the item, not a permission grade, so give them only to staff. The console route is
still `/function frostgrave:admin/graves`, `clean`, `clean_player` and `clean_all`.

## Why it is built this way

The aim is that death costs you the trip back and a slice of progress, so it stings without erasing
an evening's work. Losing a full kit is what makes people stop exploring. Losing twenty minutes is
what makes them careful.

## Read more upstream

There is nothing to link. This system was written for this server, so this page is the only
documentation that exists for it.

## Related

- Keeping warm so you die less: [[Cold]] and [[Six Habits]]
- Where you respawn, and how to get back: [[Travel]]
