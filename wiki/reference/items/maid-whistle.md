# Maid Whistle

The Maid Whistle is a craftable item for giving one focused attack order. Right-click while
looking at a hostile and every one of your maids in Attack stance within 24 blocks goes for that
target. Maids in other stances stay where they are.

| | |
| --- | --- |
| Item id | `maidoverhaul:maid_whistle` |
| Stack size | 1 |
| Crafted at | Crafting table |
| Creative and JEI | Tools and Utilities creative tab and JEI |
| Consumed | No |

## Description

The item's built-in gray description reads:

- Orders your Attack-stance maids to focus one target.
- Right-click while looking at a hostile up to 24 blocks away.
- Attack-stance maids within 24 blocks respond; other stances stay put.

## Recipe

Craft it at a crafting table. A dot is an empty slot.

```
. G .
. H .
. P .
```

| Key | Ingredient | Count |
| --- | --- | --- |
| G | Gold Ingot | 1 |
| H | Goat Horn | 1 |
| P | Poppy | 1 |

Any Goat Horn works, whatever instrument it plays. The recipe unlocks in your recipe book when you
obtain a Goat Horn.

## How to use it

1. Be within 24 blocks of at least one of your maids whose current task is **Attack**.
2. Look at a hostile within 24 blocks. The target must be under your crosshair, in line of sight
   and no more than 24 blocks from you. Players and passive animals are not valid targets.
3. Right-click with the whistle in either hand.

The whistle is not consumed. The server checks the target first, then the nearby Attack-stance
maids, then the attack-order cooldown. If an order goes out, the action bar says "Maid attacks
Target" or "3 maids attack Target", a note-block flute sounds and the target gets an enchantment
particle burst. The whistle shares the attack-order path with `/maidoverhaul attack`.

## What the order does

- Every one of your living Attack-stance maids within 24 blocks of you accepts the order. The check
  is the maid's position against your bounding box, not her distance from the target.
- Each ordered maid holds that target for 30 seconds. While the order is active, her target is
  re-applied every tick so her normal target selection cannot pull her onto a different mob.
- The hold ends early if the target dies, or if her task leaves Attack or Defend. A "target down"
  action bar line tells you when a target dies under an order.
- Left-clicking maids with the tool is not an order. The [[Maid Stance Tool]] switches tasks and
  does not make anyone attack.

Only the **Attack** task responds. The named Attack stance is that task, so Bow, Crossbow, Danmaku,
Trident, Gun and Defend maids are not drafted and are not switched to Attack. Set a maid to Attack
first with the [[Maid Stance Tool]] or `/maidoverhaul stance attack` if you want her in the volley.
The Defend task keeps guarding you and the pack's `cfc:bosses` tag is still ignored by Defend.

## Cooldown and refusals

The shared attack-order cooldown is `attackOrderCooldownSeconds` in
`server/config/maidoverhaul-common.toml`. It is **0** on this server, so there is no wait between
whistle orders; the 30-second limit is how long each maid holds the target, not a lockout on the
item. If the cooldown is ever raised, a rejected order says "The attack order is on cooldown."

| Situation | Action bar message | Result |
| --- | --- | --- |
| No hostile under the crosshair within 24 blocks | Look at a hostile within 24 blocks. | Nothing ordered |
| No owned Attack-stance maid within 24 blocks of you | No Attack-stance maid within 24 blocks. | Nothing ordered |
| Every nearby maid is on cooldown | The attack order is on cooldown. | Nothing ordered |

The whistle is not consumed on a refusal, and no maid changes task when an order is refused.

## Related

- Tasks, stances and the maid GUI: [[Touhou Little Maid]]
- The attack-order command and combat numbers: [[Maid Combat]]
- Changing tasks without the GUI: [[Maid Stance Tool]]
- The other custom items: [[Family Charm]] and [[Custom Items]]
