# A Flower Room

Snow takes an exposed flower bed and does not give the flowers back. A roof of full blocks keeps
them alive, and that is the whole trick. The same roof also decides whether a hive fills: with the
server's Rain Bees companion, a covered flower bed with a nest or hive under the same cover is a
working greenhouse.

## Why flowers need a roof

- **Exposed flowers are replaced.** Everlasting Winter's snow tick looks at the top of each column
  and swaps flowers, grass and tall plants for snow layers. Nothing drops, so a flower you meant to
  keep is simply gone.
- **A tree is not a roof.** Snow settles on leaves, and the tick still reaches the ground under the
  canopy now and then.
- **The tick only looks at the top of a column.** Put a roof over the bed and the top becomes the
  roof. The blocks below it are never the target.
- **Use full blocks.** Glass blocks, planks, stone and dirt all count. A pane, a bar, a fence, a
  trapdoor or a single slab does not: the snow tick looks straight past it to the flower below.

| Roof block | Protects the bed? | Counts as a roof for bees? |
| --- | --- | --- |
| Glass block, planks, stone, dirt | Yes | Yes |
| Glass pane, iron bars, fence, trapdoor, single slab | No | No |
| Leaves (a tree canopy) | Not reliably | No |

The two checks read the same heightmap, so whatever keeps the snow off the bed is also what makes
the spot count as covered.

## Build one

- **Roof first.** One layer of full blocks over the whole bed, extending a block past the dirt on
  every side. Walls are optional; a roof on four posts is enough.
- **Bed and air.** Plant the flowers on dirt, grass blocks or farmland, and leave the block above
  each flower open.
- **Glass is the easy roof.** Glass blocks let the daylight through, so the room needs nothing else
  to stay bright. A solid roof makes a dark room; add a torch or lantern if you want to see the bed
  and use the room.
- **Add a hive under the cover.** A crafted beehive, or a nest brought in with Silk Touch, goes
  under the same roof as the flowers. Keep the flowers within about five blocks of the hive and
  leave the bees room to fly.
- **Cover the hive too.** A roof over the flowers alone is not enough. The hive and the flowers
  both have to be under the roof, and enough of the flight path between them that a bee does not
  leave cover in the rain.
- **Heat is for you, not the flowers.** Nothing in the room needs to be warm. If you plan to stand
  in it, treat it like any other room; see [[Heat and Warmth]].
- **Gather before you build.** Wild flowers vanish when the snow gets them. Pick what you want
  first, and grab a few from a village plot or a flower forest on the way.

## What flowers are for

- **Dyes.** Every flower crafts into its dye.
- **Suspicious stew.** A bowl, a brown mushroom, a red mushroom and any flower. The flower picks
  the effect.
- **Bee breeding.** Two bees fed any flower item breed. That works from the item in your hand, so
  you can raise bees without a single live flower. The baby still needs a nest or hive.
- **A honey farm.** This is the room's main job. A hive and flowers under one roof fill with honey
  during the day.

## The greenhouse: getting honey

- **The game always thinks it is raining.** Everlasting Winter does not only draw snow; it pins the
  server's rain state on. A vanilla bee checks that state and will not leave its nest or hive while
  it is raining, or at night. Rain Bees, a server-only companion, lets a bee ignore rain only where
  a roof covers it, so in the open the vanilla check still holds. The weather itself is covered in
  [[Everlasting Winter]].
- **A covered hive lets the bees out.** The hive's release check reads the hive's own position, so
  a hive under a roof releases its bees in the rain and an open hive stays shut.
- **A covered bee stays out.** The bee's own checks read its position, so a bee under the roof
  keeps pollinating and comes home with nectar. A bee that leaves the roof in rain gives up the
  trip and turns home.
- **Nectar brings honey.** Every delivery raises the hive's honey level. At level five, shears
  give three honeycomb and a glass bottle gives a honey bottle.
- **Wild nests start empty.** A nest on a tree holds two or three bees and no honey. Silk Touch
  moves it with the bees inside; breaking it without Silk Touch lets them out angry. Once covered
  with flowers, a moved nest fills like any other hive.
- **Night still calls them home.** The roof changes rain only. Tired bees, nectar carriers and the
  night return run as in vanilla.
- **The Nether and End are not a shortcut.** The forced weather applies in every dimension, and a
  dimension with a fixed time counts as night, so a hive there still keeps its bees inside, roof or
  not.

## What it unlocks

- **From honeycomb:** candles, waxed copper, beehives, honeycomb blocks, Quark's waxed corundum,
  Supplementaries' waxed copper sconces and Snowy Spirit's candy canes.
- **From honey bottles:** honey blocks, honey bottles as food, Farmer's Delight's honey cookie and
  honey glazed ham, Youkai's Feasts' honey glazed cucumber, Festive Delight's gingerbread and
  Christmas tea, and the honey some fumo treats want.

## If the roof is missing

Without a roof the room only grows flowers. The bee checks stay shut in the open, so an open hive
or a flower bed away from cover gains nothing during the rain. If the server ever turns Rain Bees
off, the whole world drops back to that vanilla behavior.

## Related

- The snow and why flowers disappear: [[Everlasting Winter]]
- Crops, which the snow does keep: [[Farming]]
- Roofs, heat and the rest of the base: [[A Warm Base]]
- The cold as a player problem: [[Heat and Warmth]]
