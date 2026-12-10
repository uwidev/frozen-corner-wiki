# The Map

The minimap is installed and **deliberately disabled by the server**. If yours is missing, that is the
intended state, not a bug, and working around it is against the rules.

## What you have instead

| Tool | What it gives you |
| --- | --- |
| Locator Bar | Nearby players, at the top of the screen |
| Waypoints | Your own markers on the world map menu |
| Nature's Compass | Points at the nearest instance of a biome you name |
| Waystones | Permanent fast travel once discovered |

## The world map menu

The map menu still opens, and waypoints work. What is blocked is the **cave view**, so you cannot
scan underground from the surface.

The Locator Bar's style and placement are **yours** with the 1.4.1 pack. A small companion mod
stops the client accepting the server's style packet, so the bar's own options menu unlocks: the
style, the marker fade distances and the rest are whatever you set. The companion adds one more
option, `barMode`, in Mods > Locator Bar Local > Config. It sets where the bar sits:

- **Behind everything**, the default. Jade's tooltip and the rest of the HUD cover the bar.
- **In front of everything.** The bar draws over the tooltip, for when you would rather read the bar
  than the block under your crosshair.
- **Stock.** The bar draws where Locator Bar would have drawn it.

The change takes effect on the next frame, so no restart.

The server can still stop sending player markers entirely, and nothing on the client can undo that.
Without the pack the server's values apply and the selector stays greyed out.

## Why it is off

A full minimap changes how a survival world feels. You stop learning the terrain and start following a
dot, and dungeons stop being places and become map annotations. The server wants the walking and the
noticing.

The honest trade is that you will get lost occasionally. The border is 6000 blocks from spawn in every
direction, the Locator Bar shows your friends, and a waystone network fixes the rest.

## Practical navigation

- **Set waypoints at every base and structure you care about.** They are the one map feature you have.
- **Learn the view from spawn.** A rough mental map beats no map.
- **Count from the border.** At 6000 blocks out the world simply ends, which is a reliable landmark.
- **Build waystones as you explore.** The stone is the map.
- **Tame the habit of the Locator Bar.** In a group, it is how you find each other without teleports.

## Read more upstream

Nothing useful. The minimap mod is fully disabled, so its documentation does not describe anything you
can do here.

## Related

- [[Travel]] for waystones and the no-teleport rule
- [[Hazards]] for the other rules, including fair play
