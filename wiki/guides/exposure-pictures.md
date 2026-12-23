# Pictures for the Camera

Exposure can put a picture that is already on your computer on film instead of the view through
the lens. The **Interplanar Projector** is the part that does it: a camera filter whose anvil name
is a file path or a direct image link. It reads that one image when you take the shot. Nothing
scans a folder and nothing is automatic.

Expect a photograph, not a screenshot. The picture is cropped square, mapped to Minecraft's
map-style palette and stored as one frame on the film roll. You need the regular **Camera** for
this: the Polaroid Instant Camera has no filter slot.

## What you need

- **An Interplanar Projector.** Four tinted glass at the corners, four redstone dust on the edges
  and one ender eye in the middle. A broken projector is repaired by crafting it with an ender
  eye.
- **A Camera with film.** Color Film for a colour picture, Black and White Film for monochrome.
  A roll holds 16 frames.
- **One picture** on your PC or at a direct link. The limits are below.

## What pictures work

| Rule | What it accepts |
| --- | --- |
| Formats | PNG, JPG/JPEG, BMP, GIF (first frame only), TIFF and WBMP |
| Not supported | WebP, SVG, and anything else Java cannot read |
| Largest image | 10000 pixels wide and 10000 tall. The code sets no byte-size limit; the 5-second load limit and your memory are the practical bounds |
| Shape | Centre-cropped to a square, not squeezed. Keep the subject in the middle: wide and tall pictures lose their edges |
| Result size | 320 x 320 pixels by default, the server's film frame size. Detail finer than that is lost |
| Colours | Reduced to the film's map-style palette. Flat colours survive; photos band and speckle |
| Transparency | Only fully transparent pixels stay transparent. Partial transparency becomes an opaque colour |
| Load time | 5 seconds to read the file or download the link |

The picture is still a film shot. Color Film keeps colour; Black and White Film turns it black and
white. The shutter speed still changes brightness, with 1/60 neutral, slower brighter and faster
darker, and the film's own style (sensitivity, contrast, noise and so on) still applies. For the
least alteration, use Color Film at 1/60.

## Where the file goes

There is no import folder, no resource-pack drop and no list of pictures in a config file.
Exposure reads exactly the address written on the projector, once, when the shot is taken.

### Files

| Name writable in the anvil | What it means |
| --- | --- |
| `C:/Pictures/cat.png` | That exact file. Absolute paths are the reliable choice; use forward slashes |
| `pictures/cat.png` | `pictures/cat.png` inside your game directory |
| `./cat.png` | `cat.png` inside your game directory |
| `cat.png` | Wrong: read as a web address with no protocol, so it fails with `ERR_NO_HTTP_PREFIX` |

- **Your game directory** is the `minecraft` folder inside your Prism instance (`$INST_MC_DIR`;
  `.minecraft` with the vanilla launcher).
- **Include the extension.** Without it, Exposure takes the first file in the same folder whose
  name matches without the extension, so `cat.png` and `cat.jpg` together are a coin toss.
- **It must be a file, not a folder.** A directory gives `ERR_PATH_IS_DIRECTORY`; a missing file
  gives `ERR_FILE_DOES_NOT_EXIST`.
- **The anvil caps the name at 150 characters** on this server
  (`increase_interplanar_projector_name_limit` is on; vanilla items stop at 50). A long folder
  path may not fit. Move the image to a short path, such as the root of your game directory, and
  use `./name.png`.
- **Absolute paths are only refused if you change your own config.**
  `multiplayer_file_loading_only_from_game_dir` in `config/exposure-client.toml` is `false` by
  default. If you set it `true`, only relative paths inside the game directory are accepted, and
  the game prints "Absolute path is not allowed for image projecting. Loading is allowed only
  from a game directory."

### Links

- **Use a direct link** starting with `http` or `https` that returns the image itself, not a page
  that shows the image. A link without the protocol prefix fails with `ERR_NO_HTTP_PREFIX`.
- **The default allowlist is short.** `multiplayer_url_loading` in `config/exposure-client.toml`
  ships as `"ONLY_ALLOWED_DOMAINS"`. It allows the hosts `i.imgur.com`, `cdn.discordapp.com`,
  `media.discordapp.net` and `raw.githubusercontent.com`, plus subdomains of `.imgur.com` and
  `.discordapp.com`. The host must not resolve to a local, loopback or private address. Any other
  host gets the red message "Domain is not allowed for image projecting."
- **The allowlist is yours.** It is in your own `exposure-client.toml`, not on the server. To use
  another host, add it to `multiplayer_url_loading_allowed_domains` (or set
  `multiplayer_url_loading = "ALL"`), or download the image and use the file route. `"NONE"` turns
  URL loading off.

### Folders that are not the way in

- **`exposures/` is output only.** When you open a Photograph you took, the game writes a PNG into
  `exposures/` in your game directory, under a world-name subfolder by default, at 2x the frame
  size. Nothing reads from it automatically: copying a picture there does not put it on the
  camera. You can point a projector at an exported PNG like any other file.
- **A resource pack is not an import route.** Only an operator command reads a resource-pack
  texture, and it displays it rather than putting it on film. See Operators and resource packs
  below.
- **`config/exposure-client.toml` holds rules, not pictures.** The file and URL settings above and
  the export switches are all it does for this.

## Step by step

1. **Craft the projector** if you do not have one, or repair a broken one with an ender eye.
2. **Rename it in an anvil** to the path or link. For a file, use an absolute path or
   `./name.png`; for a link, start with `https` or `http`. Keep it under 150 characters.
3. **Choose the look.** With an empty cursor, right-click the projector in your inventory.
   **Dithered** (the default) blends the palette with speckle, which suits photos and gradients;
   **Clean** maps each pixel to the nearest palette colour, which suits flat art, pixel art and
   logos. The tooltip names the current mode once the projector has a name; an unnamed projector
   does not switch mode.
4. **Load film and attach the projector.** Open Camera Attachments by sneak-using the camera or
   right-clicking the camera in your inventory, then put the projector in the **Filter** slot.
   With the projector on your cursor in the inventory, right-clicking the camera swaps it straight
   into the matching slot and returns any old filter. For a camera on a Camera Stand, sneak-use
   the stand with the projector in hand.
5. **Take the shot.** Use the camera to open the viewfinder and use it again to release the
   shutter. The file or link loads while the shutter is open. On success you get portal particles,
   the projector is consumed and the image is on the loaded film roll. A projected shot has a
   1-second camera cooldown.

The projector is a one-shot part: each picture costs one projector and one film frame. On a Camera
Stand, the image loads from the owner's client; this server has projector fallback to other
players' clients off, so the owner needs to be at the stand.

## When it fails

A failed load breaks the projector into a **Broken Interplanar Projector** showing an error code
and playing a short alarm. Repair it by crafting it with an ender eye. The shot still goes
through: one frame is exposed as your view through the projector's invert filter, so a failed
picture is an inverted camera view, not a blank frame and not your file.

| Code | What went wrong |
| --- | --- |
| `ERR_NO_HTTP_PREFIX` | The name has no `http` or `https` prefix and looks like a web address; a bare filename such as `cat.png` does this |
| `ERR_PATH_EMPTY` | No name or address on the projector |
| `ERR_PATH_INVALID` | The path or URL is malformed, or blocked by the game-directory-only setting |
| `ERR_FILE_DOES_NOT_EXIST` | No such file. Relative paths start at the game directory |
| `ERR_PATH_IS_DIRECTORY` | The path points at a folder |
| `ERR_NO_EXTENSION` | The matching file has no extension, so it cannot be loaded |
| `ERR_CANNOT_READ` | The file or link could not be read, is not an image, is an unsupported format, or is wider or taller than 10000 pixels |
| `ERR_TIMED_OUT` | Loading took longer than 5 seconds |

A projector that has not been renamed has no image to load, so it is just a reusable invert
filter. It is not consumed that way.

## From film to wall

The imported picture is an ordinary frame. Everything after the shot is the same as any other
photo.

- **Film.** Each roll holds 16 frames, and a projected frame occupies one of them. Take the film
  out to develop it: Black and White Film with a water bottle, or Color Film with an awkward
  potion, a thick potion and a mundane potion.
- **Print.** Use a Lightroom with light level 13 or higher above it, one sheet of paper and the
  dyes per print: black for a black-and-white print, cyan, magenta, yellow and black for a colour
  print. The result is a Photograph.
- **Photograph Frames.** Craft one from four sticks, four planks and an item frame. It comes in
  1x1, 2x2 or 3x3 and goes on walls, floors and ceilings. Right-click it with a Photograph to
  mount the picture, right-click the filled frame to rotate it, and use a glow ink sac to make it
  glow. Four glass panes around a Photograph Frame make the glass variant, which hides the frame.
- **Photo Album.** Craft from a writable book and a phantom membrane. It holds 16 pages, each a
  Photograph and a note. Signing gives it a name and stops further editing. It can be placed on a
  lectern or in a chiseled bookshelf.
- **Copies and age.** Photographs can be copied with paper and the matching print dyes, aged into
  an Aged Photograph with brown dye and a brush, and stacked by right-clicking one with another.

## Operators and resource packs

Everything below needs permission level 2 and is for staff. None of it is an import route for
players; players use the projector.

- **`/exposure load`** reads a file or URL on the operator's client as an exposure in the given
  capture properties, replies with a clickable `Loaded exposure: <id>` that runs
  `/exposure show id <id>`, and adds the frame to the operator's history. The `projection`
  property is required. It does not put a Photograph in your inventory or use film. Example:
  `/exposure load {projection:{path:"D:/images/cat.png"}}`.
- **`/exposure show texture <namespace>:<path>`** opens a texture from a loaded resource pack in
  the Exposure viewer for the operator. The file is `assets/<namespace>/textures/<path>.png` in
  the pack, and the argument includes `textures/...png`: for example
  `/exposure show texture mypack:textures/photos/cat.png` for
  `assets/mypack/textures/photos/cat.png`. It creates no Photograph and does not touch the camera.
- **`/exposure show id|latest`** opens stored exposures and frame history in the viewer. The
  viewer also has creative-only actions for spawning or copying a Photograph.

## Read more upstream

- [Interplanar Projector](https://moddedmc.wiki/en/project/exposure/latest/docs/content/interplanar_projector)
  and [its error codes](https://moddedmc.wiki/en/project/exposure/latest/docs/content/interplanar_projector_error_codes).
- [Load command](https://moddedmc.wiki/en/project/exposure/latest/docs/commands/load).
- [Exposure's docs](https://moddedmc.wiki/en/project/exposure/latest/docs) cover the camera, film,
  Lightroom, frames and albums in full.

This page is written against Exposure 1.9.21, Exposure: Polaroid 1.1.6 and this server's config.

## Related

- The mods in one place: [[Mods Reference]] and [[Looks and Comfort]]
- The instance folder and how the pack installs: [[Client Setup]]
- The world to photograph: [[The World]]
- Hanging the photos around a base: [[A Flower Room]] and [[A Warm Base]]
