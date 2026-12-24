# Changelog

What each release changed, newest first. The long technical record lives in the server repository's
`CHANGELOG.md`; this page is the player's version of it.

The version number tells you how big a release is. The third digit is a fix, the second is a batch
of content, the first is a change big enough to reset habits. A version a player runs is also the
number on the client pack and on the sidebar, so the three always agree.

## 1.5.9 (2026-12-24)

- **The jukebox recipe is back.** The jukebox is craftable again with eight planks around a diamond,
  and a maid's random gift can give one; the 1.5.8 change hit the wrong item. See [[Phonon]].
- **Phonon's boombox is enabled for creative players and operators.** It is in the creative
  **Tools and Utilities** tab and works as a portable player, but survival players have no recipe
  for it and a maid's random gift will not hand one over. The Speaker block stays disabled. See
  [[Phonon]].
- **Update the pack for the boombox.** The 1.5.9 pack and packwiz channel carry a new Phonon Discs
  build. A 1.5.8 client can still connect, but its old build blocks the boombox and silences its
  audio; the world, builds and inventories are unchanged.

## 1.5.8 (2026-12-24)

- **The Ender Dragon attacks less often.** The timers that pace its dive, bombs and perched attacks
  are three times longer, leaving room to see an attack coming and react between them. Health and
  damage per hit are unchanged. See [[Raid Bosses]].
- **Maid survival is retuned, not stripped.** Flow Core, Bleeding Heart, Dreamcloud Crystal's
  Resistance and Regeneration, the Hairpin owner sample and Double Heart Chain's Dream share all
  stay active at much smaller values. At favor 10 Flow Core cuts damage by 2 percent and heals
  about 0.016 HP every 30 ticks; Dreamcloud Crystal grants 1 percent Resistance and 0.25 HP of
  Regeneration every 50 ticks in the Overworld, and its incoming multiplier is 0.99. Bleeding
  Heart heals 1 percent. Dreamcloud Crystal's death revive stays off, its random buffs cap at
  level IV and exclude defensive effects, the Hairpin sample can remove at most 5 percent of a
  hit, and Double Heart Chain leaves the Dream wearer 99 percent. In the server's survival model
  a fully geared maid is beaten by every Mowzie's boss with no Orbs and uses one or two of six to
  win, and beats the Dragon with all six; a mid-tier kit beats only the Warden using two Orbs,
  and a late-tier kit beats the Warden with none and the Mowzie's bosses with two or three, but
  not the Dragon even with all six. A fresh six-Orb maid still beats the Warden, using about
  three Orbs. See [[Maid Combat]] and [[Maid Upgrades]].
- **Trial vaults restock.** Each vault can be opened again by the same player after 18 hours, or
  72 hours for an ominous vault, of server-running time. See [[The World]].
- **Jukeboxes are no longer craftable (reverted in 1.5.9).** The recipe is disabled for survival,
  so ask staff to place one; existing jukeboxes keep working, creative mode keeps the block, and a
  maid can no longer randomly gift one. See [[Phonon]].
- **No client update is required.** A 1.5.7 client still connects; the 1.5.8 pack carries the same
  mods under the new version.

## 1.5.7 (2026-12-23)

- **The Ender Dragon is a raid boss.** The fight now has four stages, dive bombs, strafing runs,
  rift ambushes, warded crystals and a Final Stand, with its own bar and messages. Health and
  damage scale with the players fighting it: 1600 solo, 1600 plus 800 per extra player up to four
  players, so 3200 for three, and Ascension makes each later dragon stronger. See [[Raid Bosses]].
- **Spawner Guard blocks only the dangerous eggs.** Survival non-operators can change a monster
  or trial spawner with an ordinary spawn egg again. Wither, Ender Dragon, warden, elder guardian,
  the five Mowzie's bosses and TLM Spell's Stellar Witch eggs are refused and stay in hand; creative
  players and operators keep vanilla behaviour for every egg, and egg gifting is untouched. See
  [[Hazards]] and [[Server Settings]].
- **Altar recipes no longer craft free at a crafting table.** Choosing an altar recipe from a
  crafting table's recipe book still places its ingredients, but the result slot stays empty; use
  the altar. The entries stay visible until staff remove them. See [[Touhou Little Maid]].
- **Maids stop gifting dangerous items.** Random Gifts no longer include spawn eggs, the two staff
  grave tools, creative-only or unbreakable blocks, or infested blocks. See [[Touhou Little Maid]].
- **XP rewards keep their rhythm.** Skelun's XP reward thresholds no longer drift after another
  player's first login; mining, digging, cutting and farming pay at their fixed intervals again.
  No retroactive XP is granted. See [[Experience]].
- **GriefLogger rollback is back.** Staff can undo logged block changes again through the
  GriefLogger rollback addon, with backups remaining the safety net. See [[Fair Play]].
- **No client update is required.** A 1.5.6 client still connects; the 1.5.7 pack carries the same
  mods under the new version.

## 1.5.6 (2026-12-22)

- **Maids swing at their weapon's own pace.** Empty hands and an axe swing once a second, a sword
  1.6 times a second and a Gohei twice a second; Dreamcloud Crystal doubles the held cadence, and
  an axe lands every doubled swing while a sword needs Chaos Book. Each hit uses a 0.4972 scale,
  four times the 1.5.5 value. Attack reach is 2.0 blocks at level 0, 3.0 at levels 1 to 4, 4.0 at
  levels 5 to 9 and 5.0 at level 10. Mob AI Tweaks no longer gives maids its tamed-mob regeneration.
  See [[Maid Combat]].
- **Safer maids and two more accidents.** Defend targets only hostile mobs, never players, neutral
  animals, other maids or `cfc:bosses`. Hitting another player's maid now grants a two-hit
  retaliation budget with no chase timer, added to on repeat hits. **I Didn't Mean To!** unlocks for
  killing your own maid and **She Meant It!** for dying to her lash-out. See [[Touhou Little Maid]].
- **Spawner Guard.** A survival non-operator cannot change a monster spawner or trial spawner with
  a spawn egg; the egg stays in hand. Creative players and operators keep vanilla behaviour, and
  egg gifting is untouched. See [[Hazards]] and [[Server Settings]].
- **Boat Guard.** Mob AI Tweaks' pillagers and Plunderers can use boats without the paddle
  recursion crash. The stock mod jar is untouched; Boat Guard is a temporary server-only fix.
  See [[Combat]].
- **Snow Thaw.** Block light above 11 melts a full snow block back into an eight-layer stack, and
  new chunk-tick snow is refused under the same light. Deep drifts still reach 12 layers, but a
  glowstone clears the bottom block. See [[Everlasting Winter]].
- **GriefLogger 9.1.0.** Explosion block breaks are logged and the audit database now lives under
  `config/grieflogger/`. The rollback addon disables itself under this release, so staff can
  inspect blocks and restore backups, but cannot undo from the log. See [[Fair Play]].
- **Disc Burner improvements.** The file picker opens as a system dialog; the library has a name
  filter and sort; uploads keep their original file name and can be up to 512 MB; and an upload can
  be deleted by its uploader or an operator after a second click. A deleted track stops a jukebox
  playing it and leaves discs pointing at it inert. See [[Phonon]].
- **Boss Lairs uses the rebuilt jar.** `/bosslairs respawn <boss>` now picks the nearest recorded
  lair within 32 blocks of you in your dimension. See [[Boss Respawn]].
- **Discord relay quieter.** Server and operator command notices no longer echo in Discord; player
  chat, joins, leaves, `/say` and `/tellraw @a` still relay.
- **Update required.** The new Phonon Discs build adds a server-required channel, so a 1.5.5
  client cannot join; use the 1.5.6 pack or the packwiz channel for the Disc Burner screen and the
  maid combat changes.

## 1.5.5 (2026-12-20)

- **Custom music discs replace the speakers.** Phonon's Speaker block and boombox are disabled:
  their creative entries are gone, their recipes no longer appear, and speakers already placed stay
  inert. Craft a Disc Burner and Blank Music Discs, add a track by link or local upload at the
  burner, burn a disc and play it in an empty vanilla jukebox. The server streams the audio to
  players within 64 blocks, quieter with distance and muffled through walls. Right-click the side
  face without Shift for seek and volume; top and bottom remove the disc. See [[Phonon]].
- **Discs remember where they were.** Playback ticks, volume and the player who inserted the disc
  are stored in the jukebox, so a chunk reload or server restart resumes the same spot. A comparator
  and redstone signal follow playback, and a broken jukebox drops the disc. Plain side-face clicks
  keep Carry On's Shift+right-click pickup out of the controls.
- **Update required.** The pack now carries Phonon Discs on both sides, so a 1.5.4 client cannot
  join the server; use the 1.5.5 pack or the packwiz channel.

## 1.5.4 (2026-12-20)

- **Phonon brings a speaker (later replaced).** Phonon 0.4.0 added its audio library, streaming
  player and the Speaker block and boombox for music in the world. That was the first step: 1.5.5
  disables the speaker and boombox and turns the library into jukebox discs. See [[Phonon]].
- **Boss lair respawn picks the lair you stand in.** `/bosslairs respawn <boss>` wakes the nearest
  recorded lair within 32 blocks of you in your dimension, ignoring its cooldown; `all` still tries
  every record of that boss. The same area-simulated and no-boss-standing checks apply. See
  [[Boss Respawn]].
- **Raid bosses upgrade old saves once.** A boss already saved from an older build is filled to its
  tuned full health when it next joins, and its stored phase, enrage, combat clock and raid effects
  are cleared. Later damage is preserved on reload, and a boss killed before the upgrade returns
  through Boss Lairs as a fresh tuned entity. See [[Raid Bosses]].
- **Shield breaks are capped at 100.** The Wroughtnaut's slam and Frostmaw's smash still apply
  Mowzie's hardcoded shield break, now at 100 durability instead of one-hit destruction, including
  when Shield Expansion's stamina stop lowers the shield on the same hit. A fresh vanilla or diamond
  shield takes about three or four blocked hits; a netherite shield about six. Wooden and golden
  shields still break on the first blocked hit, iron on the second. See [[Raid Bosses]].

## 1.5.3 (2026-12-19)

- **Maid hit-back achievements.** **She Hit Me Back!** unlocks the first time your maid's lash-out
  lands on you, and **She's Had Enough** unlocks when nine owner hits inside a minute turn the
  third lash-out into the full chase. See [[Touhou Little Maid]].
- **Owner hits can lower favor.** Five points still come off for each hit from her owner, but
  enough hits now cross a favor-level floor and lower her level, health and attack. Hits from
  other players still cost no favor; death and disliked food work as before. See
  [[Touhou Little Maid]].

## 1.5.2 (2026-12-19)

- **Maids hit back when provoked.** Hitting another player's maid once makes her strike back and
  chase you for a few seconds, swinging again when she reaches you. Hitting your own maid is
  counted from the first hit: three hits inside fifteen seconds make her lash out once. Three
  lash-outs inside a minute turn the third into the full chase, and another ordinary trigger while
  she is chasing keeps it going. Outside that your maid still will not hit you or your other maids.
  Favor only drops when her own owner hits her. See [[Touhou Little Maid]].
- **A Feed-stance maid gives canteen sips.** When your thirst is low and she has a filled canteen
  in her inventory, she gives you a sip directly, using the normal thirst and canteen rules and
  wearing the canteen. No canteen lands in your inventory. See [[Touhou Little Maid]].
- **The Snow task now finds and clears full snow blocks.** She searches for full snow blocks as
  well as layers and harvests them with her own shovel rules. A shovel in her hand collects the
  drops and wears, and without one she still clears the block. The 1.5.1 change needed this search
  fix to work. See [[Touhou Little Maid]].
- **Smaller fixes.** Another player can no longer start your maid's gestation. The HUD and status
  updates stop repeating themselves when nothing changed, and several per-tick scans now look at
  loaded maids instead of every loaded entity.

## 1.5.1 (2026-12-19)

- **Bees make honey in a roofed flower room.** A hive and flowers under one full-block roof work
  through the rain during the day, so a covered flower bed with a hive fills with honey. Glass
  blocks count as a roof; glass panes, trapdoors and single slabs do not. In the open the rain
  keeps bees home, night still sends them home, and the Nether and End stay shut. See
  [[A Flower Room]].
- **Custom maid items now explain themselves and have recipes.** The Family Charm, Maid Stance
  Tool and Maid Whistle appear in JEI and the creative Tools and Utilities tab, with a tooltip
  saying what each does. The stance tool and whistle now have crafting recipes and recipe
  unlocks; the Family Charm keeps its heart of the sea recipe. The two grave tools and the old
  Boss Lairs keepsakes also got lore. See [[Custom Items]].

## 1.5.0 (2026-12-19)

- **Maids now have ten favor levels.** Favor thresholds are 0, 77, 154, 230, 307, 384, 461, 538,
  614, 691 and 768 points, with health rising from 20 to 104 and attack from 2.0 to 7.6. Favor
  comes from idle play, picnics, sleeping in her bed, board games and shared hostile kills; it falls
  on hits, death, neglect past three days and disliked food. Your maids no longer sweep each other
  or you. At level 10, right-click with a Family Charm (a heart of the sea, two gold ingots, an
  amethyst shard and a poppy) to start a three-day gestation; the child
  is born at level 3 with 60 percent of the parent's health, half the damage and 0.65 scale, cannot
  breed, and costs the parent a level if she dies. Stances are
  `/maidoverhaul stance feed|defend|attack`; Defend guards you within six blocks, ignores the four
  raid bosses and returns below 30 percent health. A compact combat HUD shows the maid in trouble
  and the one you last commanded; Alt-drag moves it. Maid damage is scaled to the three-player
  stamina benchmark, so the displayed health and attack are no longer the final damage you see.
  See [[Touhou Little Maid]] and [[Maid Combat]].
- **Containers and doors can be locked with signs.** Hold a normal sign and right-click a chest,
  barrel, shulker box, dispenser, dropper, furnace, smoker, lectern, beacon or door to attach a
  `[Private]` sign. Add players with `[More Users]`; only players who have joined the server can
  be named. Hoppers, droppers, pistons, explosions, redstone doors and Carry On respect the lock.
  An op can open or break a locked block, and the owner's `[Private]` sign is the way to unlock.
  See [[Storage]].
- **Lower enchanting gates keep full offers.** The second enchanting row asks for at most level 10
  and the top row at most level 20; the first row stays vanilla. The enchantment is still rolled
  at its original power, including the top row's full 30. If a row is locked by level, the tooltip
  still shows the red requirement above the XP price. See [[Experience]].
- **XP is a flat 100 per level.** The enchanting table's offers cost 100, 200 and 300 XP, exactly
  one, two and three levels, and an anvil operation costs 100 XP for each level of its vanilla
  cost. The first row keeps its usual level gate; the second row asks for at most level 10 and the
  top row for at most level 20, without weakening the enchantment, which is still rolled at its
  original power. Level 30 takes 3000 XP, more than vanilla's 1395. The 40-level Too Expensive wall
  is gone. The table rows and the anvil label show the XP price. Mining, digging, cutting wood,
  harvesting, farming and travelling now pay XP as well as the usual sources.
- **Death follows the flat curve.** The 20 percent experience penalty still applies only to points
  in completed levels, so it is now a fifth of your completed levels: level 30 drops to 24 and
  loses 600 XP. Partial progress toward the next level is untouched.
- **Boss adds scale with nearby players.** The Wroughtnaut, Frostmaw, Umvuthi and Naga phase and
  enrage add counts use three nearby players as the baseline. Only alive, non-creative,
  non-spectator players within 19.2 blocks (80 percent of the default 24 block leash) count; fewer
  players spawn fewer adds, and above three the growth slows logarithmically: each doubling adds
  half the configured count. For example, six nearby players turn base 2 and base 3 entries into 3
  and 5 adds. Each entry keeps at least one and caps at 32. The baseline is where configured counts
  stay unchanged, not a minimum or cap. Boss health and attack stay fixed.
- **Enrage keeps calling reinforcements.** After the opening wave, an enraged boss repeats its add
  wave every 40 seconds while it has a live target, leaving time to run to the adds, kill them and
  damage the boss. Losing the target resets the wave timer.
- **The Wroughtnaut's enrage waits five minutes.** The old three-minute trigger fired during normal
  play, so it is now 300 seconds of continuous combat; losing the target still resets the clock.
- **Shields survive the Wroughtnaut and Frostmaw.** Their hardcoded shield break no longer destroys a
  diamond shield in one hit; one block takes at most 16 durability, then Shield Expansion's normal
  wear applies. The cap rose to 100 in 1.5.4.
- **The Naga stays in its dive.** The companion's 24 block pull no longer teleports it home during a
  swoop; its stock 50 block home and target range remain.
- **Umvuthi stops healing while idle.** Being pushed out of target range no longer restores its
  health. The healer cranes and their invulnerability are unchanged.
- **The tuning target is a three-player group.** Balance is for diamond gear with lower-mid enchants
  (Protection II, Feather Falling II, Sharpness II, Unbreaking II), not full diamond with no
  Protection.
- **Bosses got tougher.** Health is now 1200 (Wroughtnaut), 2800 (Frostmaw and Umvuthi) and 1600
  (Naga), and attack is 20, 12, 5 and 12. The max-health ceiling is lifted to 4,096 to fit them,
  and a client companion makes Jade and the health bars show the real value. Naga's poison ball is
  6 magic, about four hearts total on a direct hit including poison; it does not grow with Naga's
  Strength. Frostmaw's slam is 2.3 times its attack: about 4.5 hearts ordinarily, 6.4 in phase two
  and 8.6 when enraged after Protection II, so there is no per-hit player cap. The Wroughtnaut takes
  10 percent of entity damage outside its vertical slam recovery, or 15 percent from behind, so a
  group can all chip between slams; during the recovery it takes normal damage from all sides,
  while a hit from behind still does four times normal damage and ends the slam. Its enraged
  ordinary swing is the requested four hearts on the baseline kit; Frostmaw's phase two swipe is
  about 1.75 hearts; Naga's enraged melee is about 2.3 hearts.
- **The Wroughtnaut flinches only from a back hit in the recovery.** Outside the slam recovery chip
  hits no longer stagger or interrupt it. During the recovery front and side hits deal normal
  damage without staggering or ending the slam; a behind hit does 4x, plays the hurt animation and
  ends the slam. The back arc uses the same 220 degree test as the back bonus, including at the
  wrap-around angle.
- **Bosses drop no trophies or seals.** Every kill drops only the stock Mowzie's loot. The old items
  stay in existing inventories and worlds; they are inert keepsakes.
- **The End has more to find.** Better End adds End biomes, plants, materials and structures, and
  Bigger End Cities makes End Cities larger and more branching. The End was reset for 1.5.0, so
  the current End generates with these features from the start; the old End is gone.
- **Carry On lets you move containers and small mobs.** With empty hands, hold Shift and
  right-click a single-block container or a small mob to lift it, then right-click to place it.
  Contents and data come along. A loaded container or a large mob slows you. Hostile mobs,
  waystones, beds, players, maids and locked containers are protected; spawners can still be
  carried. See [[Inventory]].
- **Ordinary mobs fight differently.** Mob AI Tweaks adds moves and tactics to many ordinary mobs
  and some bosses, and the Ender Dragon and Wither fights change. A Warden shows a health bar
  while it fights and a bell can stun it. See [[Hazards]] and [[Combat]].
- **Tab List replaces TabTPS.** The player list footer shows server TPS and tick time (MSPT) for
  every player. TPS near 20 is healthy; MSPT near 50 or below keeps up. No client mod is needed.

## 1.4.5 (2026-12-14)

- **Sharing moves to V.** `T` belongs to the trash slot again, and sharing a hovered item gets its
  own key, `V`, with a container open. The pack carries the keybind, so update the pack to get it;
  the chat word and `/share` work either way. See [[Commands]].

## 1.4.4 (2026-12-13)

- **The minimap is back as the ban carrier.** The mod is installed but the server switches it off
  with a status effect. The cave view of the world map stays blocked by rule, and the surface map
  keeps showing where players are. See [[The Map]].

## 1.4.3 (2026-12-12)

- **Dye gives colour, the cut takes it away.** A waystone plus two dyes becomes a sharestone of
  that colour, and a stonecutter cuts a sharestone back into a waystone for free, with the colour
  lost. Recolouring costs two dyes: strip the colour, then dye the new one. See [[Travel]].
- **Point at an item in chat.** `[item]` in a chat line becomes the item you are holding, as a card
  anyone can hover for the real tooltip, and `/share` does the same for your main hand. Three-second
  wait, no mod needed. Shift+T is Quark's separate sharing gesture. See [[Commands]].

## 1.4.2 (2026-12-12)

- **The bosses come back.** A boss death starts a three in-game day clock, and the boss returns at
  the spot where it died once the area is simulated and no living boss of that kind is within 32
  blocks. The first kill by a player drops the trophy, a repeat drops a seal, and the stock loot
  table is untouched. No key and no cost: the boss comes back on its own. See [[Boss Respawn]].
- **Armour no longer stops the cold.** A full set of four leaves a fifth of the freeze damage instead
  of immunity, three pieces leave a quarter, two a little under a third, one a half and none
  everything. Nothing makes you immune, because the cold is meant to keep asking for heat.
- **The diversity buff is a cushion, not a cure.** While you are freezing, the Regeneration from the
  Spice of Life buff heals at a tenth of its rate. Golden apples and potions still heal at full
  strength, so they remain the emergency answer.
- **Heat bites back.** The Nether's hot biomes now hurt through armour on the same curve as the
  cold, and natural regeneration is suppressed while you overheat. Leaf armour, soul fire and soul
  lanterns, packed ice, blue ice, a powder snow cauldron, Fire Resistance and the Thermoregulator
  are the answers. See [[Cold]].
- **A compass for your grave.** A death puts a Grave Compass in your inventory. The Locator Bar
  draws the grave as a red waypoint marked with a cross, the needle points at the grave rather than
  the death spot, and retrieving the grave removes the compass. See [[Death]].
- **Traders keep a rhythm.** One wandering trader arrives at the start of each in-game day for two
  days, then one in-game day passes with none. It lands on natural ground at your own level, once
  per player, in the overworld only, and killing it or wandering off costs you the rest of that day.
  Vanilla's own spawner is off, so this cycle is the only source. See [[The World]].
- **One stone, any colour.** A stonecutter now cuts a waystone into any of the 15 coloured
  sharestones, and any sharestone back into a waystone. See [[Travel]].
- **A base that keeps running.** Chunk Loaders joins the pack. Four craftable loaders keep an area
  of 1, 9, 25 or 49 chunks loaded with no fuel, and random ticks keep running, so crops and trees
  grow while you are away. The server caps each player at 49 loaded chunks per world and pauses your
  loaders after seven days offline; they start again when you return. Mobs still spawn only around
  players. See [[Server Settings]].
- **Under the hood.** The heat scan is cached for 40 ticks per player instead of 20, so warmth
  behaves the same at less cost. The Heat Coverage and Boss Lairs companions join the custom layer.
- **For staff.** Two grave items exist now: the Grave Returner hands a grave's contents back to its
  owner, and the Grave Buster destroys the grave and its contents. `/function frostgrave:admin/give_tools`
  hands them out. See [[Death]].

## 1.4.1 (2026-12-10)

- **Your Locator Bar.** The pack now carries a small companion mod, so the bar's style and display
  options are yours to set, and one option called `barMode` decides where the bar draws: behind
  everything, which is the default, in front of everything, or stock. The server can still stop
  sending player markers entirely.
- **Values in icons.** The guide, the book and these pages now give thirst and healing in bar icons
  instead of hidden numbers.

## 1.4.0 (2026-12-10)

- **Heat reaches 16 blocks.** Twice the radius of 1.3.0, and the ceiling the temperature mod allows.
  One fire, lantern or stove now warms a hall, and a soul lantern or a packed ice cellar chills just
  as far.
- **Villagers never lock a trade.** Villager and wandering trader offers stay open, and prices no
  longer climb with repeated buying. It runs on the server, so there is nothing to install.
- **Healing keeps going until a bar is nearly empty.** Slow natural regeneration now runs while both
  hunger and thirst stay at three icons or above, so the bars stop healing on the same line instead
  of stopping while both are nearly full.
- **Water is dirty everywhere in the overworld.** Lakes and rivers give dirty water: half an icon
  per sip and usually the Thirst effect. Clean water comes from a rain collector, a cauldron, or a
  canteen with Water Cleansing, and the canteen values are the mod's stock ones.
- **Snow layers stop dropping snowballs.** A shovel pass leaves nothing behind. A snow block still
  gives four snowballs to a plain shovel, so golems and snowball fights stay buildable.
- **The grave carries your name.** The stone over a grave shows who it belongs to instead of the
  word "Grave".

## 1.3.0 (2026-12-09)

The bestiary release. Two new mods are required on both sides, so a 1.1.x client cannot join a
1.3.0 server: update the pack before you connect.

- **The bestiary** ([[Wildex Bestiary]]) is in. Every player gets the book on first join, and it
  fills in as you kill, study through a spyglass or photograph a mob, modded ones included. Progress
  is per player, and hidden entries show as silhouettes. The field guide gains a Bestiary chapter.
- **Exact hearts.** PartialHearts is client only: your health bar shows the real fraction of a
  heart instead of rounding, and its config menu can draw the damage into the heart texture.
- **The useful mobs work again.** Mob griefing is still off for creepers, endermen and the rest, but
  villagers farm and pick up food, sheared sheep regrow wool on grass, allays collect, and piglins
  pick up gold and barter.
- **Under the hood.** The heat scan is cached per player, so warmth behaves as before at less cost.
  The Chipped soul lanterns and the two soul sconces now count as cooling, like a soul campfire.
- **Carried over from 1.1.2.** Heat Cache and the soul-fire cooling tags were tagged in 1.1.2 but
  only reached the live server with this deploy.

There is no 1.2.0. The number skipped on purpose.

## 1.1.2 (2026-12-08)

A fix release for the cold.

- Natural regeneration is suppressed while you are freezing, so the fractional freeze damage
  actually lands instead of being healed faster than it arrives. Heat or wool stops it, and
  Regeneration effects still heal unless that is turned off.
- Heat Cache caches the heat scan per player. The 8 block radius and the warmth values are
  unchanged; only the cost dropped.
- Soul fire counts as cold again, including the soul lantern variants and sconces.
- Right-click harvesting costs one seed of the crop again, taken from the harvest.

## 1.1.1 (2026-12-07)

A retune of the same systems, on the same day as 1.1.0.

- The heat radius went from 5 blocks to 12, then settled at 8.
- Freeze damage is a gradient across your armour slots instead of a pass for one leather piece: a
  full set of four takes no freeze damage, three take a tenth, two a quarter, one a half, and none
  takes everything. Any material counts.
- The frostbite timer is 45 seconds of the damaging tier, with 3 minutes of grace after a join or
  respawn.

## 1.1.0 (2026-12-07)

The first big batch.

- Stamina became a combat budget. Sprinting, jumping, swimming, climbing and mining are free, a
  weapon swing costs, and the bar recovers between bursts.
- Death costs 20 percent of your experience and 10 percent of the durability left on the gear you
  had equipped. The grave still returns everything else.
- Frostbite starts after 45 seconds instead of 5 minutes, and modded lamps, sconces, stoves and
  fires warm a room.
- One chop fells a tree, breaking a snow layer gives one snowball, and a Nature's Compass can point
  at a biome.
- Client additions: cosmetic armour slots, a trash slot, Winter Overhaul, wind-blown snow, thicker
  fog and softer snowfall, and a fix for the spruce saplings and ferns that rendered as missing
  models.

## 1.0.2 (2026-12-06)

The first client pack and the first production world, seed 5716399187330562546. Everything before
this page was a local test world.

## Reading the rest of the wiki

Pages describe the current version. When a page and this changelog disagree, the page wins for how
things work now and this page wins for when it changed. The full difference from a stock modded
world is on [[Server Settings]].
