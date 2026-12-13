# The Map

The minimap is installed but the server switches it off with a status effect, so the map you have
is the full-screen **world map**, and the surface map shows where every online player is. There is
no corner HUD. The jar ships with the pack because the effect is registered by the mod; removing it
or clearing the effect is a rule break.

## What you have instead

| Tool | What it gives you |
| --- | --- |
| World map | The explored surface map, plus every online player's position |
| Locator Bar | Nearby players, at the top of the screen |
| Waypoints | Your own markers on the world map |
| Nature's Compass | Points at the nearest instance of a biome you name |
| Waystones | Permanent fast travel once discovered |

## The world map

Open it with its keybind. The surface map draws every online player's head, for the dimension the
map is showing, beyond render distance. That is deliberate: it is how you find each other and see
where people are working.

What is blocked is the **cave view**. You cannot scan underground from the surface, because that is
the part that turns dungeons into annotations.

The Locator Bar's style and placement are **yours** with the client pack. A small companion mod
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

## Why the cave view is off

A cave map changes how a survival world feels: dungeons stop being places and become map
annotations. The server wants the walking and the noticing, and the shared surface map instead.

The honest trade is that you will get lost occasionally. The border is 6000 blocks from spawn in
every direction, the world map and the Locator Bar show your friends, and a waystone network fixes
the rest.

## Practical navigation

- **Set waypoints at every base and structure you care about.** They are the map feature you have.
- **Learn the view from spawn.** A rough mental map beats no map.
- **Count from the border.** At 6000 blocks out the world simply ends, which is a reliable landmark.
- **Build waystones as you explore.** The stone is the map.
- **Use the world map to meet up.** Every online player is on it, so "where are you" has an answer.

## Read more upstream

The world map's own documentation covers the menu, waypoints and the full map. The minimap
documentation covers a HUD the server switches off, so the world map is the map to read.

## Related

- [[Travel]] for waystones and the no-teleport rule
- [[Hazards]] for the other rules, including fair play
