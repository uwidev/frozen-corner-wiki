# Phonon

Phonon is the audio library and streaming player behind custom music in this world. Its stock
Speaker block is disabled here, while its boombox works for creative players and operators. The
pack's **Phonon Discs** companion keeps the library and turns it into burned music discs that play
in vanilla jukeboxes, so music has a block, a distance and a volume everyone shares.

The stock mod adds a Speaker block and a boombox for in-world music. This server turns the Speaker
off: its creative entry is gone, its recipe no longer appears, and old speakers stay inert. The
boombox is enabled, but its recipe is filtered, so only creative players and operators can supply
one. The survival music route is a craftable jukebox with a disc in it.

## What it adds

- **A server library.** Tracks are stored on the server as local audio. Adding a link or uploading a
  file puts the audio there once; players stream it from the server, not from the internet. Uploaded
  files are listed under their own name and can be up to 512 MB each. The library has a name filter
  and sort controls.
- **A Disc Burner.** Carry the burner and right-click to open the Disc Burner screen. Paste a link,
  upload a local audio file, page through the filtered server library, and burn a selected track
  into a disc. **Upload Audio File...** opens your operating system's file picker instead of
  blocking the game.
- **Delete an upload.** The uploader or an operator can remove a track, with a second click to
  confirm. A deleted track stops any jukebox playing it and leaves existing discs inert.
- **Playable custom discs.** Insert a Custom Music Disc in an empty vanilla jukebox. The disc stays
  inside when the song ends, and the jukebox remembers playback position, volume and who inserted
  it across chunk reloads and server restarts.
- **A boombox for creative players and operators.** Phonon's portable player is enabled and in
  the creative **Tools and Utilities** tab, but it has no crafting recipe here, so survival players
  cannot make one. Sneak-use switches its playback on or off, and a maid's random gift will not
  hand one over.
- **A craftable jukebox.** The vanilla recipe is back: eight planks around a diamond. A maid's
  random gift can give one too.
- **Physical controls.** Plain right-click (no Shift) on the side of the jukebox opens a screen with
  a seek slider and a volume slider. Right-click its top or bottom face to take the disc out.

## The items

| Item | What it does |
| --- | --- |
| Blank Music Disc | Crafted two at a time from four glass around an amethyst shard; one blank is consumed to burn one Custom Music Disc |
| Disc Burner | Crafted from three iron nuggets, a diamond, two iron ingots and a redstone; carry it to open the Disc Burner screen and to run `/disc add` |
| Custom Music Disc | Burned at a Disc Burner with a track, then inserted into a jukebox. Its tooltip names the song, length and who burned it. Smelt a burned disc back into one Blank Music Disc |

All three appear in the creative **Tools and Utilities** tab and in JEI.

## How it works

1. **Craft the burner and blanks.** The Disc Burner recipe is the diamond in the middle of three
   iron nuggets above two iron ingots and a redstone. Blank Music Discs take four glass and an
   amethyst shard for two.
2. **Fill the library.** Right-click while carrying the burner and paste a streaming or direct audio
   URL, or press **Upload Audio File...** and choose a local file. Add a song name before the URL if
   you like. YouTube, SoundCloud and Bilibili links and direct OGG files work; Spotify does not. The
   library lists uploaded files by their own name without the extension, and has a name filter and
   sort controls.
3. **Burn a disc.** Pick the track from the library and press **Burn Disc**. A burned disc keeps the
   track, title, artist and duration. The delete button removes one of your own uploads after a
   second click; operators can delete any track. A deleted track stops a jukebox that is playing it,
   and a disc that points at it is inert: seeking and burning it are refused.
4. **Play it.** Right-click an empty vanilla jukebox with the disc. If you need a jukebox, craft one
   with eight planks around a diamond. The server sends the audio state
   to players within 64 blocks; it gets quieter with distance and muffled through walls. The disc
   stays in the jukebox at the end. Right-click the top or bottom face to remove it.
5. **Change the moment.** Right-click a side face without Shift for seek and volume. Click or drag
   the seek slider to jump; the volume is shared by everyone hearing the jukebox. There is no
   separate Seek button: the slider is the control. Right-click with Shift still picks up the
   jukebox through Carry On, so keep Shift off when you want the controls.

The comparator gives a signal from 1 to 15 while the disc plays, and 15 while it is active, then 0
at the end. A broken jukebox drops the disc.

## Commands and permissions

- `/disc` shows help, `/disc list` lists the server library, and `/disc add <url or name url>` adds
  a link. `/disc add` needs a Disc Burner in your inventory, just like the screen.
- By default anyone near the jukebox can change seek and volume. Set `anyoneCanControlJukebox` to
  `false` in `server/config/phonondiscs-common.toml` to limit changes to the player who inserted
  the disc and operators; other players still see the screen read-only.
- Links and uploads are on by default. The same config has `allowLinks`, `allowUploads` and
  `maxUploadMB` (512 by default, capped by Phonon's own `maxAudioSizeMB`). The first non-OGG link
  needs an operator to approve the yt-dlp, FFmpeg and Deno tools on the server.

## How it fits here

- **Music is shared air.** The 64-block hearing range, distance falloff, wall muffling and one
  shared volume are meant for a base or a party, not a personal playlist. Headphones are not
  required and the audio never downloads to your machine from the internet.
- **Carry On and the jukebox.** Carry On uses Shift+right-click to lift blocks, and that runs before
  block interactions. Plain right-click on a side face opens the controls, so the two gestures do
  not fight. Shift+right-click with empty hands still picks the jukebox up.
- **The server library is the source.** Tracks are stored in Phonon's local audio folder on the
  server. Deleting a track stops any jukebox playing it and leaves discs that point at it inert, so
  burn a new disc instead of deleting a song other players may be using.

## Read more upstream

**Upstream:** [Phonon on Modrinth](https://modrinth.com/mod/phonon) covers the stock library,
Speaker and boombox. This server's disc layer, its disabled Speaker block and the recipe-less
boombox are described above and in [[The Custom Layer]].

## Related

- What else the server changes: [[Server Settings]]
- Why the discs exist: [[Changelog]]
- Another shared social mod: [[Immersive Melodies]]
- Picking up and carrying blocks: [[Inventory]]
