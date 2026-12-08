# Lootr

Structure loot is **per player**. Every chest, barrel, shulker and minecart with a loot table gives
each player their own copy of its contents, so nobody races anyone to a dungeon and nobody opens a
chest to find someone else's leftovers.

## How it looks

Converted containers change appearance so you can tell them apart:

- **Gold** means you have not opened this one yet.
- **Blue** means you have already taken your share.

The colour is per player, not per chest, so a chest can be gold for you and blue for a friend standing
next to you.

## What it changes in practice

- **Two players open the same chest and see different items.** Both are real, both are yours. This is
  the mod working, not a desync.
- **Leaving items behind is safe.** Your uncollected loot stays in your copy of the container and does
  not clutter anyone else's.
- **You cannot steal a friend's share.** Nor can they take yours. There is nothing to race for.
- **Breaking a container is not a way to duplicate loot.** A converted container does not hand you the
  shared pile; the mod warns you the first time you swing at one for a reason.

It covers the containers that carry loot tables: chests, trapped chests, barrels, shulkers, decorated
pots, suspicious sand and gravel, and the chest minecarts in mineshafts. Structure-placed item frames
with loot in them are converted too. The woodland mansion's axe chest has no loot table, so it is never
converted and is the one chest you can empty out from under someone.

## What it is not

Lootr containers are **not shared storage**. Do not put something in one to give it to a friend: they
will see their own copy of that container, not your item. For handing things over, use an ordinary
chest, a barrel, or your hands.

## Server settings that matter

- **Loot is randomised per player**, not seeded to be identical, so two players can get different
  items from the same chest. That is the point.
- **Nothing decays.** The server leaves the decay and refresh lists empty, so a container you opened
  and left does not vanish or restock. Your share waits for you.
- **Mineshaft minecarts are converted** and **elytra item frames become loot frames**, so a woodland
  mansion elytra is still there for everyone.

## Why it is on this server

It matches the rest of the design: the world is shared, the rewards are personal, and there is no
reason to rush a structure before someone else does. It also means a group can clear a dungeon together
without arguing over the chest at the end.

## Read more upstream

**Upstream:** the [Lootr page](https://modrinth.com/mod/lootr) is the real description; the project's
wiki is an empty shell. The behaviour above comes from the mod and this server's config.

## Related

- Where the loot is: [[The World]]
- What a dungeon costs you if you die in it: [[Death]]
- Group play without a race: [[Six Habits]]
