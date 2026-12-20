# Family Charm

The Family Charm is the craftable item used to start a maid's gestation. Use it on a maid at favor
level 10. It is consumed when gestation starts and is not consumed when a check refuses.

| | |
| --- | --- |
| Item id | `maidoverhaul:family_charm` |
| Stack size | 64 |
| Crafted at | Crafting table |
| Creative and JEI | Tools and Utilities creative tab and JEI |
| Consumed | One, only when gestation begins |

## Description

The item's built-in gray description reads:

- A keepsake for a maid who has reached favor level 10.
- Use it on her to begin a three-day gestation.
- Consumed on success. One start per player each day; one living child per maid.

## Recipe

Craft it at a crafting table. A dot is an empty slot.

```
. H .
G A G
. P .
```

| Key | Ingredient | Count |
| --- | --- | --- |
| H | Heart of the Sea | 1 |
| G | Gold Ingot | 2 |
| A | Amethyst Shard | 1 |
| P | Poppy | 1 |

The recipe unlocks in your recipe book when you obtain a Heart of the Sea. The pack's recipe uses
`minecraft:heart_of_the_sea` only as an ingredient; the ritual item itself is the Family Charm.

## How to use it

1. Raise your own maid to favor level 10.
2. Hold a Family Charm and right-click her.
3. If every check passes, one charm is consumed, your daily family start is used, and the action
   bar says "Gestation begins. Three days, sixty minutes."

The child is born next to the parent after three in-game days, 60 real minutes at normal tick rate.
The child is a maid at favor level 3 with 60 percent of the parent's health, half her attack damage
and 0.65 size. She cannot start a family of her own and does not come back if she dies; the parent
loses a favor level when that child dies.

## Refusals

A refused attempt neither consumes the charm nor uses the day's start.

| Situation | What the action bar says |
| --- | --- |
| The maid is a child | A child cannot start a family of its own. |
| The maid is below favor level 10 | The maid must reach favor level 10 first. |
| The maid is already pregnant | The maid is already pregnant. |
| The maid already has a living child | This maid already has a living child. |
| You already started a family today | This player has already started a family today. |

The daily start limit is per player; the living child limit is per maid. Both are recorded only when
gestation begins.

## Related

- The ten favor levels and the family rules: [[Touhou Little Maid]]
- The other maid items: [[Maid Stance Tool]], [[Maid Whistle]] and [[Custom Items]]
- Where recipes are looked up in game: [[Finding Things Out]] and [[Survival Recipes]]
