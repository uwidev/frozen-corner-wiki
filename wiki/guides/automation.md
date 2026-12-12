# Automation and Gadgets

There is no tech mod in this pack: no Create, no power grid, no machine that runs a factory while
you sleep. What it has is vanilla redstone, the vanilla crafter, and a small set of blocks from
Quark, one of which is a real item pipe. Between them, a base can move its own items, breed its own
animals and keep a chest wall in order.

This page is for the player who likes making the base work. It lists the blocks that move things,
what each one actually does here, and a few builds worth trying first. Everything on it is stock
content in the 1.4.1 pack.

## Start with the chute

A **Chute** is a small block that drops items. It comes from Quark, the mod behind most of the small
blocks in the pack, and it is the simplest automation block here: no inventory, no settings, no
power.

The idea is a shaft in block form. Whatever reaches a chute leaves its bottom at once and lands in
the middle of the block below. A hopper line that ends in a chute becomes a drain, and a chute over
a hole becomes the mouth of a drop shaft.

- **It has no inventory.** An item pushed in by a hopper, dropper or pipe leaves the bottom at
  once.
- **Any automation can feed it.** A hopper or dropper pushing into it is enough; nothing sits inside
  and nothing needs to be powered.
- **It can be switched off.** A redstone signal stops it, and so does a solid block underneath.
- **It drops through hollow logs**, which makes a hidden, climbable shaft.
- **It is cheap:** four planks and three sticks, so it is an early-game experiment, not a project.

Use it when a hopper line will not fit, when the trip is straight down, or when you want the drop to
land in an exact spot.

## Vanilla plumbing

The workhorses are vanilla. The notes are what matters on this server.

| Block | What it does | Worth knowing |
| --- | --- | --- |
| Hopper | Pulls from the container above, pushes into the one it faces | One item every 8 ticks, so 2.5 items a second |
| Dropper | Pushes into a container, otherwise drops the item | The face it points at decides where the item goes |
| Dispenser | Uses the item it holds | Quark lets it place blocks, so it plants seeds; water, lava and fire stay excluded |
| Observer | Pulses when the block it watches changes | The way to turn a change into a signal |
| Crafter | A nine-slot grid that crafts on a pulse | Lock the unused slots; a hopper below pulls ingredients, not the product |
| Hopper minecart | A hopper on rails | The classic way to empty a farm floor or a chest wall |
| Comparator | Reads how full a container is | The base of every vanilla sorter |

The crafter is the one most people miss. It is new in 1.21: nine slots, each one lockable by
clicking it while empty, so a shaped recipe can be set once and left. A pulse crafts one item after
four game ticks, and the result goes into the container it faces, or onto the floor if there is
none. It costs five iron, two redstone, a crafting table and a dropper, and JEI has the shape.

## Quark's automation blocks

The chute is one of a set of automation blocks that Quark adds. The others, and what each one is
good for:

| Block | What it is for | Cost and catch |
| --- | --- | --- |
| Copper Pipe | Moves items between containers | 2 copper and a glass block make 6; no filtering |
| Encased Pipe | The glass-cased pipe | A pipe and a glass block; same item rules |
| Feeding Trough | Feeds and breeds nearby animals | 5 planks and wheat; no XP, and 32 animals nearby stop breeding |
| Iron Rod | A piston-driven drill | 2 iron and an end rod; it breaks what the piston could push |
| Gravisand | Sand that falls on a signal, and floats when it cannot fall | 8 sand and an ender pearl make 8; comparator output 15 |
| Magnet | Pushes and pulls iron and copper blocks | Late game: the recipe wants a chorus fruit |
| Ender Watcher | Redstone output when a player looks at it | 4 obsidian, 4 redstone and an eye of ender; stronger near the centre |
| Redstone Randomizer | Sends a signal to one of two sides at random | A comparator-shaped recipe with prismarine crystals |
| Obsidian Pressure Plate | A plate only players trigger | Two obsidian |
| Iron and Gold Buttons | Long and short pulses | Gold is 2 redstone ticks, iron is 5 seconds |

Two more are behaviours rather than blocks, and both matter for a base that moves:

- **Pistons move tile entities.** Chests, furnaces, hoppers and most other containers can be pushed
  and pulled, so a storage wall can slide. A block that cannot move properly breaks and spills its
  contents, and spawners, ender chests and enchanting tables are refused outright. Test the move
  before the chest is full.
- **Dispensers place blocks.** A dispenser with seeds plants them, and one with a block places it.
  That is the closest the pack gets to planting for you, and bone meal in a dispenser still grows
  what is already in the ground.

## Copper pipes in practice

The pipe is the only long-distance item transport the pack has, and it is deliberately simple.

- **The path is chosen per item, not by you.** Down first, then forward, then a random side, and up
  only when nothing else is open. There is no filter and no destination.
- **A powered pipe is closed.** One redstone signal stops items at that pipe.
- **A comparator reads the pipe.** That is the only gauge you get.
- **A jam breaks it.** More than 16 items inside one pipe breaks it, and a container that will not
  take an item sends it back the way it came.

A run is a line, not a network: one chest to one chest is the shape that works.

## Builds to try first

**The drop shaft.** A chest, a hopper under it, a chute under the hopper, and a hollow log column
down to a second chest. Mining loot goes down a level without a rail, and the landing is exactly
centred.

**The auto-crafter.** Lock a crafter for the recipe you want (sticks are the easy first), feed it
with a hopper, pulse it with a lever (or a repeater clock once it works), and put a chest against
its face. It turns a stack of planks into sticks while you do something else. Remember the hopper
trap: put a hopper under it and it pulls your ingredients out.

**The trough pen.** One trough with a stack of wheat or carrots inside, and the animals come to eat
and breed. There is no XP in it, and a crowded pen eats without breeding, so the trough rewards a
pen you were going to build anyway.

**The piston wall.** Chests on a piston line slide as one unit. Clear the space first and test with
an empty chest, because a failed move breaks the block and drops the contents.

## What this pack will not do

- **No filters.** Pipes have no item filter and no sorting, and nothing here does it for you.
  Sorting is still vanilla: comparator locks, hopper minecarts and a chest wall.
- **No auto-harvest.** Right Click Harvest is a player action. A dispenser can plant seeds and
  apply bone meal, but the harvest is yours. See [[Farming]].
- **No power.** Nothing burns fuel to run. Redstone is the whole control system.
- **No water streams.** Exposed water freezes in this world, so a conveyor made of water has to be
  indoors and lit, or it stops being water. See [[Farming]].
- **Snow buries.** Snow builds up to about a block and a half outdoors, so keep the moving parts
  under a roof.

## Related

- What the containers are, and which one holds what: [[Storage]]
- The water rule and the pen: [[Farming]]
- The kitchen the base is feeding: [[Cooking]]
- Looking up a recipe or a use: [[Finding Things Out]]
