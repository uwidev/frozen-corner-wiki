# Touhou Little Maid

Tameable maids: companions who farm, fight, fish, carry your things, play board games and talk to you.
This is the biggest single mod in the pack after Quark, and the one with the most moving parts.

The official docs are an intro plus developer pages, mostly in Chinese, so the player-facing version is
here. The in-game **Memorizable Gensokyo** book is the other reference, and it is accurate.

The ten-level favor table, family, stances, Defend task, 23-task roster, HUD and three craftable
maid items below are part of pack 1.5.6. Their built-in descriptions and creative and JEI entries
are in the pack too. The detailed combat numbers and altar recipes are in
[[Maid Combat]] and [[Maid Upgrades]].

## Getting one

- **Tame a maid with cake.** That is the whole ritual. She follows you after that.
- On first join you are given the **Memorizable Gensokyo** book. It is a Patchouli book, and the Task
  Book button in her GUI opens the same entry.
- **Right-click her** to open the GUI. **Sneak and right-click** with an empty hand makes her sit.
- **Right-click her with a saddle** to carry her in your arms. Right-click again with the saddle to put
  her down.

The saddle is also how the Affection addon's kiss keybind works: you can kiss her while carrying
her.

## Tasks

Her work is a task, not a job title. Open the GUI, pick a task, and she does it within 12 blocks of her
home point. There are 23:

| Group | Tasks |
| --- | --- |
| Fighting | Attack, Bow, Crossbow, Danmaku, Trident, Gun, Defend |
| Farming | Farm, Sugarcane, Melon, Cocoa, Honey, Grass, Snow, Breed, Shears, Milk |
| Utility | Feed, Torch, Extinguishing, Fishing, Idle |
| Playing | Games |

- Each task has its own settings in the **Task Config** tab, and each task's tooltip says what it
  needs. Bow, for example, wants a bow in her hand and arrows in your inventory.
- **Feed** is not a farm task: she feeds **you** when you are hungry, which is quietly one of the
  best things about her. The overhaul's Feed stance selects this task.
- **Defend** is the overhaul's new task: she guards you within six blocks, targets only hostile
  mobs (never players, neutral animals, other maids or `cfc:bosses`), and returns to you below 30
  percent health. The stance command below selects it.
- **Snow** shovels snow layers and full snow blocks, not just the layers. A shovel in her hand
  collects the drops and wears the tool; without one she still clears the snow.
- **Games** covers the board games, not one task per game.
- **Danmaku** needs a Hakurei's Gohei in her hand. The Spell addon adds two more tasks below.
- The **schedule** is separate: Day Shift, Night Shift or All Day, with Work, Idle and Rest activities.
- A maid on **Idle** is the one who plays games, sits on furniture and uses the bookshelf, keyboard and
  computer. That is how favorability goes up.

## Favorability

The maid overhaul gives favorability ten levels. The level sets health, base attack and how many
bauble slots the maid can use:

| Level | Favor points | Health | Attack | Bauble slots |
| --- | --- | --- | --- | --- |
| 0 | 0 to 76 | 20 | 2.0 | 10 |
| 1 | 77 to 153 | 30 | 3.0 | 10 |
| 2 | 154 to 229 | 40 | 4.0 | 20 |
| 3 | 230 to 306 | 80 | 6.0 | 30 |
| 4 | 307 to 383 | 86 | 6.4 | 30 |
| 5 | 384 to 460 | 92 | 6.8 | 30 |
| 6 | 461 to 537 | 98 | 7.2 | 30 |
| 7 | 538 to 613 | 104 | 7.6 | 30 |
| 8 | 614 to 690 | 104 | 7.6 | 30 |
| 9 | 691 to 767 | 104 | 7.6 | 30 |
| 10 | 768 and up | 104 | 7.6 | 30 |

Level 4 is the skill gate, levels 8 and 9 are the buffer, and level 10 is the family gate. The
overhaul's server companion replaces the Vanilla Companion's four-level table (20, 26, 32 and 40
health with 1 attack); a maid's real power here is still utility first, but a high-favor maid now
hits as hard as a mid-tier sword.

Favorability rises from idle play, picnics, sleeping in her bed and board games, and from kills: a
hostile kill shares four points, forty for a mob in the pack's `cfc:bosses` tag, among maids within
sixteen blocks, with the remainder to the closest. It falls when her own owner hits her (five
points, at most once every ten ticks), and enough owner hits can cross a level floor and lower her
favor level. Hits from other players cost no favor. It also falls on death (one level), on neglect
past three days (ten a day, stopping at the 66 and 33 percent marks) and on eating a disliked food
(five points and nausea). It gates **bauble slots**: the container locks the second row below
level 2 and the third row below level 3, so the slot count jumps at 154 and 230 points. Level 10
opens the family.

## Fighting

Melee follows the held weapon's native cadence: empty hands and a netherite axe swing once a
second, a netherite sword 1.6 times a second and a Gohei 2.0 times a second. Dreamcloud Crystal
doubles that cadence, and an axe lands every doubled swing on its own while a sword needs Chaos
Book's i-frame reset. The per-hit scale is 0.4972. Attack reach is 2.0 blocks at level 0, 3.0 at
levels 1 to 4, 4.0 at levels 5 to 9 and 5.0 at level 10. Mob AI Tweaks' tamed-mob regeneration no
longer applies to maids; TLM's own slow heal, food, canteens and baubles remain. [[Maid Combat]] has
the weapon table, formulas and defense values.

## Retaliation

Hitting another player's maid gives that attacker a two-hit retaliation budget: she strikes at once
and pursues until the budget is spent, the target is gone, or the gap opens past 32 blocks. A repeat
hit adds two more hits to the budget, and there is no chase timer; a different attacker replaces the
pursuit. Hitting your own maid does not provoke that immediately: three hits inside fifteen seconds
make her lash out once, and three lash-outs inside a minute turn the third into the full chase. If
the lash-outs are spread more than a minute apart, the count resets. The first hit-back awards
**She Hit Me Back!**, the third trigger that starts the chase awards **She's Had Enough**, and two
challenge advancements mark the accidents: **I Didn't Mean To!** for killing your own maid and
**She Meant It!** for dying to her lash-out. The rest of the time she will not hit you or the
household.

## Family

At favor 10, right-click the maid with a **[[Family Charm]]** to start gestation. The checks are one
start per player per in-game day and one living child per maid; a child cannot start a family of
her own. A refused attempt neither consumes the charm nor uses the day's start. Gestation is three
in-game days (an hour), and the maid works normally through it. The charm's recipe, description and
refusal messages are on its page.

The child is born at level 3 with 60 percent of the parent's health and half the damage, at 0.65
scale. She follows the parent when she is free to move, sits when the parent sits, and stays put in
home mode when the parent leaves. She can wear armour and carry a weapon, cannot wear a backpack,
cannot breed, and does not grow. If she dies the parent loses a level, and the parent can try again
after the next day. The status rows show the parent's gestation and the child's state; a maid
without either sends no row.

## Stances and the combat HUD

The three stances are mutually exclusive. Change them with `/maidoverhaul stance feed|defend|attack`:

- **Feed** runs the native feed task.
- **Defend** guards you within six blocks, targets only hostile mobs (never players, neutral
  animals, other maids or `cfc:bosses`), and returns to you below 30 percent health.
- **Attack** is native full aggression.

The stance switch is free. `/maidoverhaul attack` orders the nearest maid at the hostile nearest
you. A focused order holds that target for 30 seconds; the shared attack-order cooldown is 0 on this
server, so orders can be renewed immediately.

Two craftable items cover the hand controls. The **[[Maid Stance Tool]]** labels and binds to one of
your maids and a left click cycles her task through your checked cycle; Shift+left-click a maid
opens the cycle editor. The **[[Maid Whistle]]** orders every Attack-stance maid within 24 blocks of
you onto the hostile you look at within 24 blocks; Defend, Feed and Idle maids stay put. Neither
item recalls a maid; the stock Servant Bell does that.

The client companion `maidoverlay` draws a compact HUD at left-center when a maid is in danger: HP
and state for the maid in trouble plus the one you last commanded. It hides when nothing is in
danger, and Alt-drag moves it. The HUD, item bind and cycle screens are all in the pack.

## Custom maid items

Three craftable items are in JEI and the creative **Tools and Utilities** tab, each with its use in
its tooltip: the [[Family Charm]] starts gestation, the [[Maid Stance Tool]] changes a maid's task
and the [[Maid Whistle]] orders a focused attack. Their recipes, checks and targeting are on
[[Custom Items]] and the individual pages. The two staff grave tools and the eight inert Boss Lairs
keepsakes are also collected there.

## Gear and storage

- She has **four armour slots** and hand slots in her GUI. She renders whatever you give her.
- **Baubles** go in her bauble slots: item magnets, projectile protection, undead charms and more.
- **Backpacks** come in 12, 24 and 36 slots. Variants: a **Crafting Table** and a **Furnace** backpack
  (18 slots plus a portable station), an **Ender Chest** backpack, and a **Tank** backpack holding
  10,000 mB of fluid. Right-click her with the backpack to put it on, and use shears to take it off.
- **Glass bottle on a maid** takes her stored experience. It is her experience, so ask first.
  Her experience is stored as raw XP points, not on the player level curve. Each bottle takes 12
  stored points, and throwing it returns 3 to 11 XP, so bottling is lossy. See [[Experience]].

## The altar and the shrine

The altar is her crafting table, and it is a structure, not an item:

1. Build the altar shape. Right-click the red wool four blocks up with a **gohei** to finish it.
2. Six oak pillars hold the ingredients.
3. Altar recipes cost **power points**, which come from the power point item found as loot: throw it
   to collect the points.
4. Recipes are visible in JEI. If the power runs out mid-craft it pauses, and a right-click resumes it.

Altar recipes cannot be crafted at an ordinary crafting table, including from that table's recipe
book: selecting an altar recipe there still places its ingredients, but the result slot stays
empty. The entries stay visible in recipe books until staff remove them.

The altar is also how you **summon a maid** in the first place, and how you **resurrect** one.

When a maid dies she drops a **Film**, which survives fire and lava, and leaves a **Tombstone** holding
her inventory. Revive her at the altar with the film and the usual ingredients, or at a **Shrine**. The
shrine is a rare block found in loot chests, and using it drops your own health to 1, so it refuses if
you are already low. Tombstones are owner-only; sneak and right-click to force the contents into your
inventory even when it is full.

## The broom

Marisa's Broom is an altar craft: three hay blocks, two wooden rods and an ender eye, at 0.2 power.
Place it and ride it, and it flies, **but only with a maid aboard**. She steers, you sit behind her.

With Vanilla Companion installed, flying has a cost:

- She needs **favorability level 2 (192)** to control the broom at all.
- Flight **burns one favorability point every ten seconds**.
- **No ranged weapons while riding.** Melee only, or run.

Flying hostile mobs can still reach you. The broom is travel, not immunity.

## Her voice and her chat

- She ships with a voice, set to `en_us`. If she is silent, the voice site in the maid config needs to
  be **fish-audio**; the server's maid config lists the sites it supports.
- If her dialogue comes out in the wrong language, the server is overriding the language, not your
  client.
- The language model behind her chat is configured **server side**. You do not choose the model and you
  do not need an API key.
- **TTS and chat cost tokens**, which are the server's, not yours. The self-talk addon has switches per
  player and per maid for exactly this reason.

## The addons

Four addons are installed, and together they are what makes a maid feel alive.

**Affection** adds the bond layer:

- **Kiss her** with the keybind (carried or targeted). Each kiss gives 3 favorability, with a 30 second
  cooldown between gains, and the kiss itself has a shorter cooldown as she levels.
- **Bond abilities**, paid in **P Points** from the bond tab: **Lap Pillow** (8), **Emergency Heal**
  (3), **Morning Kiss** (12), **Random Gift** (6). A fifth needs the YSM mod and does nothing here.
- **Morning Kiss needs level 3.** The other three do not check level, only the points.
- **Emergency Heal** catches a lethal hit when you are low, with daily charges per maid.
- **Random Gift** prepares a gift on a timer and throws it to you when you are near. It no longer
  includes spawn eggs, the staff grave tools, creative-only or unbreakable blocks, or infested
  blocks.
- `/tma` has the admin side: `rescue`, `bond prune`, `morning_kiss`. You will not need it.

**Self-Talk** makes her mutter, greet you when you log in, and chat with other maids. It reuses the AI
chat, so it needs a configured model and a persona. The Maid Settings screen has global and per-maid
switches, and maid-to-maid chat is off by default.

**Spell** adds **Spell Combat** and **Ranged Spell** tasks. There is no spell provider because
Iron's Spellbooks is not installed: the tasks can still be selected (the 1.9.2 code does not
enforce the spell-book requirement), Spell Combat falls back to an 8-tick melee attack, and Ranged
Spell does nothing. The passive baubles still work and are the main source of the boss-fight
outliers. See [[Touhou Little Maid: Spell]] and [[Maid Combat]].

**Vanilla Companion** still supplies the broom cost, no ranged on the broom, and a 35-tick Danmaku
charge base. The server's **Maid Overhaul** companion supersedes its four-level balance patch with
the ten-level table above and its own combat scaling; the stats and scaling are in
[[Maid Combat]].

## Practical advice

- **Tame her early.** A base with a maid in it is more pleasant than an empty one, and the mod's charm
  is the point of a cozy server.
- **Name her and dress her.** The model, sound and cosmetic system is deeper than it looks, and the
  server allows model switching.
- **Do not take her into a dungeon on day one.** She is not a tank on these settings, and a lost maid is
  a sad afternoon.
- **Give her a fishing task with an Aquaculture rod.** She only catches Aquaculture fish with one, and
  the vanilla fish otherwise. See [[Fishing]].
- **Photograph her.** Aya's Camera and Exposure both work on maids. See [[Looks and Comfort]].

## Read more upstream

**Upstream:** the [Touhou Little Maid docs](https://tlmwiki.cfpa.team/wiki/intro/) are an intro plus
developer guides, largely in Chinese, and do not cover taming, tasks or favorability for a player. The
in-game Memorizable Gensokyo is better than the website. The addon pages linked from
[[Mods Reference]] cover their own configs.

## Related

- Her photos and cosmetics: [[Looks and Comfort]]
- Her voice settings: [[Voice Chat]]
- Backpacks and what else holds things: [[Inventory]]
- The fumo shelf next to her: [[Fumo]]
