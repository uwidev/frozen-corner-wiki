# Automation Additions

This page assumes you know vanilla automation: hoppers and droppers move items, dispensers use them,
the crafter crafts, and redstone controls it. It is about the layer the pack adds on top of that,
which means Quark's automation blocks and the three vanilla behaviours Quark changes. The vanilla
half is [[Vanilla Automation]].

Everything here is stock content in the 1.4.1 pack.

## The chute

A **Chute** is a small block that drops items. It comes from Quark, the mod behind most of the small
blocks in the pack, and it fills a gap vanilla leaves: a hopper only moves items between containers,
and a dropper that drops into the world has to be fed like one more container. The chute is a block
whose whole job is to be the drop point.

The idea is a shaft in block form. Whatever reaches a chute leaves its bottom at once and lands in
the middle of the block below. A hopper line that ends in a chute becomes a drain, and a chute over
a hole becomes the mouth of a drop shaft.

- **It has no inventory.** An item pushed in by a hopper, dropper or pipe leaves the bottom at once.
- **Any automation can feed it.** A hopper or dropper pushing into it is enough; nothing sits inside
  and nothing needs to be powered.
- **It can be switched off.** A redstone signal stops it, and so does a solid block underneath.
- **It drops through hollow logs**, which makes a hidden, climbable shaft.
- **It is cheap:** four planks and three sticks, so it is an early-game experiment, not a project.

Use it when a hopper line will not fit, when the trip is straight down, or when you want the drop to
land in an exact spot.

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

## Vanilla blocks with changed behaviour

Three familiar blocks do more than vanilla. All three are Quark modules, all enabled here, and all
worth testing before a build depends on them.

- **Dispensers place blocks.** A dispenser with seeds plants them, and one with a block places it,
  rotated forward. Water, lava and fire are refused. Bone meal in a dispenser still grows what is
  already planted, so this is the closest the pack comes to an auto-farm.
- **Pistons move containers.** Chests, furnaces, hoppers and most other containers can be pushed and
  pulled, so a storage wall can slide. Spawners, ender chests and enchanting tables are refused
  outright, and a block that cannot move cleanly breaks and spills its contents, so test with an
  empty chest.
- **Chains connect blocks.** A chain between two blocks counts as a connection when a piston moves
  one of them, so a chain can carry the movement to what hangs from it.

## Copper pipes in practice

The pipe is the only long-distance item transport the pack has, and it is deliberately simple.

- **The path is chosen per item, not by you.** Down first, then forward, then a random side, and up
  only when nothing else is open. There is no filter and no destination.
- **A powered pipe is closed.** One redstone signal stops items at that pipe.
- **A comparator reads the pipe.** That is the only gauge you get.
- **A jam breaks it.** More than 16 items inside one pipe breaks it, and a container that will not
  take an item sends it back the way it came.

A run is a line, not a network: one chest to one chest is the shape that works.

## Builds that use the additions

**The drop shaft.** A chest, a hopper under it, a chute under the hopper, and a hollow log column
down to a second chest. Mining loot goes down a level without a rail, and the landing is exactly
centred.

**The trough pen.** One trough with a stack of wheat or carrots inside, and the animals come to eat
and breed. There is no XP in it, and a crowded pen eats without breeding, so the trough rewards a
pen you were going to build anyway.

**The pipe run.** A chest, a hopper to insert, a line of pipes to the second chest, and a comparator
on one pipe to see the load. Keep it one path: where two sideways runs meet, every item picks one at random.

**The piston wall.** Chests on a piston line slide as one unit. Clear the space first and test with
an empty chest, because a failed move breaks the block and drops the contents.

## What the additions still will not do

- **No filters, and no sorting.** Pipes have no item filter, and nothing else here sorts for you.
  Sorting is still vanilla comparator work.
- **The best tricks are gated.** A magnet wants a chorus fruit and an iron rod wants an end rod, so
  the two biggest gadgets wait for the End. The chute, the trough and the pipes are the early ones.
- **No farm block.** A dispenser can plant seeds and apply bone meal, and a piston can break a grown
  crop, but nothing plants and harvests on its own.
- **The world still wins.** Water freezes and snow buries, so the outdoor caveats in
  [[Vanilla Automation]] apply to these blocks too.

## Related

- The vanilla layer this sits on: [[Vanilla Automation]]
- The containers it feeds: [[Storage]]
- The water rule and the trough pen: [[Farming]]
