# Maid Stance Tool

The Maid Stance Tool (MST) is a craftable item for changing a maid's task from your hand. Bind it
to one of your maids, then left-click to cycle her task through the checked cycle. It does not
recall a maid and it does not order an attack.

| | |
| --- | --- |
| Item id | `maidoverhaul:maid_stance_tool` |
| Stack size | 1 |
| Crafted at | Crafting table |
| Creative and JEI | Tools and Utilities creative tab and JEI |
| Works in | Main hand or off hand |

## Description

The item's built-in gray description reads:

- Manages an owned maid's task from your hand.
- Right-click an owned maid to label and bind this tool.
- Left-click to cycle her task; Shift+left-click a maid to edit the cycle.

## Recipe

Craft it at a crafting table. A dot is an empty slot.

```
. A .
G S G
. P .
```

| Key | Ingredient | Count |
| --- | --- | --- |
| A | Amethyst Shard | 1 |
| G | Gold Ingot | 2 |
| S | Stick | 1 |
| P | Poppy | 1 |

The recipe unlocks in your recipe book when you obtain an Amethyst Shard.

## Right-click: label and bind

Hold the tool in either hand and right-click one of your own maids. A label screen opens with her
name, or her existing stored label, filled in.

- Type a label of up to 32 characters and click **Done**, or press Enter. The label becomes the
  tool's item name in the hotbar, in gold and underlined.
- Leave the field blank to use the maid's display name.
- Click **Cancel** to close the screen without binding or changing the label.
- One tool is bound to one maid at a time. Binding again, to the same maid with a new label or to
  another maid, replaces the previous binding and label.
- Only a living maid you own can be bound. Right-clicking someone else's maid does nothing, and the
  server re-checks ownership when it receives the bind.

The bottom of the tooltip or the action bar confirms a bind with "MST bound to" and the label. The
binding does not change who owns the maid, she stays yours.

## Left-click: cycle the task

With the tool in either hand, left-click. The attack swing is cancelled, so the tool never works as
a weapon. The server chooses the maid in this order:

1. An owned living maid under your crosshair within 16 blocks.
2. The maid bound to the tool, if she is alive, owned and loaded.
3. The nearest owned living maid within 16 blocks.

If no maid is found, the action bar says "No maid within 16 blocks." Otherwise the server moves her
to the next task in your cycle and the action bar shows her name and the new task.

The cycle is the checked list of task ids, in its stored order. By default it contains four tasks in
this order: **Idle**, **Feed**, **Defend** and **Attack**. Left-clicking steps from her current task
to the next checked one and wraps at the end. If her current task is not in the cycle at all, she
moves to the first checked entry.

Cycling applies the task only. It does not open the maid GUI, recall her, reset her home point or
change her inventory.

## Shift+left-click: edit the cycle

Hold the tool and Shift+left-click while looking at a maid to open the cycle editor. The screen
lists every task that maid has enabled, with Idle always available, in two columns with page
buttons. A checked entry reads `[x]` and an unchecked one `[ ]`.

Click a task to toggle it in or out of the cycle. The choice is saved immediately in your client
config (`config/maidoverlay-client.json`) and is per player, not per maid. The same cycle is used
for every maid you cycle with the tool. **Done** closes the editor. The editor does not bind the
tool and does not change the looked-at maid's task. The cycle stores up to 64 task ids, in the
checked order.

## Boundaries

- **Recall** belongs to Touhou Little Maid's stock Servant Bell, not this tool.
- **Focused attacks** belong to the [[Maid Whistle]] or `/maidoverhaul attack`.
- **Stances** are just four of the tasks the cycle can hold. The cycle may also contain other
  enabled tool tasks, such as farming or fishing.

## Related

- Tasks, stances and the maid GUI: [[Touhou Little Maid]]
- Combat rules and the Defend task: [[Maid Combat]]
- The focused attack item: [[Maid Whistle]]
- The other custom items: [[Family Charm]] and [[Custom Items]]
