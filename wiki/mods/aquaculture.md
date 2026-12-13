# Aquaculture

The fishing overhaul. It leaves the vanilla rod alone and builds a bench beside it: 33 fish, five
rods, nine hooks, three baits, a tackle box to fit them in, and one metal at the bottom of the loot.

## The fish

Two ways to meet them: cast for one, or watch the water. Most have a bucket and can be carried home
alive; the turtles get spawn eggs instead.

The catch is picked by biome family, not by how the water looks. The mod reads the conventional
biome tags, so a cold beach, a jungle river and a mushroom shore each have their own list.

| Water | Fish |
| --- | --- |
| Cold ocean and cold beach | Atlantic Cod, Blackfish, Pacific Halibut, Pollock, Pink Salmon, Rainbow Trout |
| Ocean and beach, any temperature | Atlantic Herring, Atlantic Halibut, Jellyfish, Red Grouper, Tuna |
| Rivers and inland water | Bluegill, Carp, Minnow, Perch, Brown Trout, Muskellunge, Smallmouth Bass, Gar, Catfish |
| Dry and desert water | Bayad, Boulti, Capitaine, Synodontis |
| Jungle | Arapaima, Piranha, Tambaqui, Arrau Turtle |
| Swamp | Leech, Box Turtle |
| Mushroom fields | Brown Shrooma, Red Shrooma |

Three things the table hides:

- **The cold list is extra, not instead.** A cold-tagged ocean rolls the cold list and the general
  ocean list, so herring, jellyfish and tuna share the water with cod and halibut.
- **Frozen biomes lose three.** Gar, Catfish and Smallmouth Bass are excluded from biomes tagged
  snowy. The rest of the inland list does not mind the cold.
- **Untagged water fishes inland.** The inland list works by exclusion, so any biome that is not
  ocean, beach, desert or jungle rolls carp and perch. That is why a modded shore can surprise you.

The Starshell Turtle is gated to Twilight Forest, which this pack does not run, so 32 of the 33 are
reachable here. Goldfish go the other way: a junk item with no swimming version.

## The rods

| Rod | What it is |
| --- | --- |
| Wooden, the vanilla rod | Catches every fish here, but takes no attachments |
| Iron | The first real step: an iron ingot, a stick and string |
| Golden | The gold tier, enchantable and repairable with gold |
| Diamond | The long-lived rod before neptunium |
| Neptunium | Fish bite sooner on it, and it is the rod you keep |

Only an Aquaculture rod holds parts. A rod wears as you reel a fish in, not per cast, repairs with
its own metal, and at zero durability reads **Broken** and will not cast until it is repaired.

## The hooks

One hook fits at a time, so a hook is a choice. Everything upgrades from the iron hook, which is
four iron nuggets.

| Hook | Made from | Effect |
| --- | --- | --- |
| Iron | 4 iron nuggets | 20% chance the rod takes no wear |
| Golden | Iron hook and 4 gold nuggets | One point of luck |
| Diamond | Iron hook and 4 diamonds | 50% chance the rod takes no wear |
| Light | Iron hook and 4 feathers | Casts about half again as far |
| Heavy | Iron hook and 4 iron nuggets | Casts short and drops fast |
| Double | Two iron hooks | 10% chance of two catches |
| Redstone | Iron hook and 4 redstone dust | Doubles the reel window, 35 to 70 ticks |
| Note | Iron hook and a note block | Sounds off when a fish is closing in |
| Nether Star | Diamond hook and a nether star | 50% no wear and one point of luck |

## Bait and the tackle box

- **Worm farm.** Fences, dirt and planks. Right-click it with anything a composter would take to
  feed it, then right-click it empty-handed to take worms.
- **Three baits.** Worms from the farm, minnows and leeches from the water. Bait sits in its own
  slot, shortens the wait between bites, and is used up on each catch.
- **Tackle box.** Iron, a chest, a block of iron and something green. It is both the bench where a
  rod gets its hook, bait, line and bobber fitted and the box that stores the spares.
- **Line and bobber are cosmetics.** Both are dyeable like leather armour, so a rod can be made
  yours without changing how it fishes.

## Treasure in open water

Treasure is the third thing a rod can pull up, and it is the only one with a rule attached. The game
does not roll it unless the bobber sits in **open water**: a box around the bobber two blocks out to
each side, two blocks of water below the surface and two blocks of clear air above it. Every layer in
that box has to be water source blocks or clear space. Flowing water, ice, snow or any solid block
inside it spoils the roll, and the check runs every tick while the line is out. Height is the one
place a build can help: the box reaches two blocks above the surface, so a roof whose lowest block
sits three blocks up is outside the check and harmless. Two blocks up is not.

That rule is why a hole in the ice catches fish and nothing else: the ice sheet around the hole sits
inside the box. To fish for treasure here:

1. **Clear a patch, not a hole.** Break the ice and shovel the snow over at least a 5 by 5 area, with
   the fishing spot in the middle, and widen it to 7 by 7 if the shore is uneven.
2. **Make it deep enough.** Three blocks of water under the surface is the safe figure, because the
   bobber can sit a block low.
3. **Clear the top two blocks.** Two blocks of air above the surface is the requirement, so a roof
   at three blocks or higher clears it, and a roof is the usual way to keep the snow off the hole.
   Anything at two blocks or lower breaks it: a hanging lantern, a low trapdoor, an ice shelf.
4. **Check the water is still.** It has to be source water at full level. A refilled hole in a lake
   usually is; a stream or a half-settled patch is not.
5. **Stand in the middle and stay put.** The box moves with the bobber.

Then stack luck, because luck is the only lever that moves the roll:

- **A neptunium rod** so bites come sooner. The wait is the cost, not the odds.
- **Luck of the Sea III.** A Luck potion adds its level the same way.
- **A Gold Hook or a Nether Star Hook**, one point of luck each. Hooks do not stack with each other,
  but their luck stacks with the enchantment.
- **Bait in the slot**, to shorten the wait between bites.

| Rig | Any treasure | A neptunium hit | Of those, a Neptune's Bounty |
| --- | --- | --- | --- |
| Plain rod, no luck | about 1 in 40 | 1 in 200 | 1 in 590 |
| Luck of the Sea III | 1 in 17 | 1 in 27 | 1 in 80 |
| Luck of the Sea III and a gold hook | 1 in 15 | 1 in 21 | 1 in 63 |

Aquaculture adds its own fish and junk to the vanilla table at vanilla weights, so treasure is about
half as common here as in a vanilla world. The neptunium hit is its own entry: a third of the time it
pays a nugget, a third it rolls the vanilla treasure table again, and a third it is the bounty.

Three names worth keeping straight:

- **Treasure**, the category: a bow, a fishing rod, a name tag, a nautilus shell, a saddle or an
  enchanted book.
- **Treasure Chest**, the item: a junk catch that opens into ingots, diamonds and emeralds. It is not
  the treasure category and does not need open water.
- **Neptune's Bounty**, the prize: neptunium. Covered below.

## What else comes out of the water

The junk table is where the odd things live, and some of it is worth the cast:

| Catch | What it is |
| --- | --- |
| Box | A box of junk: wood, stone, string, leather, seeds, scraps |
| Lockbox | The good one: gold and iron, glowstone, quartz, redstone, a clock or a compass, a golden apple |
| Treasure Chest | Ingots, diamonds, emeralds |
| Neptune's Bounty | Neptunium ingots and neptunium gear |
| Message in a Bottle | One of 29 notes, all of them jokes |
| Tin Can | Smelts to an iron nugget |
| Driftwood | Planks |
| Fish Bones | Bonemeal |
| Goldfish | Smelts to a gold nugget |
| Jellyfish | Crafts to a slimeball |
| Brown or Red Shrooma | The matching mushroom |

## Neptunium

Neptunium comes from one place: a **Neptune's Bounty**, one third of the rare neptunium roll that
only open water gives you. Eight ingots also craft another Bounty, so the metal compounds once you
have any, and gear can be blasted back into an ingot instead of being thrown away.

| Piece | Effect |
| --- | --- |
| Helmet | Clearer vision underwater |
| Chestplate | Water breathing |
| Leggings | Weightless in water |
| Boots | Faster swimming |
| Pickaxe and shovel | No mining penalty underwater |
| Sword and axe | Extra damage to anything in water |
| Bow | Arrows pass cleanly through water |
| Hoe | Tilled farmland stays wet |
| Fillet knife | More fillets from every fish |

The armour pieces work on their own, but the four together are what turn water into a place to build.

## Fishing through the winter

- **Cut a hole first.** Exposed water freezes over here, so a trip starts with a shovel or a pick.
  [[Fishing]] has the short version of the whole loop.
- **Standing on ice is cold.** The usual kit applies: a campfire or a wool set nearby. See [[Cold]]
  and [[Heat and Warmth]].
- **Fish count as food.** Every species is a new entry in the diversity list, and [[Cooking]] gets
  twenty-odd dishes out of the catch through Aquaculture Delight.
- **The maid needs a proper rod.** A maid on a fishing task only brings home Aquaculture fish when
  her mainhand rod is an Aquaculture rod. See [[Touhou Little Maid]].
- **Delight is the kitchen end.** Fish and chips, tuna spaghetti, halaszle, turtle meat, and a
  neptunium knife that yields more fillets on a cutting board. Jellyfish jelly has a small poison
  chance, which is the joke.

## Read more upstream

**Upstream:** the [Aquaculture wiki](https://github.com/TeamMetallurgy/Aquaculture/wiki) is the
author's own, six pages, and it is the reason this page exists. It is good on the shape of the gear
and the tackle box, and its Fishing page was touched in 2025, but its fish list is a 1.14-era
snapshot: it still lists a frog, sorts Atlantic Halibut into the arctic group, and says nothing about
the 1.21 hooks, the loot tables or the Delight tree. The Modrinth page repeats the same list. Treat
this page as the 1.21.1 reference and the wiki as the pictures.

## Related

- The practical version: [[Fishing]]
- Eating the catch: [[Food]] and [[Cooking]]
- The cold that comes with it: [[Cold]] and [[Heat and Warmth]]
- The maid who fishes: [[Touhou Little Maid]]
