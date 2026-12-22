# Everlasting Winter

The mod that makes the snow permanent. Every other page in this wiki assumes it.

## What it changes

- **Snowfall never stops.** Day, night, storm, clear sky: the sky does not matter.
- **Snow piles up in layers**, one at a time, until it reaches the configured ceiling.
- It settles **on leaves** and still reaches the ground under the tree.
- It **buries** grass, flowers, tall plants, paths, roofs, doorways and holes.
- **Zombies and skeletons do not burn** in daylight while it is snowing.
- **The rain state is pinned on.** The mod forces `Level.isRaining()` true on both sides, so vanilla checks that read it, the bee gates among them, treat every day as rainy. The built-in workaround for bees needs a roof; see [[A Flower Room]].

## How much snow, on this server

| Setting | Value | What you see |
| --- | --- | --- |
| Constant snowfall | On | It never clears |
| Snow ceiling | 12 layers | A block and a half on the highest piles |
| Snow on leaves | 4 layers | Trees stay trees |
| Crops and farmland | Kept | A snowed-in field keeps producing |
| Dirt paths | Kept | Paths stay paths, under the snow |
| Torches | Kept | Torches are not buried |
| Powder snow | Off | No hidden deep-snow traps from the drifts |
| Frosted leaves | On | Leaves take a pale winter tint |

Eight layers make one block, so a 12-layer pile is a block and a half and will bury a fence post. Snow
only settles where a vanilla snow layer could stay, so iron bars, glass panes, chains and fences stay
clear.

Snow does not kill crops here, and it does not eat your paths. It just hides them. Shovel what you
want to use.

## Snow and cold are different

The snow is the **weather**. Your body temperature tier is a separate system, driven by the server's
own biome tags. That is why a desert can be under snow and still count as a **mild** biome for body
temperature. The flakes are everywhere; the cold is where the tags say it is.

Two useful consequences:

- **Snowfall costs no body heat.** Standing in the open in a snowstorm is not worse than standing in
  the open on a quiet night. The tier is what hurts.
- **Torches are kept but are still not heat.** They light a path and never warm you. See [[Heat and
  Warmth]].

## Living with it

- **Shovel as you go.** Snow covers holes, drops, saplings and the mouth of the cave you were about to
  use. A flat white surface is not a floor you can trust.
- **Build for the snow.** Roof pitch, doorways and paths are base design, covered in
  [[A Warm Base]].
- **Keep flower beds under a full-block roof.** Open beds lose their flowers one at a time; the
  build and the roofed greenhouse are in [[A Flower Room]].
- **Snow melts near light.** Snow Real Magic melts layers by light, but the full snow block that
  appears at eight layers has no random tick of its own. The Snow Thaw companion gives that block a
  random tick, turns it back into an eight-layer stack under block light, and stops new snow from
  accumulating in the same radius. A glowstone clears snow out to three blocks and a torch out to
  two; inside that radius a lit patch stays clear, while outside it the blizzard still wins. See
  [[The Custom Layer]].
- **Snow does not give snowballs by the shovelful.** The server replaces the vanilla snow layer loot
  so a layer drops nothing unless the tool has Silk Touch, which returns the snow itself. Snowballs
  come from snow blocks, from snow golems and from the usual loot, so they are still a real weapon,
  just a deliberate one. See [[Snowy Spirit]] for what else snow is good for.

## How it fits here

- **Snow Real Magic** stacks snow layers and melts them by light, next to this mod's own piling. The two
  agree most of the time. When drifts misbehave, test with Snow Real Magic disabled before blaming the
  winter engine.
- **Snow Thaw** is the server companion for the full block that eight layers make. It gives that
  block a random tick, converts it back into layers under light, and blocks chunk-tick accumulation
  above block light 11, so the 12-layer look survives but a lit patch is not refilled.
- **Cold Coverage** scales freeze damage by armour pieces, so the snow depth never matters to your body
  temperature. What matters is the biome tag and what you are wearing. See [[Cold]].
- **Snowy Spirit's sleds** only make sense in a world where the snow does not melt. The sled, the
  shovelled path and the 12 layer ceiling are one design.
- **Upgraded golems are cheap to feed.** A snow block still returns four snowballs to an ordinary
  shovel, while a broken layer gives nothing, so a golem turret next to a shovelled path never runs
  dry. See [[Winter Overhaul]].

## The weather commands

`/weather` still runs and the mod overrides what falls, so `/weather clear` gives you a clear sky and
snow anyway. When the game says it is raining, it means snow. When it says thundering, it means a
heavier storm.

`/everlastingwinter status` exists but is operator only. Players cannot change any of it, which is the
point.

## Read more upstream

**Upstream:** the [Everlasting Winter page](https://modrinth.com/mod/everlasting-winter) lists every
setting and command. There is no wiki. The values on this page are the server's, not the mod's
defaults: the depth, the kept crops, the kept paths and the off powder snow are all choices.

## Related

- The tiers, the armour gradient and frostbite: [[Cold]]
- What actually warms you: [[Heat and Warmth]]
- Sleds, gingerbread and village decorations: [[Snowy Spirit]]
- Scarves, skates and snow golems: [[Winter Overhaul]]
