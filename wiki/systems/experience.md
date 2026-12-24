# Experience

Every level costs 100 XP, and the enchanting table and anvil show their price in XP. The level
number still exists and some offers still ask for one, but XP is the currency.

## A level is 100 XP

- **Every level costs 100 XP**, from the first to the last. Level 30 is 3000 XP against vanilla's
  1395, so the total climb takes more than twice the XP; every level costs the same 100 XP
  whichever height it is.
- **The HUD still shows a level.** Read it as a count of 100-point chunks; a full bar is 100 XP.
- **The usual sources still pay.** Mobs, smelting, breeding, fishing, Bottles o' Enchanting and
  advancements give what they always did. Mining, digging, cutting wood, harvesting, farming and
  travelling also pay XP now, with nothing to switch on. These are fixed raw amounts, so a reward
  worth 12 XP is 12 percent of a level. The reward thresholds are rebuilt once after the pack
  loads, so another player's first login no longer pushes them out of reach; no retroactive XP is
  granted.

## Enchanting

| Offer | Price |
| --- | --- |
| One-level offer | 100 XP |
| Two-level offer | 200 XP |
| Three-level offer | 300 XP |

The 300 XP offer is the top tier at a full bookshelf setup. The price is now the level cost in XP:
300 XP is exactly three levels. The level requirement still gates each row, but the second row asks
for at most level 10 and the top row for at most level 20; the first row keeps its usual 2 to 10.
Those gates are lower than vanilla without weakening the offers: the enchantment is still rolled
at its original power, including the top row's full 30, so the change is when a row unlocks, not
what it produces. Lapis costs are unchanged.

With the pack, each row shows its XP price instead of the required level. Hovering an offer shows
the enchanted name and "Costs N XP"; if the level requirement is the problem, the tooltip also
shows the red "Requires level N" line above the price, using the lowered gate.

## The anvil

The anvil charges 100 XP for each level of the operation's vanilla cost. A five-level repair is
500 XP, and a thirty-level combine is 3000 XP; at 100 XP per level these are exactly five and
thirty levels. The label shows the exact price, green when your total XP covers it and red while it
does not.

The old 40-level "Too Expensive" wall is gone. The result exists for any cost, and the server lets
you take it when you can pay. If you cannot, chat gives the shortfall in XP without the old
"roughly level N" hint or the "Ignore TOO EXPENSIVE" line.

The lowered gates and full-power offers are server rules and apply to every client. The XP prices
are drawn by the XP Cost Display companion in the pack; without that jar the server charges the
same XP, but the screen shows vanilla-style level prices, and the anvil can still say Too Expensive
at 40 levels and up.

## Login and the total XP counter

At login the server aligns the hidden total XP counter with your bar: 100 XP per level plus the
current fraction of the next level. It does not change your level, your bar progress or the next
level's price. A level 31 player stays level 31 with the same bar and still needs 100 XP for the
next level. The alignment only keeps the total used by the anvil and enchanting price checks in
step with the bar; [[Death]] then takes 20 percent of the completed levels' XP from it.

## Death

A death takes 20 percent of the XP banked in your completed levels, never your partial progress
toward the next level. With 100 XP per level that is a fifth of your completed levels: level 30
becomes level 24 and loses 600 XP, and level 50 becomes level 40. The death message names the
exact points lost. [[Death]] covers the rest of the penalty.

## Maids

A maid's stored experience is already raw XP points, separate from your level curve. A glass
bottle on a maid takes 12 of her stored points per bottle, and the thrown bottle returns 3 to 11
XP. There is no level conversion to flatten. [[Touhou Little Maid]] covers the bottle and the
other interactions.

## Related

- [[Death]] for the full death cost and the grave
- [[Touhou Little Maid]] for maid experience and Bottles o' Enchanting
- [[Server Settings]] for the short version of every rule
