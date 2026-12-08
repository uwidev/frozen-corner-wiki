# Heat and Warmth

Armour stops frost damage. Heat is what stops the frost slow and makes a place livable. Natural
healing also stops while you are freezing, so warmth is what brings it back; food cannot out-heal
the frost.

## How heat reaches you

Heat does not radiate out of a block in every direction. When your temperature is worked out, the game
walks the open space you are standing in, one step per block, and counts the hot blocks it touches
against the cold blocks in that same space, until it has spent **8 steps counted from your own
block**. It is a fill through open air, not a sphere and not a cube, and the wall it stops at is the
thing it counts.

The eight are spent from you, not measured to the fire. There is no distance to the heat source in
the calculation at all: the fire is simply the last block the walk reaches. That is the whole answer
to the maze question, and it is why a fire at the end of a long spiral does nothing even when it is
a few blocks away through the wall.

Five consequences explain almost every cold room:

- **Walls, floors and glass stop it.** The walk ends at the first solid block, so a fire in the next
  room does nothing and a fire under the floor does nothing: the floor is the first block it meets.
- **The budget is walked, not measured.** Eight steps including the one you stand in, so seven
  blocks of open travel is the practical limit to a fire. A fire ten steps down a crawl or up a
  staircase is out of range however close it is straight through the rock.
- **It fans out in six directions; a maze cannot extend it.** Every block reachable within the budget
  is explored, so a dead end costs nothing and a spiral simply runs out before it arrives. Shortcuts
  count, detours do not, and a diagonal costs two steps because each move is one block in one of six
  directions.
- **One source is enough.** The count only decides whether you get a step, never how big the step is.
  Ten campfires are not warmer than one.
- **Cold blocks subtract.** Soul fire, soul campfire, soul lantern, packed ice, blue ice and a powder
  snow cauldron count as cold in the same space, so a soul campfire next to a normal one cancels it
  and a packed ice cellar is colder than an empty one.

## Where to put the fire

| Placement | Warms the room? |
| --- | --- |
| Campfire or fire on the floor, open to the room | Yes |
| Fire in a wall recess or hearth, open on one side | Yes |
| Magma block as the floor tile you stand on | Yes |
| Hanging lantern or sconce, exposed to the room | Yes |
| Fire in a hole in the floor, open at the top | Yes |
| Fire under a solid floor, or in a cellar under the room | No. The floor is the block it counts |
| Fire in the next room, behind a wall or a window | No |
| Soul campfire instead of a campfire | No, it is a cold block |

Doors, trapdoors, water, leaves and thin blocks are open to heat, so a hearth in a doorway or a fire
under a closed trapdoor still counts. Full blocks and glass are not. If a room is mysteriously cold,
the usual causes are a solid floor over the fire, a soul fire, or enough ice nearby to outvote it.

The 8 is a server setting, so treat it as the current budget rather than a law. What it measures is
open air you can walk, and that is why "make the room bigger" can push you out of range while adding
a doorway can bring you back in. It is also why a fire behind a one block wall is worth nothing while
the same fire at the same distance in an open room is worth everything.

The number is also a performance number, and that is why it is eight rather than twelve. The walk
runs for every player every tick, and a bigger budget covers a volume instead of a line, so the cost
grows fast: twelve was enough to pull a six player server to about nine ticks per second. Eight is
the largest budget the server carries comfortably, and wide open halls are the expensive case. If a
hall feels cold, a second fire is cheaper than asking for a bigger radius.

## What counts as heat

| Warm | Not warm |
| --- | --- |
| Fire and campfire | Torches |
| Stove, oven, furnace | Lanterns in your hand (they must be placed) |
| Lantern, lamp, sconce, candelabra | Packed ice, blue ice, powder snow cauldron |
| Glowstone, lava, magma block, lava cauldron | Soul fire, soul campfire, soul lantern |
| Fairy lights and the content mods' warm lamps | Anything you are merely holding |

The soul rule catches people out. A normal campfire is warm. A **soul** campfire is not, and neither
is soul fire or a soul lantern, even though all three look like fire and light. They are cold blocks:
they do not merely fail to warm the room, they count against the fire that is trying to. If your base
is cold and you cannot work out why, check what colour the flames are.

Plain ice is in neither column. It is not a heat source, and unlike packed ice it does not actively
chill either.

## The heat is checked per player

The 8 block walk starts at your own feet, and it starts one block up if you are standing inside a
block, which is what happens in a deep snow drift. Two players in the same room normally agree, but
a divider in the middle of it can leave one of them warm and the other not, and a player standing in
a doorway is in both rooms at once.

## Wool

Wool is a second, portable layer of warmth, and it stacks with a heat source:

- Two wool pieces add **one step** of warmth.
- A full wool set adds **two steps**.

A wool set plus a nearby fire is the cheapest way to make a freezing biome comfortable.

## Hot food

Soups, teas and hot dishes from Farmer's Delight and Youkai's Feasts count as body warmth when
eaten. They carry the warmth with you, which makes them the right thing to eat before a long walk
rather than after.

## Building a warm base

A base in a freezing biome wants three things: walls, a heat source in the open space you actually
use, and a roof that survives snow piling on it.

- Put the heat source where you stand, not in a decorative corner, and not under the floor. The walk
  starts at you and open air is what carries it.
- A stove or furnace does double duty. It is heat and it is a workstation.
- Snow builds up in layers and covers roofs and doorways. A flat roof is a shovel job every session.
  A pitched roof sheds it.
- Keep a shovelled path. Snow buries terrain, holes and drops, and a covered doorway at night in a
  freezing biome is how people freeze to death at home.

## Travelling warm

Heat does not travel with you. What travels is wool, hot food eaten before you leave, and a campfire
you can place. The trip checklist, the kit by trip length and the bail rules are in [[Expeditions]].

Three rules of thumb:

- **Eat hot food before you go**, not when you get cold. The warmth is carried, and the window
  matters.
- **Caves below y 50 are milder.** Digging in is a legitimate shelter.
- **Villages are warm, inhabited, and some have a waystone.** They are the refuges of this world.

## Read more upstream

**Upstream:** heat and warmth are Tough As Nails' systems, documented in its
[wiki](https://github.com/Glitchfiend/ToughAsNails/wiki). The 8 block radius, the soul fire exception
and the wool steps are this server's arrangement.
