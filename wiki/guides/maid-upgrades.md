# Maid Upgrades

A maid's power in 1.5.8 comes from three layers: favor levels for health and bauble slots, ordinary
equipment for weapon and armor, and TLM Spell baubles for the multipliers that decide boss fights.
The spell system itself is mostly inactive because Iron's Spellbooks is not installed, but several
of the strongest passive baubles still work. The exact effects are in [[Maid Combat]]; this guide is
about what you can make, what you cannot, and the order that gets the most out of the altar.

> **Scope.** This is pack 1.5.8, with TLM 1.5.4, TLM Spell 1.9.2, Vanilla Companion 1.1.0,
> Affection 1.7.5.3, the server's Maid Overhaul companion and no Iron's Spellbooks or Curios.

## The short version

| Goal | What to get | How | Why it matters |
| --- | --- | --- | --- |
| More gear slots | Favor level 3 | Raise favor to 230 | 30 bauble slots instead of 10, and 80 base health |
| Reliable damage | A Multishot Gohei | 1 diamond, 2 paper, 2 sticks, then anvil books | Danmaku needs only the Gohei; Multishot multiplies the whole stack |
| Survive a boss hit | Soul Book and Ultramarine Orb Elixir | Altar recipes | Soul caps a hit at 20 percent max health; the Orb restores full health on death and breaks |
| The big multiplier | Dreamcloud Crystal | Altar recipe, no Iron's required | +50 percent health, +100 percent attack speed and a 40-damage cap; in 1.5.8 its Resistance is 1 percent, Regeneration is 0.25 HP per 50 ticks and its death revive is off |
| Boss damage | Chaos Book | Altar recipe | Raises a weak hit to a split floor and queues true damage, and clears the target's i-frames after each hit so fast melee lands |
| Warden sonic boom | Magic Protect Bauble | Altar recipe | Cancels sonic boom outright; the Warden's other attacks still need defense |
| Armor and weapon | Normal equipment | Craft, enchant and equip | Any armor and weapon work; there is no maid-only equipment tier |

The first three rows are the cheap baseline. The Dream and Chaos rows are where the observed
damage becomes disproportionate. Neither requires Iron's Spellbooks.

Chaos Book's i-frame reset is easy to miss. After it splits a hit, the target has no invulnerable
time left, so Dreamcloud Crystal's +100 percent melee attack speed lands every swing instead of
being absorbed by vanilla's hit cooldown. The pair is the high-damage melee stack. Without Chaos
Book, a sword's doubled 3.2 swings per second are capped by vanilla's hit cooldown, but an axe's
doubled 2.0 swings per second land fully.

## Favor and the bauble rows

Favor now runs ten levels, from 0 through 768 points; the table is on
[[Touhou Little Maid#Favorability]]. At max favor the maid has 104 HP and 7.6 base attack, and
Dreamcloud Crystal raises her max health by 50 percent to 156. The bauble rows unlock at favor
levels 2 and 3, at 154 and 230 points: 10 slots below 154, 20 up to 230, and 30 from then on. The
handler has 30 internal slots at all times, but the container locks the extra rows, so a maid below
154 favor cannot use a second-row bauble by moving the item. Plan around the 10 and 20 slot stages.
Attack reach follows the same favor ladder: 2.0 blocks at level 0, 3.0 at levels 1 to 4, 4.0 at
levels 5 to 9 and 5.0 at level 10.

Favor also sets the health that Soul Book scales from. The 1.5.8 tuning keeps Flow Core's heal
and damage reduction and Bleeding Heart's heal at small nonzero values, and leaves Dreamcloud
Crystal's Resistance and Regeneration at level 1 with fractional potency. The Soul Book cap stays
at 20 percent of max health, so it scales with the larger health pool.

## Using the altar

The altar is how TLM and TLM Spell hand out their baubles. The structure, the six pillars and the
power-point item are the base mod's; the existing [[Touhou Little Maid]] page covers the shape and
the shrine. The recipe costs in the tables below use the same "power" number JEI shows.

- **Power is a player bank, not a recipe item.** Throw a Power Point item to absorb it. The bank
  caps at 5.0; each item adds its value divided by 100. JEI shows the cost of a recipe, and the altar
  pauses if the bank runs out mid-craft. Right-click the structure again to resume.
- **Ingredients sit on the six pillars** and are consumed on completion. The tables list the recipe
  items with their counts. Tags such as "any fish" mean the tag's matching items.
- **All TLM Spell bauble recipes in this guide are altar recipes.** The only TLM Spell non-altar
  recipes in 1.9.2 are `returning_star` and `starglint_dagger`, and both are disabled without
  Iron's Spellbooks.
- **Base TLM Gohei also has shaped recipes.** The shaped path is the one that costs no altar power:
  one diamond, two paper and two sticks. Both Hakurei and Sanae Gohei use that shape. The altar also
  has older Gohei recipes at 0.15 power; use the shaped recipe unless you specifically want the
  altar path.

## Base TLM combat baubles

All of these are live altar recipes. Their durability, matching damage tags and effects are in the
protection table in [[Maid Combat]].

| Item | Power | Ingredients |
| --- | --- | --- |
| Fire Protect Bauble | 0.2 | 1 nether wart, 1 red dye, 4 blaze powder |
| Drown Protect Bauble | 0.2 | 1 nether wart, 1 lime dye, 4 any fish |
| Explosion Protect Bauble | 0.2 | 1 nether wart, 1 orange dye, 4 obsidian |
| Fall Protect Bauble | 0.2 | 1 nether wart, 1 yellow dye, 4 feather |
| Projectile Protect Bauble | 0.2 | 1 nether wart, 1 blue dye, 4 shield |
| Magic Protect Bauble | 0.2 | 1 nether wart, 1 cyan dye, 4 sugar |
| Nimble Fabric | 0.2 | 1 ender pearl, 1 wool |
| Ultramarine Orb Elixir | 0.3 | 1 emerald, 1 ender pearl, 4 cyan dye |
| Item Magnet Bauble | 0.2 | 3 redstone, 3 iron ingot |
| Mute Bauble | 0.2 | 1 wool, 1 clay ball |
| Wireless IO | 0.2 | 1 ender pearl, 1 chest, 1 hopper |

A vanilla **Totem of Undying** needs no TLM recipe to work in a bauble slot; TLM binds the vanilla
item as a bauble. The Fire, Drown, Explosion, Fall, Projectile and Magic protect baubles each have a
fixed durability of 32 to 128. They can take Mending and Unbreaking, and the material is not a
consumable on a one-for-one basis when Unbreaking procs.

The Magic Protect recipe is the important one for the Warden. Vanilla's `WITCH_RESISTANT_TO` tag
includes `sonic_boom`, so the bauble cancels a Warden sonic boom for one durability point. It also
removes all of the wearer's effects after the cancellation. With Unbreaking and Dreamcloud Crystal's
repair, that cost is small.

## TLM Spell combat baubles

These recipes work on this server except where a row says the recipe is gated. All are altar recipes, so
they use the same power bank as the base table. The `Item` column includes the registry id where
the in-game name is not obvious.

| Item | Power | Ingredients |
| --- | --- | --- |
| Bleeding Heart (`bleeding_heart`) | 0.35 | 2 redstone, 2 diamond, 1 heart of the sea |
| Chaos Book (`chaos_book`) | 0.35 | 1 book, 1 wither skeleton skull, 2 redstone, 1 blaze rod, 1 nether star |
| Silver Cercis Crown (`sliver_cercis`) | 0.15 | 1 amethyst shard, 2 iron ingot, 1 sweet berry, 1 nether star, 1 pufferfish |
| Ember Blood Ring (`spring_ring`) | 0.25 | 2 iron ingot, 2 redstone, 1 blaze powder |
| Wound Rime Blade (`wound_rime_blade`) | 0.45 | 1 diamond sword, 1 packed ice, 1 wither rose, 2 diamond, 1 ghast tear, 1 fermented spider eye |
| Double Heart Chain (`double_heart_chain`) | 0.2 | 4 chain, 1 bleeding_heart |
| Flow Core (`flow_core`) | 0.3 | 2 gold ingot, 2 emerald, 1 heart of the sea |
| Rock Crystal (`rock_crystal`) | 0.25 | 2 cobblestone, 2 obsidian, 1 diamond |
| Soul Book (`soul_book`) | 0.4 | 1 book, 1 golden apple, 2 diamond, 1 totem of undying, 1 ghast tear |
| Dreamcloud Crystal (`dream_cat_crystal`) | 0.9 | 1 quick_chant_ring, 1 double_heart_chain, 1 chaos_book, 1 anchor_core, 1 ultramarine_orb_elixir, 1 magic_protect_bauble |

This is the server's recipe for Dreamcloud Crystal. The other 1.9.2 recipes for the crystal are
enabled only when Iron's Spellbooks or one of the crossover mods is installed; the recipe above
requires no spell mod. It consumes a **Magic Protect Bauble**, so make two if you want
to keep one equipped. It also consumes a time-trace, double-heart and anchor core. Those are the
items the observed maid no longer has in her kit.

The recipe is large but every ingredient is reachable. The expensive parts are the Nether stars in
the Chaos Book and Silver Cercis, the totem in the Soul Book, and the time-trace, chain and anchor
items consumed on the way. That cost is why the observed build should not be treated as an
early-game default.

## Other TLM Spell baubles

These are the remaining active bindings and the two Iron's-only recipes. None is the Warden-kill
offense; some are inert, and the last two are not available here.

| Item | Power | Ingredients | Effect here |
| --- | --- | --- | --- |
| Quick Chant Ring (`quick_chant_ring`, Time Trace Ring) | 0.3 | 2 gold ingot, 2 redstone, 1 ender pearl | Spell cooldown reduction only. Inert without a spell provider |
| Fragrant Ingenuity (`fragrant_ingenuity`) | 0.5 | 4 string, 4 leather, 1 cake, 1 gold ingot | Favor on eating; buffs the owner when the maid feeds her |
| Spring Bloom: Return (`spring_bloom_return`) | 0.35 | 2 pink petals, 2 gold ingot, 1 ghast tear, 1 echo shard | Needs spell casts to build stacks. Inert without a provider |
| Ender Pocket (`ender_pocket`) | 0.5 | 2 string, 2 leather, 1 ender chest, 1 diamond | Remote access to maid backpacks |
| Floating Fox Leaf (`floating_fox_leaf`) | 0.3 | 1 lily pad, 1 slime ball, 1 prismarine crystal, 1 nautilus shell, 1 water bucket | Water walking, shared with the owner within 16 blocks |
| Molten Fox Leaf (`molten_fox_leaf`) | 0.35 | 1 magma cream, 1 blaze rod, 1 fire charge, 1 lava bucket, 1 string | Lava walking and fire, hot-floor and lava immunity; shared within 16 blocks |
| Transmog Necklace (`transmog_necklace`) | 0.2 | 2 glowstone dust, 1 glow ink sac, 1 gold ingot, 2 string | Cosmetic halo style |
| Anchor Core (`anchor_core`) | 0.45 | 1 netherite ingot, 1 beacon, 2 diamond, 1 end crystal, 1 dragon egg | Force-loads the maid's chunk and blocks abnormal save, capture and loot paths |
| Spell Range Table (`spell_range_table`) | 0.25 | 1 book, 3 paper, 1 arrow, 1 lapis | Cast while sitting or riding only. Inert without spells |
| Spell Whitelist (`blue_note`) | 0.25 | 2 lapis, 3 paper, 1 book | Marks spells for the owner. Inert without spells |
| Spell Enhancement Core (`spell_enhancement_core`) | 0.4 | 2 amethyst shard, 2 ender eye, 1 diamond | Recipe runs, but the bauble binding needs Iron's. No maid effect here |
| Arc Cross (`arc_cross`) | 0.6 | Iron's-gated recipe | Recipe is gated by Iron's Spellbooks and does not appear without it |

The exact Spell Enhancement and Arc Cross recipes are not worth planning around here. The
first is craftable but unbound; the second has its recipe loaded only with Iron's Spellbooks. The
five spell-cooldown and spell-range items above are inert because no spell provider is installed,
even though the items can be equipped and their tooltips still speak about casting.

## Dreamcloud Crystal and what it consumes

The recipe is deliberately a chain. You need a Chaos Book, a Double Heart Chain (which itself needs
a Bleeding Heart), an Anchor Core, a Time Trace Ring, an Ultramarine Orb Elixir and a Magic Protect
Bauble; their ingredient rows are above. Production uses the no-Iron's recipe, which uses the Magic
Protect Bauble in place of the Nebula Core. The alternate recipes that use a Nebula Core are the
Iron's-enabled variants and are not active here. The Nebula Core itself is a Winefox drop or
trade, and Winefox is not accessible on this server without Iron's.

After you make the crystal, its exact combat effects are in [[Maid Combat]]: +50 percent max
health (104 to 156 at favor 10), +100 percent melee attack speed, a 40-damage cap, two random
beneficial effects (level II to IV, defensive effects excluded) every 30 seconds, and other maids
within 20 blocks getting +50 percent attack damage and one third spell cooldown. The 1.5.8 tuning
uses a 0.99 incoming multiplier, keeps Resistance level 1 at 1 percent in the Overworld and End
and Regeneration level 1 at 0.25 HP per 50 ticks in the Overworld, and turns the death revive and
extra true damage off; an Ultramarine Orb Elixir is still the death save. The crystal doubles the
held weapon's native cadence: an axe goes from 1.0 to 2.0 swings per second and lands fully on its
own, while a sword's 3.2 swings per second needs Chaos Book's i-frame reset to land every swing.

## What cannot be built here

| Item | What the installed data shows | What it means |
| --- | --- | --- |
| Hairpin (`hairpin`) | No recipe, loot table, trade or advancement references it in the 1.9.2 data. It is in the creative tab and a book illustration | No normal survival path. The observed maid has one, so its origin is outside the installed progression. Its owner-defense route removes at most 5 percent of a hit in the 1.5.8 tuning (cap 0.05); its effect removal, blocking at favor 3 and beneficial-effect extension still work |
| Spell Overlimit Core (`spell_overlimit_core`) | No recipe, loot or trade. Its bauble class has no effect; it is only a check when adding spell books | Unobtainable and inert without Iron's. Do not plan around it |
| Staranchor Pearl (`staranchor_pearl`) | No recipe. The only loot table is the Iron's-gated Starwatch Tower chest, and its other sources are AstroMancer and Winefox trades | Not available here |
| Nebula Core (`nebula_core`) | No recipe. Dropped and traded by Winefox, which requires Iron's | Not available here; the active Dream recipe does not use it |
| Arc Cross (`arc_cross`) | Recipe is loaded only with Iron's Spellbooks | Cannot be crafted or used here |
| Spell Enhancement Core (`spell_enhancement_core`) | Recipe is loaded, but its bauble binding needs Iron's | Craftable display item with no maid effect |
| Return/Star items (`returning_star`, `starglint_dagger`) | Non-altar recipes gated by Iron's | Not part of the maid tree here |

The Hairpin is the standout exception. It is still obtainable only as a legacy or admin item.
Its owner sample runs if it is already present and can remove at most 5 percent of the hit
(`hairpinOwnerMitigationCap 0.05`), leaving the maid to take the rest of the raw hit before her
own armor; the effect-removal and beneficial-effect timing parts still work. The 1.5.8 survival
retune also keeps the old defensive layers (Flow Core, Bleeding Heart, Dreamcloud Crystal's
Resistance and Regeneration, and Double Heart Chain's Dream share) active at small nonzero values,
so they buffer a hit without carrying a boss fight on their own.

## Other gear and tools

- **Armor, shields and weapons** come from the normal game. The sample netherite-and-diamond kit,
  the Gohei's supported enchants and how a maid uses a sword or bow are on
  [[Maid Combat#Tools and gear a maid can actually use]].
- **The broom** is travel, not a combat upgrade: its recipe, favor requirement and flight cost are
  on [[Touhou Little Maid#The broom]].
- **Backpacks** are storage. The slot counts, variants and station backpacks are on
  [[Touhou Little Maid#Gear and storage]]; Ender Pocket from TLM Spell opens a maid's backpack
  remotely.
- **Affection** is not a maid upgrade. Its Emergency Heal and rescue listener apply to a player, not
  to a maid. It does not cure or revive the maid and does not explain the Warden survival numbers.
- **TLM Spell's spell providers** are absent. Iron's Spellbooks, Goety, Ars Nouveau, Psi, Useful
  Magic, SlashBlade and Youkai's Homecoming are not installed. The Youkai's Feasts cooking mod is a
  different mod from Youkai's Homecoming and does not activate providers. Ranged Spell does nothing;
  Spell Combat's melee fallback does work, and is its own damage path worth testing separately.

## What the observed level-3 build actually had

For reference when tuning, this is the 1.4.5 snapshot before the 1.5.8 retune: the
Warden-killing maid had 29 of 30 baubles. Her 18 TLM Spell baubles
were `ender_pocket`, `spell_range_table`, `fragrant_ingenuity`, `rock_crystal`, `chaos_book`,
`floating_fox_leaf`, `wound_rime_blade`, `quick_chant_ring`, `spring_ring`, `spring_bloom_return`,
`bleeding_heart`, `molten_fox_leaf`, `soul_book`, `sliver_cercis`, `transmog_necklace`, `flow_core`,
`hairpin` and `dream_cat_crystal`. Her 11 base TLM baubles were `mute_bauble`, `fall_protect_bauble`,
`magic_protect_bauble`, `nimble_fabric`, `fire_protect_bauble`, `projectile_protect_bauble`,
`drown_protect_bauble`, `item_magnet_bauble`, `wireless_io`, `explosion_protect_bauble` and
`ultramarine_orb_elixir`.

She did **not** have `double_heart_chain`, `spell_enhancement_core`, `arc_cross`,
`spell_overlimit_core`, `staranchor_pearl` or the spell whitelist. Those absences matter when reading
the math: her damage is the Multishot Gohei plus Chaos Book plus Dreamcloud Crystal, and her
1.4.5 mitigation was armor, Resistance II, Soul Book, Flow Core, Dreamcloud Crystal, Magic Protect
and the Hairpin owner sample. No spell cooldown, no spell cast and no Double Heart Chain is part
of the kill.

The exact first-principles numbers are in [[Maid Combat]]. The add-on's provider and item catalog is
in [[Touhou Little Maid: Spell]]. The 1.4.5 result came from the Chaos Book split floor and true
damage, Dreamcloud Crystal's stacking of health, damage reduction, revive and true damage, and the
unconditional effect of Magic Protect on the Warden's sonic boom; the 1.5.8 retune has removed the
Dream defensive layers, the revive and the shared sustain.

## Related

- [[Maid Combat]] for every exact stat, formula and the worked Warden fight.
- [[Touhou Little Maid]] for the base mod, favor and the ten-level table.
- [[Touhou Little Maid: Spell]] for the add-on and its provider gating.
- [[Combat and Gear]] for the player's own equipment path.
