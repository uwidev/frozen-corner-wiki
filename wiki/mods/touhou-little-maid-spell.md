# Touhou Little Maid: Spell

TLM Spell 1.9.2 is the add-on behind the largest combat outliers in pack 1.5.8. Most of its spell
system is inactive here because Iron's Spellbooks is not installed and no spell provider is
registered. The passive baubles still run, and two of them, Chaos Book and Dreamcloud Crystal, were
what turned a normal Multishot Gohei into the 1.4.5 Warden kill; the current tuning keeps both but
scales the damage down and, since 1.5.8, has cut Dreamcloud Crystal's defensive sustain and capped
its random buffs. This page is the add-on catalog; the exact formulas and the worked fight
are in [[Maid Combat]], and the recipes are in [[Maid Upgrades]].

## What runs here

The add-on's spell providers are conditional on their source mods. The server does not have
Iron's Spellbooks, Goety, Ars Nouveau, Psi, Useful Magic, SlashBlade or Youkai's Homecoming. It
does have Youkai's Feasts, which is a different cooking mod and does not provide spell support. No
provider is registered, so no maid can cast a spell, no spell cooldown starts, no spell book is read
and no spell blacklist has anything to act on.

Two details make the task behavior less obvious than the tooltip suggests:

- **The spell-book requirement is not enforced.** `hasSpellBook` returns true in 1.9.2, so the two
  add-on tasks can be selected without a spell book. This is why `Spell Combat` and `Ranged Spell`
  appear usable even though no spell content is loaded.
- **`Spell Combat` has a melee fallback.** Every 8 ticks it clears the target's invulnerable time,
  tries to cast, and if the target is within 3.5 blocks calls the normal maid melee attack. This
  loop ignores the weapon's attack speed and the normal attack cooldown. With a strong weapon it is
  a real damage task even with no spells. Target pickup and cast range are 24 blocks, the melee
  reach is 2.5 plus 1 block, and the far range is 8.5.
- **`Ranged Spell` has no physical fallback.** Every 5 ticks it clears invulnerable time and tries
  to cast. It never deals damage here.
- **The spell-side numbers are live but unreachable.** The spell damage multiplier is 1.0, the
  cooldown multiplier is 1.0, the melee interval is 8 ticks and the far interval is 5 ticks. These
  values apply to the spell task, not to TLM's `Danmaku Attack` task. The 1.4.5 Warden maid used
  the TLM task, so these multipliers are not part of that 74 DPS log.

The TLM Spell baubles that use tick, hurt or death events work without a provider: Chaos Book,
Dreamcloud Crystal, Soul Book, Flow Core, Silver Cercis Crown, Bleeding Heart, Ember Blood Ring,
Rock Crystal, Double Heart Chain and the rest of the movement and utility set. The spell-only
baubles are Time Trace Ring, Spring Bloom: Return, Spell Range Table, Spell Whitelist and Spell
Overlimit Core; those are called out in the catalog. The base TLM protection baubles, including
Magic Protect, are a separate group and are not part of this add-on.

Chaos Book does more than split hits. It zeroes the target's invulnerable time before each split
piece and again when the split finishes, so the target has no i-frames left for the maid's next
swing. That reset is what lets Dreamcloud Crystal's +100 percent melee attack speed turn into
extra landed hits for a sword: without Chaos Book, vanilla's hit cooldown absorbs the faster sword
swings, while an axe's doubled swing lands in full. The reset
belongs to Chaos Book, is per original hit rather than per split piece, and does not change
Danmaku timing. [[Maid Combat]] has the full interaction.

## Bauble catalog

Every item in this table is bound to a TLM bauble slot in 1.9.2. "Altar" means the recipe is
available here; the exact ingredients and power are in [[Maid Upgrades]]. The effect column is the
current behavior, including the tooltip differences explained in [[Maid Combat]].

| Item | Registry id | Availability | What it does |
| --- | --- | --- | --- |
| Bleeding Heart | `bleeding_heart` | Altar | Heals 1 percent of normal damage dealt in the 1.5.8 tuning (heal ratio 0.01); stock heals the maid and owner for 10 percent |
| Chaos Book | `chaos_book` | Altar | Splits an original hit into 5 pieces of at least 0.10, adds true damage of 0.12 or 0.024 percent of target max health, and clears the target's i-frames after the split so later swings land; Dreamcloud Crystal's extra true damage is off in this tuning |
| Double Heart Chain | `double_heart_chain` | Altar | Final damage split; with Dreamcloud Crystal the maid takes 99 percent of the hit in the 1.5.8 tuning (0.99), while without it the maid and the owner within 32 blocks each take 80 percent (0.8) |
| Dreamcloud Crystal | `dream_cat_crystal` | Altar, no Iron's required | +50 percent health, +100 percent attack speed, a 40-damage cap, repair and other-maid aura; the 1.5.8 tuning gives it a 0.99 incoming multiplier, level 1 Resistance at 1 percent in the Overworld and End and Regeneration at 0.25 HP per 50 ticks in the Overworld, caps random buffs at level IV without defensive effects, and keeps the death revive and extra true damage off |
| Flow Core | `flow_core` | Altar | In the 1.5.8 tuning it heals 0.00001 of max health per favor level every 30 ticks and reduces incoming damage by 0.002 per favor level (about 0.016 HP per trigger and 2 percent at favor 10) |
| Fragrant Ingenuity | `fragrant_ingenuity` | Altar | Gives the maid +2 favor when she eats; when she feeds the owner, gives the owner 1 or 2 random beneficial effects |
| Hairpin | `hairpin` | No recipe or loot source found | Routes ordinary damage through the owner's defenses while the owner takes no health loss, but the 1.5.8 tuning caps the mitigation it can remove at 5 percent (0.05); removes negative effects every 10 ticks; blocks negative effects at favor 3; extends new beneficial effects at favor 2 |
| Molten Fox Leaf | `molten_fox_leaf` | Altar | Lava walking, fire and hot-floor immunity; shared with the owner within 16 blocks |
| Floating Fox Leaf | `floating_fox_leaf` | Altar | Water walking and reduced sinking; shared with the owner within 16 blocks |
| Wound Rime Blade | `wound_rime_blade` | Altar | Adds 15 suppress-heal charges per hit and prevents target healing while charges remain; not in the observed kit |
| Silver Cercis Crown | `sliver_cercis` | Altar | Retaliates for 0.1 times the requested health drop to the last attacker; Dreamcloud Crystal triggers it every hit at 0.2 times |
| Soul Book | `soul_book` | Altar | Caps one hit at 20 percent of max health and cancels a hit arriving within 10 ticks of the last allowed one |
| Ember Blood Ring | `spring_ring` | Altar | Outgoing damage +0 to +26.316 percent based on missing health; skips Chaos Book split pieces |
| Rock Crystal | `rock_crystal` | Altar | +8 knockback resistance every 10 ticks; the vanilla cap makes this full knockback immunity |
| Time Trace Ring | `quick_chant_ring` | Altar | Spell cooldown reduction of 25 percent per favor level; inert without a spell provider |
| Spring Bloom: Return | `spring_bloom_return` | Altar | Needs spell casts for stacks; without casts its heal, cooldown refund and effect cleanse never trigger |
| Ender Pocket | `ender_pocket` | Altar | Remote access to maid backpacks |
| Anchor Core | `anchor_core` | Altar | Force-loads the maid's chunk and blocks abnormal save, capture, conversion and loot-drop paths |
| Transmog Necklace | `transmog_necklace` | Altar | Cosmetic halo style |
| Spell Whitelist | `blue_note` | Altar | Opens a spell-marking interface; no spells to mark |
| Spell Range Table | `spell_range_table` | Altar | Cast while sitting or riding only; inert without spells |
| Spell Overlimit Core | `spell_overlimit_core` | No recipe or loot source found | Its bauble is a no-op; it only appears in a spell-book compatibility check, which is inert here |
| Staranchor Pearl | `staranchor_pearl` | Iron's-gated | Void protection and a Void Walk action; not obtainable here |

The `spell_white_list` name in the code is the binding for the item registered as `blue_note`, whose
display name is Spell Whitelist. There is no second Spell Whitelist item.

### Iron's-only bindings and items

Two bauble bindings are not registered here because they require Iron's Spellbooks:

- **Spell Enhancement Core** (`spell_enhancement_core`) has a craftable altar recipe but no active
  bauble binding without Iron's. It is a display item here and does nothing for a maid.
- **Arc Cross** (`arc_cross`) has a recipe only when Iron's Spellbooks is loaded. It is not
  craftable and not bound here. The Goety-gated bindings are absent because Goety is not
  installed.

The add-on also has player items that are not maid baubles. **Wind Seeking Bell**
(`wind_seeking_bell`) searches for and enters The Retreat; it does not affect maid combat.
**Returning Star** (`returning_star`) and **Starglint Dagger** (`starglint_dagger`) are tied to the
Stellar Witch and are gated behind Iron's Spellbooks. **Nebula Core** (`nebula_core`) is a Winefox
drop and trade item, not a craft. None of these is required for the Dreamcloud Crystal recipe.

## Boss and structure content

The boss content in this add-on is conditional on Iron's Spellbooks. **Winefox** and the **Stellar
Endshore** structure are not available here; their structures and boss code are loaded
only with Iron's. The Stellar Witch and AstroMancer trades are part of that same tree. The Starfall
Garden is a separate structure that can appear without Iron's, but it is not the Winefox fight and
does not provide the boss drops.

This is why the item tooltips are misleading in places. The Nebula Core's tooltip calls it a
Stellar Witch reward and the Arc Cross recipe references Iron's materials, but those paths are not
open here. The Dreamcloud Crystal tooltip still says it removes spell cooldowns and grants a
Curios slot; both functions are also inactive here because there are no spell providers and no
Curios. The crystal is still strong for the non-spell reasons listed above.

The installed 1.9.2 data also has no normal acquisition path for two of the strongest-looking items:

- **Hairpin** appears in the creative tab, the English language file and a book illustration, but no
  recipe, loot table, trade or advancement references it. The observed maid has one, so its origin
  is unexplained by the current pack. Its owner-defense route can remove at most 5 percent of a hit
  in the 1.5.8 tuning (cap 0.05), alongside its effect-removal and beneficial-effect timing; it
  should not be mistaken for a standard TLM or TLM Spell mechanic.
- **Spell Overlimit Core** has no recipe, loot, trade or code reward. Its class has no tick or event
  handler of its own; the only reference is a spell-book compatibility check, and that check has no
  effect without spells.

**Staranchor Pearl** is not craftable either. Its only loot table is the Starwatch Tower chest, which
is Iron's-gated, and its other sources are AstroMancer and Winefox trades. It does not appear here.

## Tuning map

The live values are the current values in the server configs under
`config/touhou_little_maid_spell/`, with Maid Overhaul's runtime overrides applied where noted.
The table lists the keys that decide the numbers above, so a later balance change can be traced to
one setting rather than to a tooltip.

| Key | Live value | What it controls |
| --- | --- | --- |
| `silverCercisTrueDamageMultiplier` | 0.1 | Silver Cercis retaliation, doubled by Dreamcloud Crystal to 0.2 (Maid Overhaul effective value) |
| `silverCercisTriggerCount` | 3 | Hits needed without Dreamcloud Crystal |
| `silverCercisCooldownTicks` | 5 | Trigger interval without Dreamcloud Crystal |
| `springRingMaxDamageBonus` | 0.26316 | Ember Blood Ring cap |
| `flowCoreHealthRegenRate` | 0.00001 (runtime override; file 0.001) | Heal fraction of max health per favor level per tick interval |
| `flowCoreDamageReduction` | 0.002 (runtime override; file 0.05) | Damage reduction fraction per favor level |
| `flowCoreTickInterval` | 30 | Ticks between Flow Core heals |
| `bleedingHeartHealRatio` | 0.01 (server config) | Bleed healing fraction of normal damage dealt |
| `doubleHeartChainShareRatio` | 0.8 (server config) | Share for maid and owner when Dreamcloud Crystal is absent |
| `dreamDoubleHeartChainShareRatio` | 0.99 (Maid Overhaul) | Maid's share when Dreamcloud Crystal is worn with an owner present |
| `dreamIncomingDamageMultiplier` | 0.99 (Maid Overhaul) | Final Dream damage multiplier before the 40 cap |
| `dreamRegenerationLevel` | 1 (Maid Overhaul) | Overworld Regeneration level |
| `dreamRegenerationPotency` | 0.25 (Maid Overhaul) | Fraction of Regeneration applied; 0.25 HP per 50 ticks at level 1 |
| `dreamOverworldResistanceLevel` | 1 (Maid Overhaul) | Overworld Resistance level |
| `dreamResistancePotency` | 0.05 (Maid Overhaul) | Fraction of Resistance applied; 1 percent at level 1 |
| `dreamEndResistanceLevel` | 1 (Maid Overhaul) | End Resistance level |
| `dreamRandomEffectMaxLevel` | 4 (Maid Overhaul) | Highest level of a random Dream buff |
| `hairpinOwnerMitigationCap` | 0.05 (Maid Overhaul) | Largest fraction of a hit the Hairpin sample may remove |
| `dreamReviveEnabled` | false (Maid Overhaul) | Dream on-death revive and invulnerability |
| `doubleHeartChainMaxDistance` | 32.0 | Owner sharing range |
| `quickChantRingCooldownReduction` | 0.25 | Spell cooldown per favor level, inert here |
| `rockCrystalKnockbackResistance` | 8 | Knockback resistance before the vanilla cap |
| `hairpinBeneficialEffectExtension` | 1.15 | Beneficial-effect duration multiplier at favor 2 and up |
| `hairpinMinExtensionTicks` | 300 | Minimum added ticks for a beneficial effect |
| `fragrantIngenuityFavorabilityGain` | 2 | Favor per food eaten by the maid |
| `fragrantIngenuityBuffDuration` | 2400 | Owner buff duration, 120 seconds |
| `floatingFoxLeafOwnerRange` | 16.0 | Owner water-walking range |
| `moltenFoxLeafOwnerRange` | 16.0 | Owner lava-walking range |

The direct damage and true-damage keys are the ones a Warden-kill baseline is most sensitive to:

| Key | Live value | What it controls |
| --- | --- | --- |
| `chaosBookDamageSplitCount` | 5 | Number of pieces per original hit |
| `chaosBookMinSplitDamage` | 0.10 | Floor per piece, so a hit below 0.5 becomes 0.5 |
| `chaosBookTrueDamageMin` | 0.12 | True-damage floor per original hit (Maid Overhaul effective value) |
| `chaosBookTrueDamagePercent` | 0.00024 | True damage as a fraction of target max health (Maid Overhaul effective value) |
| `soulBookDamageThresholdPercent` | 0.2 | Cap as a fraction of maid max health |
| `soulBookDamageIntervalThreshold` | 10 | Ticks after an allowed hit before another is allowed |
| `dreamCrystalExtraTrueDamageEnabled` | false | Adds true damage equal to each original hit when enabled |
| `dreamCrystalUseEffectWhitelist` | true | Uses the whitelist instead of the blacklist for random beneficial effects |
| `dreamCrystalEffectWhitelist` | regex list | Vanilla and installed mods allowed for random effects |
| `dreamCrystalEffectBlacklist` | list | Exclusions, including invisibility, listed modded effects, Resistance, Regeneration, Absorption, Health Boost and Instant Health |
| `springBloomReturnMaxStacks` | 3 | Maximum stacks, unreachable without spell casts |
| `springBloomReturnStackDurationTicks` | 400 | Stack lifetime |
| `springBloomReturnGainCooldownTicks` | 20 | Stack gain cooldown |
| `springBloomReturnTriggerCooldownTicks` | 200 | Trigger cooldown |
| `springBloomReturnDamageThreshold` | 4.0 | Flat trigger threshold |
| `springBloomReturnDamageThresholdRatio` | 0.1 | Max-health trigger threshold |
| `springBloomReturnHealRatio` | 0.05 | Heal fraction of max health |
| `springBloomReturnCooldownRefundRatio` | 0.2 | Spell cooldown refund at favor 2 and up |

The task values in `combat.toml` are separate from those bauble values:

| Key | Live value | What it controls |
| --- | --- | --- |
| `maxSpellRange` | 24.0 | Spell task target pickup and cast range |
| `meleeRange` | 2.5 | Spell Combat melee task reach, plus the 1 block check |
| `farRange` | 8.5 | Ranged Spell firing distance |
| `maidDamageMultiplier` | 1.0 | Spell task damage multiplier |
| `maidCooldownMultiplier` | 1.0 | Spell task cooldown multiplier |
| `meleeAttackInterval` | 8 | Ticks between Spell Combat melee attempts |
| `farAttackInterval` | 5 | Ticks between Ranged Spell cast attempts |
| `spellBlacklist` | `irons_spellbooks:spectral_hammer` | Spells the maid is told not to cast, with no providers loaded |
| `powerfulFriendlyFireProtection` | false | The extra bypass-friendly-fire guard; the normal friendly guard is separate |

The configs are the source for a nerf test. The TLM Spell values are active even when the related
spell is not: for example, `quickChantRingCooldownReduction` still parses and the item still equips,
but no cooldown exists to shorten. That distinction matters when deciding whether to remove a
recipe, change a number or disable a task.

## Read more upstream

No player-facing upstream wiki for TLM Spell 1.9.2 on 1.21.1 was found to point to. Its in-game
tooltips, the altar's JEI recipes and the installed configs are the practical reference for this
server. The base mod's docs are separate, and the [[Touhou Little Maid]] page says where they help
and where they do not. The server's authoritative numbers are summarized in [[Maid Combat]].

## Related

- [[Maid Combat]] for exact formulas, damage order, true damage and the worked Warden fight.
- [[Maid Upgrades]] for recipes, altar power and the Dreamcloud Crystal chain.
- [[Touhou Little Maid]] for the base mod and its four add-ons.
- [[Mods Reference]] for where the rest of the pack is documented.
