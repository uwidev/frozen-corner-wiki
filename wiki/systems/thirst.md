# Thirst

Thirst is a real bar, added by **Tough As Nails**. It drains as you work, and it is the scarcer of
the two survival bars: the water in the overworld is dirty, so a canteen filled at a lake is not a
free refill.

## What you can drink

The bar is ten icons, and a sip is measured in them.

| Drink | Icons per sip | What it does |
| --- | --- | --- |
| Dirty water | ½ | Usually gives the **Thirst** effect for 30 seconds |
| Normal water | 1½ | Clean, with a small chance of the Thirst effect |
| Purified water | 2½ | No effect |
| Milk | 1 | No effect |
| Juices | 3 to 5 | No effect |

A sip of dirty water is a third of a clean one, so where you fill the canteen matters as much as
carrying it. The bar itself is the same one Tough As Nails always draws; only the water underneath
it changed.

## The Thirst effect

**Thirst** makes the bar drain faster than normal for its half minute. Dirty water gives it most of
the time, normal water occasionally, and purified water never. The effect has its own icon and
tooltip, and it is the reason a mouthful from a lake can leave you thirstier than you started.

## Where clean water comes from

- **Rain Collector.** A ring of planks around a piece of string. It catches falling snow as well as
  rain, and right-clicking it with an empty canteen fills the canteen with purified water. In a world
  where it always snows, this is the reliable clean source.
- **Water cauldron.** A canteen filled from a cauldron holds normal water, one and a half per sip, even if you
  filled the cauldron with a bucket from a dirty lake.
- **Water Cleansing.** A canteen enchantment that purifies any water put into it, so a lake fill
  comes out as purified water.
- **Water purifier.** Turns normal water bottles into purified water bottles. It does not accept a
  dirty water bottle or a dirty canteen, so it cannot clean water that is already dirty.

## The canteen

You start with a leather canteen, and it holds five sips. The metal canteens hold more:

| Canteen | Sips |
| --- | --- |
| Leather (the starter one) | 5 |
| Copper | 6 |
| Iron | 7 |
| Gold | 10 |
| Diamond | 15 |
| Netherite | 25 |

Five sips of normal water is seven and a half icons; five of dirty water is two and a half. That is
why a lake stop is no longer the same thing as a refill, and why the rain collector is worth
building before the first long trip.

## The hand drinking trap

Crouching and right-clicking a water source with an empty hand still works. It gives you a full icon of thirst,
it still costs **one step of body heat for a minute**, and because every overworld biome is dirty it
also gives you the Thirst effect. The action bar tells you when the chill lands:

> Cold water chills you. Canteens do not.

So hand drinking is two penalties now, heat and hydration, rather than one. Carry a canteen, and fill
it somewhere clean.

## Sprinting and healing

- Sprinting stops at **three icons or below**, the same line the hunger bar uses.
- Slow natural regeneration stops when **either bar is below three icons**, so hunger and thirst have to
  clear that line together. A full bar plus saturation or hydration is still the fast lane.

## How this relates to cold

Thirst and temperature are separate bars that interact in exactly one place, which is hand drinking.
Everything about the cold is in [[Cold]] and [[Heat and Warmth]].

## Related

- The practical routine: [[A Water Plan]]
- The rest of the cold system: [[Cold]] and [[Heat and Warmth]]

## Read more upstream

**Upstream:** thirst is [Tough As Nails](https://github.com/Glitchfiend/ToughAsNails/wiki).
The dirty water rule, the hand drinking penalty and the healing gate are this server's arrangement.
