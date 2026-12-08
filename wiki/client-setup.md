# Client Setup

The client keeps itself in sync with the server from a pack channel. Set it up once, then launching
the game is the whole update.

## What you need

- Prism Launcher.
- **NeoForge 21.1.268** for **1.21.1**. Prism installs the loader when you create the instance.
- [packwiz-installer-bootstrap.jar](https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest).

## Set it up

1. In Prism Launcher, add an instance, pick **NeoForge**, **1.21.1**, loader **21.1.268**.
2. Put `packwiz-installer-bootstrap.jar` in the instance's `minecraft` folder.
3. Edit the instance, open **Settings > Custom Commands**, tick **Override Global Settings**, and
   paste this into **Pre-launch command**:

        "$INST_JAVA" -jar "$INST_MC_DIR/packwiz-installer-bootstrap.jar" -g -s client --pack-folder "$INST_MC_DIR" https://uwidev.github.io/packwiz-cirnos-frozen-corner/prod/pack.toml

4. Launch. The first launch downloads the pack and starts the game.

A finished install has 87 mods, three resource packs and two config files. The Mods screen and
**Options > Resource Packs** should both show them.

## Turn the resource packs on

The three packs are installed but off, so your own choices are never overwritten. In
**Options > Resource Packs**, enable them in this order:

1. ChristmasEmissiveShim
2. ChristmasPack_26.3_v3.3
3. Soft-Snowfall

## Your own mods and resource packs

The pack does not lock the instance. It installs and updates what it ships; what you add stays.

Safe to add and keep:

- Your own resource packs, in `resourcepacks/`. Put them wherever you like in the list.
- Shader packs, in `shaderpacks/`. The pack never touches that folder.
- Client-side mods that change only what you see or hear.
- Your own options, configs and keybinds, unless the pack ships that same file.

Two things will break:

- A mod that adds blocks, items, biomes or entities. The server does not have it, so the connection
  fails. That is Minecraft, not the pack.
- A mod at a different version from the one the pack already ships. You end up with two copies or
  the wrong one, and the pack replaces its own copy when it updates.

The pack's mod set is the part that has to match the server. Your own visual and audio layer is not
part of that match, and a pack update does not reset it.

Server rules still apply to what you add. A client mod that sidesteps a server rule is still against
the rules; [[Fair Play]] has them.

## Updates

The pre-launch command checks the pack before every launch and downloads only what changed. After a
server update there is nothing to do except launch the game.

If a launch fails during an update, try once more. The installer prints its reason in the launch
output; the usual causes are a network drop or a full disk.

To force a full re-check, delete `packwiz.json` from the instance's `minecraft` folder and launch.
The pack is rechecked from scratch and your own configs and options are kept.

## The offline alternative

The `.mrpack` is still published as a one-time install. It carries the same set and installs NeoForge
for you, but it does not update itself, so you re-import it after each release. Use the pack channel
unless that is impossible.

## Pack rules

Do not change the pack's mod set. A missing or extra server-side mod looks like missing blocks or a
failed connection rather than a clear error. Your own visual and audio layer is the part you can
change, as above. Voice chat is the one optional mod inside the set; everything else is required.

[[Your First Day]] picks up from here.
