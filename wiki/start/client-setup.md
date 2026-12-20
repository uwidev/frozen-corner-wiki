# Client Setup

The client keeps itself in sync with the server from a pack channel. Set it up once, then launching
the game is the whole update.

There are two ways in. Pick the one that matches your situation: a fresh instance, or the instance
you already play on. Both end at the same place.

## What you need

- Prism Launcher.
- **NeoForge 21.1.268** for **1.21.1**. Prism installs the loader when you create the instance.
- [packwiz-installer-bootstrap.jar](https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest).
- The server's Discord, for verification. Simple Discord Link pairs one Minecraft account per
  Discord user, so verify there before you try to join.

## Put the installer in the instance

Both paths do these two things to whichever instance they use.

1. Put `packwiz-installer-bootstrap.jar` in the instance's `minecraft` folder.
2. Edit the instance, open **Settings > Custom Commands**, tick **Override Global Settings**, and
   paste this into **Pre-launch command**:

        "$INST_JAVA" -jar "$INST_MC_DIR/packwiz-installer-bootstrap.jar" -g -s client --pack-folder "$INST_MC_DIR" https://uwidev.github.io/packwiz-cirnos-frozen-corner/prod/pack.toml

The command is one line. It runs before every launch, checks the pack and downloads only what
changed.

## First-time install

Start here if you have never played on the server, or if you want a clean instance.

1. In Prism Launcher, add an instance, pick **NeoForge**, **1.21.1**, loader **21.1.268**.
2. Do the two steps above on that instance.
3. Launch. The first launch downloads the pack and starts the game.

## Existing install (pre-Packwiz)

Start here if you already have an instance from the 1.0 or 1.1 mrpack. Keep it. Do not import the
mrpack again: your worlds, keybinds, options and resource pack choices stay where they are.

1. Do the two steps above on that instance.
2. Look at the instance's `mods` folder before the first launch.
   - On the 1.1.0, 1.1.1 or 1.1.2 pack the mod list is already right, so go to the next step.
   - On 1.0.2, or if you are not sure what is in there, delete the `mods` folder. The installer
     fills it with the exact set.
3. Launch.

The installer only manages the files the pack ships. It does not remove a jar it has never seen, so
a leftover mod from an older pack stays, and a client with an extra server-side mod fails the
connection without a clear error. Deleting `mods` is safe: the installer rebuilds it, and nothing
else in the instance is touched.

## What a finished client looks like

The 103 pack mods plus the eight local jars, and the three resource packs, whether the instance was
new or an old one you kept. The Mods screen and **Options > Resource Packs** should both show them.

## Turn the resource packs on

The pack installs the three resource packs but never ships your `options.txt`, so your own choices
stay. On a fresh install they start off; on an existing install whatever you had enabled stays
enabled. In **Options > Resource Packs**, enable the missing ones in this order:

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
