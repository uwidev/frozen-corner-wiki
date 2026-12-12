# Vanilla Automation

Automation in this pack starts with vanilla. There is no tech mod, so the base layer is what the
game already gives you: hoppers and droppers move items, dispensers use them, observers watch for
changes, the crafter crafts, and redstone decides when. A surprising amount of a base can run on
those few blocks.

This page is the vanilla half, from the start, with the parts this world changes called out. What
the pack adds on top of vanilla is its own page: [[Automation Additions]].

## The blocks

| Block | What it does | Worth knowing |
| --- | --- | --- |
| Hopper | Pulls from the container above it, pushes into the container it faces | One item every 8 ticks, so 2.5 items a second; a redstone signal locks it |
| Dropper | Pushes into the container it faces, otherwise drops the item | Can push up into a container above, which is how a dropper line climbs |
| Dispenser | Uses the item it holds | Arrows, bone meal, buckets, shears: it does the right-click for you |
| Observer | Sends a pulse when the block it watches changes | The eye looks at the block being watched |
| Crafter | A nine-slot grid that crafts when it gets a pulse | New in 1.21; lock the slots a recipe does not use |
| Hopper minecart | A hopper on rails | Rides a track and collects what falls on it, so a farm floor does not need a hopper under every block |
| Comparator | Reads how full a container is | The sensor every vanilla sorter is built on |
| Piston | Pushes up to twelve blocks | Containers are not among them in vanilla |

The control layer is ordinary redstone: dust, repeaters, torches, levers, buttons and pressure
plates. Nothing here adds a signal type, so a lever is still a manual switch and a repeater loop is
still the simplest clock.

Two of these blocks behave differently in this pack than in vanilla: dispensers place blocks, and
pistons move containers. Those are Quark additions, and [[Automation Additions]] covers them.

## How the plumbing fits together

Vanilla item work comes down to two jobs, and the blocks split them:

- **Moving items between containers.** A hopper pulls and pushes; a line of hoppers carries one
  chest into another. Hoppers only move items, so they cannot drop anything into the world.
- **Doing something with an item.** A dropper throws or inserts, and a dispenser uses. A dropper
  facing a container inserts; a dropper facing air drops the item.

The hopper is the slow, reliable part: 2.5 items a second, one at a time. It also keeps checking
even when there is nothing to move, so a base full of empty hoppers is a base full of small costs.
Keep a line as short as the job needs.

## The crafter

The crafter is the one block in the list most players have not used yet. It is a nine-slot grid: put
the recipe in it, and a redstone pulse makes it craft once, four game ticks later. The result goes
into the container it faces, or onto the floor if there is none.

Two rules save a build:

- **Lock what the recipe does not use.** Click a slot while it is empty and it turns off, so hoppers
  cannot fill it. That is how a shaped recipe stays shaped when a hopper feeds the grid.
- **The output leaves through the face.** A hopper underneath pulls the ingredients out of the grid,
  not the product, so connect the output side and leave the bottom alone.

The recipe is five iron, two redstone, a crafting table and a dropper; JEI has the shape.

## Builds that are pure vanilla

**The chest line.** A chest, a hopper under it, and a second chest for the hopper to feed. Every
storage wall is a variation on this.

**The auto-crafter.** Lock the slots for the recipe you want (sticks are the easy first), feed the
grid with a hopper, pulse it with a lever or a repeater clock, and put a chest against its face.

**The farm-floor collector.** Run a hopper minecart under the pen or the field. It picks up what
falls and delivers it to a chest at the end of the track, which beats a hopper under every block.

**The sorter.** Vanilla sorting is a comparator trick: a hopper holds a sample of the item plus
renamed filler items, so the fill level only moves when a matching item arrives, and that change
unlocks the next hopper. It is fiddly the first time, and it is the only sorting here.

## This world's wrinkles

- **Water freezes.** An exposed water block freezes over, so a water stream used as an item conveyor
  has to be indoors and lit. The farm water rule is the same one: see [[Farming]].
- **Snow buries.** Snow builds up to about a block and a half outdoors, so keep the moving parts
  under a roof.
- **Hoppers tick.** Empty or full, a hopper still runs its check. Build only the line the base uses.

## What vanilla alone cannot do

- **No filter block.** Sorting is the comparator trick above, and there is no block that does it for
  you.
- **No farm block.** A dispenser can apply bone meal and a piston can break a grown crop, but nothing
  plants and harvests on its own. See [[Farming]] for the player version.
- **No pipes.** A long move is hoppers all the way, at 2.5 items a second and a tick cost per
  hopper. That is the gap [[Automation Additions]] fills.
- **No power.** Nothing burns fuel to run; redstone is the whole control system.

## Related

- The additions on top of this: [[Automation Additions]]
- What the containers are: [[Storage]]
- The field the farm floor is under: [[Farming]]
- Looking up a recipe or a use: [[Finding Things Out]]
