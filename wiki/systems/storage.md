# Storage

The containers you place. None of them adds capacity in the abstract; each one answers a specific
"where does this go" at the base, and the cheap ones are cheap enough to scatter around a build. What
you wear and carry is in [[Inventory]].

## At a glance

| Container | Space | Where it lives |
| --- | --- | --- |
| Supplementaries Sack | 9 slots | Placed, or carried |
| Farmer's Delight Cabinet | 27 slots | Placed |
| Farmer's Delight Basket | 27 slots | Placed |
| Aquaculture Tackle Box | Fishing tackle | Placed |
| Ender Chest | 27 slots, personal | Placed, reachable anywhere |

## Sack (Supplementaries)

A sack is a placeable **9 slot** container that behaves oddly on purpose.

- Place it and use it like a chest.
- It **falls like sand** if the block under it is removed, which makes it a moving crate.
- Carrying more than two sacks gives you **slowness**. Inventory has a cost here.

## Cabinet (Farmer's Delight)

A cabinet is a **27 slot** chest that looks like furniture. It comes in the vanilla wood types,
which makes it the easy answer to "where does this go" in a kitchen. Same slots as a chest, better
looking.

## Basket (Farmer's Delight)

A basket is a **27 slot** container that catches items dropped into its open face, like a hopper.

- It does not push items anywhere on its own; it just holds what it catches.
- Place it under a chicken pen to catch eggs, or beside a machine that spits items out.
- The basket is not portable.

## Tackle Box (Aquaculture)

A tackle box is a block for fishing gear: hooks, lines and bobbers live in it, not in your bag. Put
one at the water you fish from and your fishing kit stops competing with your bait. The fishing
guide has the kit list: [[Fishing]].

## Ender Chest (vanilla)

**27 slots**, personal, with the same contents from every ender chest you open. It does not add
slots; it moves the stash you already have to wherever you are. Bring a pickaxe with silk touch if
you want to move the chest itself.

## Locking containers (Sign Locks)

The server carries **Sign Locks**, a sign-based lock for containers and doors. It is not a land
claim; it protects one chest, barrel, shulker box, dispenser, dropper, furnace, smoker, lectern,
beacon or door at a time.

- **To lock:** hold a normal sign (not a hanging sign) and right-click the block while not
  sneaking. One sign is used and a `[Private]` sign with your name appears on the block.
- **To share:** a player with access holds a sign and right-clicks the locked block to add a
  `[More Users]` sign, then writes names on lines 2 to 4. The owner can also put extra names on
  lines 2 and 3 of the owner sign. Names must match players who have joined the server at least
  once and must fit on a sign line.
- **To unlock:** break the owner `[Private]` sign. Breaking a locked block itself needs an op.
- **Double chests and doors:** both halves of a double chest and both halves of a door are one
  lock. Two separately locked chests that are later merged deny non-ops until an op breaks one
  side. Double doors are not linked.
- **Automation:** hoppers, hopper minecarts, droppers, pistons, explosions and redstone doors
  respect the lock, and a locked door's support block cannot be broken by a non-op. Carry On will
  not pick up a locked container.
- **Ops:** permission level 2 can open, manage and break locks that are not theirs. Each bypass
  sends a chat notice starting `SignLock: OP bypass:` and is logged.
- **Limits:** only the vanilla lockable families are covered. Modded containers and automation
  that bypasses vanilla hopper and dropper paths are not. An owner renaming the owner line gets a
  confirmation screen; the saved owner, not the sign text, is the authority.

Sign Locks is a server-side companion, so there is no client mod to install. The details for
staff are in [[The Custom Layer]].

## Practical rules

- **The base is the "might need it" pile.** A cabinet is cheap; filling the bag with it is not.
- **Empty a junk pile into a placed sack.** Nine slots of "later" are better in a sack, and the
  sack moves when you do.
- **Put a basket where things fall.** Eggs, machine output and anything that spits items out is one
  block of free storage.
- **An ender chest is a stash, not a base.** It is for what you want on you anywhere, not for the
  pile you are avoiding sorting.

## Related

- How items move between containers: [[Vanilla Automation]]
- What you wear and carry: [[Inventory]]
- The kitchen it belongs to: [[Cooking]]
- The fishing kit it holds: [[Fishing]]
- What death does to your stuff: [[Death]]
- How the lock is configured: [[The Custom Layer]]
