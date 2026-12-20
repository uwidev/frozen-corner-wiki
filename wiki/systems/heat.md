# Heat and Warmth

Armour softens frost damage. Heat is what stops the frost slow and makes a place livable. Natural
healing also stops while you are freezing, so warmth is what brings it back; food cannot out-heal
the frost.

This page is the mechanic. What to build around it, and how to keep a base usable through the snow,
is in [[A Warm Base]].

## How heat reaches you

Heat does not radiate out of a block in every direction. When your temperature is worked out, the game
walks the open space you are standing in, one step per block, and counts the hot blocks it touches
against the cold blocks in that same space, until it has spent **16 steps counted from your own
block**. It is a fill through open air, not a sphere and not a cube, and the wall it stops at is the
thing it counts.

The sixteen are spent from you, not measured to the fire. There is no distance to the heat source in
the calculation at all: the fire is simply the last block the walk reaches. That is the whole answer
to the maze question, and it is why a fire at the end of a long spiral does nothing even when it is
a few blocks away through the wall.

Five consequences explain almost every cold room:

- **Walls, floors and glass stop it.** The walk ends at the first solid block, so a fire in the next
  room does nothing and a fire under the floor does nothing: the floor is the first block it meets.
- **The budget is walked, not measured.** Sixteen steps including the one you stand in, so fifteen
  blocks of open travel is the practical limit to a fire. A fire twenty steps down a crawl or up a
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

The 16 is a server setting, so treat it as the current budget rather than a law. What it measures is
open air you can walk, and that is why "make the room bigger" can push you out of range while adding
a doorway can bring you back in. It is also why a fire behind a one block wall is worth nothing while
the same fire at the same distance in an open room is worth everything.

The number is also a performance number, and the server carries it in two parts. The walk runs for
every player, and a bigger budget covers a volume instead of a line, so the cost grows fast: twelve
blocks, with every player's walk running every tick, was enough to pull a six player server to about
nine ticks per second, which is why the budget came back down to eight after that test. The second
part is a caching layer added since: a server mod remembers each player's result for a second, so
the walk runs about once a second per player instead of once per tick, for roughly a twentieth of
the cost. That is what pays for sixteen, and sixteen is the ceiling the temperature mod itself
allows, so there is no tuning above it. Wide open halls and open snowfields are still the expensive
case, and the cost arrives as a brief stall when a player's cached value is recomputed rather than
as steady load. If a hall feels cold, a second fire is still cheaper than a bigger radius; if the
server hitches, the cache window is the cheaper dial than the radius.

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

The 16 block walk starts at your own feet, and it starts one block up if you are standing inside a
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

## What travels, and what does not

Heat does not travel with you. Wool does, and so does a hot dish eaten before you leave, and so does
a campfire you can place. That is the whole portable half of the system; the kit list is in
[[Expeditions]].

## Overheating

The hot end is the same shape in reverse. The Nether's four hot biomes run at **hot**, soul sand
valley is **warm**, and the hot dry overworld biomes stay **mild**: the pack tags desert, badlands,
savanna and their Terralith cousins as neutral, so they are not heat sources. The Nether is the only
hot place in the world.

Hot starts the 45 second clock, and while it runs **natural regeneration is suppressed**, so food
does not out-heal the heat. The damage is Tough As Nails' `toughasnails:hyperthermia`, 1 HP every
two seconds, and this server scales it with the same armour coverage as the cold: four pieces leave
a fifth, none leaves all of it. The gradient is on [[Cold#Armour coverage]].

The answers are the mirror of the cold ones:

- **Leaf armour** is the cooling set. Two pieces cool you one step, from hot to warm, which is
  safe for general travel; four cool you two steps, from hot to mild. It is a heat kit only: the
  same pieces chill you in a cold biome, so change before you leave.
- **Soul fire, soul campfires and soul lanterns** (including the Chipped variants and the two soul
  sconces), **packed ice, blue ice** and a **powder snow cauldron** are cooling blocks. They work
  within the same sixteen-step reach as heat.
- **Fire Resistance** stops hyperthermia entirely, so one potion is a three minute answer.
- **Ice cream** gives Internal Chill, a powder snow bucket in hand is a step of cooling, and the
  **Thermoregulator** block burns ice and snow for the same.

The screen edges glow while the heat is on you and the hearts switch to the overheat sprite. That
is the warning that the clock is running, not the damage itself.

## Read more upstream

**Upstream:** heat and warmth are Tough As Nails' systems, documented in its
[wiki](https://github.com/Glitchfiend/ToughAsNails/wiki). The 16 step reach, the soul fire exception
and the wool steps are this server's arrangement.

## Related

- Building around the mechanic: [[A Warm Base]]
- The tiers and frostbite: [[Cold]]
- Wool and hot food in context: [[Food]]
