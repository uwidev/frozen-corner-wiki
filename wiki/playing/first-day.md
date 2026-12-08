# Your First Day

## Getting in

The client keeps itself in sync from a pack channel. Set it up once, then launching the game is the
whole process.

1. In Prism Launcher, add a **NeoForge** instance for **1.21.1** with loader **21.1.268**.
2. Download [packwiz-installer-bootstrap.jar](https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest)
   and put it in the instance's `minecraft` folder.
3. Edit the instance, open **Settings > Custom Commands**, tick **Override Global Settings**, and
   paste this into **Pre-launch command**:

        "$INST_JAVA" -jar "$INST_MC_DIR/packwiz-installer-bootstrap.jar" -g -s client --pack-folder "$INST_MC_DIR" https://uwidev.github.io/packwiz-cirnos-frozen-corner/prod/pack.toml

4. Launch once. It downloads the pack and starts the game; every later launch fetches only what
   changed.
5. In **Options > Resource Packs**, turn on ChristmasEmissiveShim, ChristmasPack_26.3_v3.3 and
   Soft-Snowfall, in that order. They are installed but off by default.
6. Do not add or remove mods. The pack is a matched set, and a missing mod looks like missing blocks
   or a failed connection rather than a clear error.
7. Voice chat is the one optional mod. Everything else is required.
8. Connect to the address staff gave you.

The older **Cirno's Frozen Corner** `.mrpack` import still works as a one-time offline install, but
it does not update itself.

If Prism ever fails to pick the loader, install NeoForge **21.1.268** for **1.21.1** by hand.

## The first minute

On your first tick you get a welcome message and a **starter kit** placed in your inventory:

| Tool | Armour | Supplies |
| --- | --- | --- |
| Stone sword, pickaxe, axe, shovel | Full leather set | 16 bread, 16 torches |
| | | Red bed, campfire, flint and steel |
| | | Crafting table, leather canteen |

You also get **Cirno's Field Guide**, the in-game book. It is the short version of this wiki and it
is worth reading in the first ten minutes.

You get **3 minutes of climate clemency** as a new player. Nothing cold can hurt you for those three
minutes. That is your window to find shelter, not to explore.

## What to do first

1. **Put the campfire down inside a hole or a hut.** It is warmth within 8 blocks and it is the
   reason you will survive the first night.
2. **Sleep in the bed.** It sets your respawn, and sleeping through the night is the cheapest way to
   avoid the cold entirely.
3. **Do not wander past a few hundred blocks.** Leather and stone will not beat the wilds, and the
   wilds are genuinely harder than vanilla.
4. **Trade for seeds from a village.** Villages are inhabited, warm, stocked with food and have a
   bounty board. Wheat, carrots, potatoes and beetroot from a village plot are how a base starts.
5. **Eat varied food from the start.** The diversity buffs are worth having and they reset when you
   die, so building them early pays twice.
6. **Note where the waystones are.** Stone is your only fast travel, some villages have one, and none
   generate in the wild. Discovering one is a permanent upgrade.

## What you actually need to progress

The early game here is not about better gear, it is about **a warm base with a working food supply**.
Once you have shelter, heat, a farm and a waystone, the world opens up and the cold stops being the
main character.

Two items unlock that: a **canteen** (you already have one) and a **stove or campfire arrangement**
that stays inside your base's 8 block radius.

## If you lose the book

Run `/trigger guide`. It gives you another copy, once an hour, and it refuses if you are already
carrying one.

## Related

- The habits that keep you alive: [[Six Habits]]
- Why the first night is the dangerous one: [[Cold]]
- What dying costs: [[Death]]
