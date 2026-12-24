# Maid Combat

This is the 1.5.8 reference for what a maid can do in a fight. The server's Maid Overhaul companion
gives favor ten levels, raises health and attack with favor, and scales every maid hit down to a
benchmarked fraction of the rolled damage. The stat sheet still looks modest next to a player, and
the effective numbers are lower than the tooltip suggests.

All values below are for the server's Normal difficulty. HP means health points; 2 HP is one heart.
"Stock" means the unmodified mod default when the server and add-ons have not overridden it. The
observed Warden log in the last section was measured on 1.4.5, before the overhaul; it is kept as
history, not as a current projection.

> **Scope.** This page covers TLM 1.5.4, TLM Spell 1.9.2, Vanilla Companion 1.1.0, Affection
> 1.7.5.3 and the server's Maid Overhaul 0.1.0 as installed in pack 1.5.8.

## What changes a maid's numbers

| Component | Installed build | What it changes |
| --- | --- | --- |
| Touhou Little Maid | 1.5.4 | Melee, Danmaku, favor thresholds, bauble slots, tasks, altar |
| Touhou Little Maid: Vanilla Companion | 1.1.0 | Broom cost, no ranged attacks on the broom, 35-tick Danmaku charge base |
| Touhou Little Maid: Spell | 1.9.2 | Two tasks, 23 bauble bindings, boss content |
| Touhou Maid: Affection | 1.7.5.3 | Player rescue only, not a maid heal or revive |
| Maid Overhaul (server) | 0.1.0 | Ten-level favor and stat table, favor events, child and gestation, stances, Defend task, weapon-native cadences, favor-scaled reach, outgoing and defensive combat tuning, four advancements, HUD data, friendly fire guard |

Iron's Spellbooks and Curios are not installed. TLM Spell spell providers are inactive. That
matters for the combat conclusion: passive baubles such as Dreamcloud Crystal, Chaos Book, Soul
Book, Flow Core and Magic Protect still work, while the spell system around them does not. The
Spell add-on's own article is [[Touhou Little Maid: Spell]]; the recipes are in [[Maid Upgrades]].

> **Baseline conclusion.** A maid at high favor has 104 HP and 7.6 base attack, and every hit is
> then scaled to 49.72 percent of the rolled melee damage (or the Danmaku scale, 73.94 percent
> times the favor factor). Passive baubles still carry the boss damage: Chaos Book splits and
> converts a hit, Dreamcloud Crystal raises health and doubles the held weapon's cadence, and the
> pair still produces far more than the tooltip. The 1.5.8 survival retune cuts the defensive
> sustain down rather than removing it: at favor 10 Flow Core cuts damage by 2 percent and heals a
> sliver, Dreamcloud Crystal keeps 1 percent Resistance and a slow Regeneration but its death
> revive is off, the Hairpin owner sample can remove at most 5 percent of a hit, and Double Heart
> Chain leaves the Dream wearer 99 percent. Nothing here needs a spell provider.

## Favor and the stat sheet

Favor uses ten levels. The thresholds, max health, base attack and bauble-slot values are on
[[Touhou Little Maid#Favorability]]; the Maid Overhaul table replaces the four-level Vanilla
Companion table.

The combat additions that are easy to miss:

- **Weapon cadence is native**: empty hands and an axe swing once a second, a diamond or netherite
  sword 1.6 times a second, and a Gohei 2.0 times a second. Dreamcloud Crystal doubles the held
  cadence. The old 4.0 base and the stripped weapon modifiers are gone.
- **Attack damage grows with favor**, from 2.0 to 7.6, but it is the input to TLM's roll, not the
  damage the victim takes. Maid Overhaul's `finalDamageScale 0.4972` multiplies every non-Chaos
  maid hit after the roll, four times the 1.5.5 value, so a 7.6 base plus weapon damage lands at
  about half the tooltip. Danmaku has its own scale, described below.
- **Attack reach grows with favor**: the base is 2.0 blocks, with +1 at favor levels 1, 5 and 10.
  Reach is 2.0 blocks at level 0, 3.0 at levels 1 to 4, 4.0 at levels 5 to 9, and 5.0 at level
  10. Sweep range is unchanged. A broom blocks ranged attacks; that is travel, not a combat
  upgrade.
- **Mob AI Tweaks' tamed-mob regeneration is off for maids**: the `maid_tamed_regen` datapack adds
  maids to its exclusion tag. TLM's own 0.05 HP per second, food, canteens and baubles still heal.
- **The bauble handler always has 30 slots**, but the container locks the second row below favor 2
  and the third row below favor 3. Ten slots is the working limit until 154 favor, 20 until 230,
  and 30 from then on. The extra rows are a jump at level 3, not a per-level gain.
- **Dreamcloud Crystal raises max health by 50 percent** through an attribute modifier. At favor 10
  that turns 104 HP into **156 HP**; at lower favor it scales with the current base.
- **The maid has a 36-slot backpack**, not additional combat slots. Curios is absent, so the
  Dreamcloud Crystal's Curios slot bonus and the separate Curios accessory inventory do nothing.
- **Same-owner friendly fire is blocked**: a maid's sweep or spell cannot hurt her owner or another
  maid of the same owner. The owner's direct hit still lands and still carries its favor cost;
  TLM's own sweep guard covers the player's sweep while one of their maids is in range.

## Melee attacks

The `Attack` task uses TLM's melee behavior. The cooldown between swings is `20 / attack speed`
ticks, rounded down by the game's timer. The swing always applies the full weapon hit; a maid never
receives the player's attack-strength penalty for swinging early. Weapon attack damage and attack
speed modifiers apply, and the weapon's enchantments apply normally. The companion reads the held
weapon's native speed (TLM's 4.0 base plus its attack-speed modifier) instead of letting the item
modifier clamp the base.

| Weapon | Rolled hit at favor 10 | Attack speed | Swing interval | Landed hit | Landed DPS |
| --- | --- | --- | --- | --- | --- |
| Unarmed | 7.6 | 1.0 | 20 ticks | 3.78 | 3.78 |
| Hakurei or Sanae Gohei | 11.6 | 2.0 | 10 ticks | 5.77 | 11.54 |
| Diamond sword | 13.6 | 1.6 | 12 ticks | 6.76 | 11.27 |
| Netherite sword | 14.6 | 1.6 | 12 ticks | 7.26 | 12.10 |
| Diamond axe | 15.6 | 1.0 | 20 ticks | 7.76 | 7.76 |
| Netherite axe | 16.6 | 1.0 | 20 ticks | 8.25 | 8.25 |

The Gohei adds 4 damage and removes 2 attack speed. Both Gohei variants have the same damage and
speed. Sharpness and other weapon enchantments raise the hit normally. The table uses favor 10
(7.6 base attack); lower favor lowers every rolled hit by the same amount. A landed hit is the
rolled hit times **0.4972**; the DPS column applies that and the landed rate (a sword's 12-tick
schedule lands 1.67 times per second). A Dreamcloud Crystal melee swing is multiplied by an
additional **0.5077**, so a netherite sword's 7.26 landed hit becomes 3.69 before armor. The
numbers still exclude armor, enchantment protection and other baubles.

The swing intervals are what the task schedules, not always what lands. Vanilla ignores an equal
hit while the target's invulnerable time is above 10, so a Dreamcloud Crystal sword's 6-tick swings
still land at the ordinary 12-tick pace on their own, while an axe's doubled 2.0 swings per second
land fully. Chaos Book clears the timer; the Chaos Book section below works through what that
changes.

Attack reach is `ENTITY_INTERACTION_RANGE` plus the favor reach bonus. The base is **2.0 blocks**,
and the bonus is +1 at levels 1, 5 and 10, so reach is 2.0 blocks at level 0, 3.0 at levels 1 to
4, 4.0 at levels 5 to 9, and 5.0 at level 10. Stock TLM would add up to 5 blocks. A maid on a broom
does not use ranged attacks; that is a travel mode, not a combat upgrade.

## Danmaku

The `Danmaku Attack` task needs a **Hakurei Gohei or Sanae Gohei in the main hand**. Both are 1200
durability, take 1 durability per shot and 2 per melee hit, and use `setNoRepair`. That blocks anvil
repair-combining; it does not block Mending or Unbreaking.

| Setting | Live value |
| --- | --- |
| Charge time | 35 ticks minus 5 per Quick Charge level |
| Quick Charge above 4 | Fires immediately |
| Observed Quick Charge 3 charge | 20 ticks |
| Cooldown added after a shot | 2 ticks |
| Projectiles, one visible target, no Multishot | 1 aimed shot |
| Projectiles, one visible target, Multishot | 3-shot fan |
| Projectiles, 2 to 5 visible same-type enemies | 8-shot fan |
| Projectiles, 6 or more visible same-type enemies | 32-shot fan |
| Steady interval at Quick Charge 3 | About 22 ticks, or 1.1 seconds |

"Visible" means the maid can see the entity, can attack it, and it has the same entity type as the
current target. The fan size counts those entities, not the number of hits taken.

Per-projectile damage is the **base attack damage** times the pattern multiplier, then Maid
Overhaul's Danmaku scale. It is not the weapon's added damage and not the maid's total
attack-damage attribute. The base value now follows favor (2.0 at level 0 to 7.6 at levels 7 to
10). The Danmaku scale is `0.7394 * danmakuLevelScale(level)`: level 0 and 1 use 1.8392, levels 2
to 5 taper to 1.0, levels 5 to 7 rise to 1.0965, and levels 7 to 10 taper to 1.0885. At level 3
(6.0 base attack, factor 1.4196) a single aimed shot lands at about 6.3 before armor, a Multishot
volley at about 7.6 per projectile, and a 32-shot fan at about 9.4 per projectile. Use the in-game
damage numbers for a live target rather than the tooltip.

The Gohei's +4 weapon damage does not enter this calculation. Dreamcloud Crystal's attack-speed
bonus also does not change the charge time or the 2-tick shot cooldown. Quick Charge is separate:
the 35-tick base is Vanilla Companion's change from TLM's stock 20-tick base.

Supported Gohei enchantments and their live effects:

- **Multishot**: three projectiles at one target. It does not add projectiles once the fan is already
  at 8 or 32.
- **Quick Charge**: one fewer 5-tick step in the charge per level, then an immediate shot above 4.
- **Speedy**: multiplies projectile velocity by 2 at level I and 3 at level II.
- **Impeding**: applies Slowness with amplifier equal to the enchantment level. The duration is
  `(20 + level * 10) * 20` ticks: levels 1 to 4 give 30, 40, 50 and 60 seconds. Level 4 is
  Slowness V for 60 seconds, refreshed by every hit.
- **Ender's Ender**: allows the Danmaku to damage Endermen and the Ender Dragon.
- **Mending and Unbreaking** work. Power, Punch, Flame and Infinity are not supported by the Gohei's
  Danmaku path.

Danmaku projectiles discard after 200 ticks, 10 seconds. The Impeding slow is a real control layer:
at level 4 each hit refreshes Slowness V for a minute.

## Spell Combat and Ranged Spell without Iron's Spellbooks

TLM Spell adds two tasks but none of the spell providers are installed here. Their tooltip asks for a
spell book, and `hasSpellBook` returns true anyway, so the tasks can be selected without one. What
they then do is very different.

- **Spell Combat** runs a melee fallback. Every **8 ticks** (0.4 seconds) it zeroes the target's
  invulnerable time, attempts to cast a spell, and does nothing if there is no provider. If the
  target is within `meleeRange + 1`, which is **3.5 blocks**, it calls the normal maid melee attack.
  This ignores weapon attack speed and the normal attack cooldown. With a netherite sword at 8
  damage per hit that is 20 raw DPS before enchantments, Chaos Book or Dreamcloud Crystal.
- **Ranged Spell** has no physical fallback. Every 5 ticks it zeroes the target's invulnerable time
  and attempts a cast. There is no spell to cast, so it never deals damage here.
- **All spell casting, spell cooldowns, spell range and spell blacklists are inactive.** Time Trace
  Ring, Spring Bloom: Return, Spell Range Table, Spell Whitelist, Spell Overlimit Core and Spell
  Enhancement Core lose their spell-side functions. Baubles with passive combat handlers still work.
- The `maidDamageMultiplier` and `maidCooldownMultiplier` settings apply to the spell task's damage
  and cooldown paths, not to TLM's Danmaku task. The observed Warden maid used the TLM task
  `touhou_little_maid:danmaku_attack`, so those multipliers do not explain her damage.

The melee fallback is worth its own balance test. It is not a dead task, and it turns any high-damage
weapon into a fixed 2.5 hits per second. It is separate from the Multishot Danmaku stack that did the
observed Warden kill.

## True damage

TLM Spell's "true damage" is **not a Minecraft damage type**. It is a queued direct health write in
`TrueDamageUtil`, merged per entity and per tick. It does not call `hurt`, does not appear in the
normal damage event chain and has no damage-type ID, armor bypass tag or death-message entry to
inspect.

What it bypasses and what it does not:

- Bypasses armor, Resistance, enchantment protection, ordinary damage caps, invulnerability frames
  and the normal damage pipeline. The target loses the health directly.
- Rejects **players and maids** as targets. It skips targets that are not alive.
- A target implementing `ITrueDamageRedirect` can intercept it. Winefox has such a redirect; the
  Warden has no such handler.
- It bypasses TLM Spell's own Flow Core, Soul Book and Dreamcloud Crystal reductions, because those
  are handlers in the ordinary health-write path.
- The attacker still receives kill credit, and death drops still occur. Because there is no damage
  event, Bleeding Heart does not heal from it and no `LivingDamageEvent.Post` protection reacts.
- TLM Spell also has a few non-true paths that call a direct `setNewHealth`, for example Wound Rime
  Blade's heal suppression. Those are not true damage and should not be grouped with it.

The Warden fight shows the definition cleanly: a single logged true-damage request of **36.6** was
applied as six merged requests and moved the Warden from 455.0 to 418.4 HP. There was no armor step,
no Resistance step and no Warden resistance check in between.

## Outgoing damage from TLM Spell baubles

### Chaos Book

On each original maid hit, Chaos Book replaces the direct hit with **5 separate damage instances**
of `max(original / 5, 0.10)` each. It zeroes the target's invulnerable time before each piece and
again when the split finishes. The total direct damage is therefore `max(original, 0.5)`, so any
hit below 0.5 is raised to 0.5 and any larger hit keeps its value, split five ways. At the 1.5.6
melee scale the split pieces are small, so the reset is usually worth more than the floor.

The final reset matters beyond the split. The target begins the maid's next swing with
`invulnerableTime` at 0, so the melee task's full attack rate reaches it. Without Chaos Book,
vanilla ignores an equal hit while that timer is above 10: a Dreamcloud Crystal sword's 6-tick
swings are wasted at 6-tick spacing and land only at the ordinary 12-tick pace. With Chaos Book
equipped they all land; an axe's 10-tick Dream swings land either way. At max favor, Chaos Book
without Dreamcloud Crystal gives a netherite sword's 12-tick task cooldown about 1.67 landed hits
per second; adding Dreamcloud Crystal doubles
attack speed from 1.6 to 3.2, shortens the schedule to 6 ticks, and the 6-tick swings now land,
about 3.33 hits per second. The reset is per original hit, not per split piece. Danmaku is
unaffected because its charge and shoot intervals never read attack speed.

Each original hit also queues true damage of `max(0.12, 0.00024 * target max health)`; the current
tuning writes those effective values at runtime. A 500 HP Warden takes `max(0.12, 0.12) = 0.12`
Chaos true damage per projectile. Dreamcloud Crystal's separate extra-true-damage effect is
disabled in this tuning. This true portion is queued once per original hit, not once per split
piece. The split pieces use `InfoDamageSource` and are not themselves split again or allowed to
trigger the hurt-head true-damage handlers.

The head handlers only run for the original hit. That is why a three-projectile volley produces
three Chaos true requests and not fifteen.

### Dreamcloud Crystal

At max favor, with 104 base health, Dreamcloud Crystal adds +50 percent max health, to 156 HP, and
+100 percent attack speed. The attack speed applies to the melee cooldown only, never to Danmaku
charge. The tooltip lists most of the effects but not the attack-speed bonus. The doubled rate is
not extra hits by itself: vanilla ignores an equal hit while the target's invulnerable time is
above 10, so a 6-tick sword schedule lands at the ordinary 12-tick pace unless something clears
the timer. Chaos Book does that on every hit, which is why the two baubles are paired for a sword;
an axe's doubled 2.0 swings per second land in full without it. The reset is described under Chaos
Book above.

On ordinary damage the current tuning applies a 0.99 final multiplier (the stock value is 0.7)
after its fractional Resistance, and keeps the absolute cap of 40. It is the last health handler
before Double Heart Chain, if that is present. It blocks all non-beneficial effects and
immunizes the wearer to fire, drowning, explosion, direct vanilla magic and lava. The sonic boom
is neither direct magic nor one of those types, so it is not in this immune list.

It also has these combat-relevant effects:

- **Extra true damage**: the current tuning sets this off. When enabled it would queue true damage
  equal to the hit amount, adjusted for target invulnerability frames; with it off, the splash
  below has no bonus to share.
- **Splash**: enemies within 5 blocks of the primary target take 10 percent of the true-damage
  bonus as true damage. Players and maids are excluded.
- **Aura**: other maids within 20 blocks get +50 percent attack damage and one third spell cooldown.
  The wearer is excluded. The attack-damage modifier is a normal attribute modifier, so it boosts
  melee weapon damage but not the base attack value Danmaku reads.
- **Repair**: repairs 1 durability per second on the wearer's items, including armor, weapons,
  shields and baubles.
- **Random buffs**: every 600 ticks, 30 seconds, gives two distinct beneficial effects at amplifier
  1 to 3, which is level 2 to 4, for 600 to 1200 ticks, 30 to 60 seconds. The list uses whitelist
  `regex:` patterns for vanilla and several installed mods; the blacklist excludes invisibility,
  listed modded effects, and the defensive effects Resistance, Regeneration, Absorption, Health
  Boost and Instant Health.
- **Dimension buffs**: every 20 ticks, in the Overworld the wearer gets Saturation II for 300
  ticks, plus level 1 Resistance and Regeneration at fractional potency: Resistance I at 0.05
  potency is 1 percent damage reduction, and Regeneration I at 0.25 potency heals 0.25 HP every
  50 ticks. In the Nether it gets Strength III, Speed III and Haste III. In the End it gets Night
  Vision IV, Strength IV and Resistance I at the same 1 percent. There is no Resistance II,
  full-strength Regeneration I or End Resistance IV any more.
- **Revival**: disabled in this tuning (`dreamReviveEnabled false`), so the crystal no longer
  restores health or grants invulnerability on death.
- **Aggro guard**: a mob is prevented from acquiring the maid as a target unless it is a boss in the
  boss entity tag that the maid has hit within the last 6000 ticks. Non-boss mobs already targeting
  her may keep their current target until the next target change.
- **Owner interactions**: the aura affects other maids, not the owner. The wearer repairs her own
  items. The revive is off in this tuning; the extra true damage is off too.

The 40-damage cap is applied after armor and Resistance. At max favor the Soul Book cap is 20
percent of 156 HP, or 31.2, so the Dream cap is not the tighter layer.

### Silver Cercis Crown

Silver Cercis watches the requested health decrease before Soul Book, Flow Core or Dreamcloud
Crystal process it. The target is the maid's last attacker, or her current target if the last
attacker is not combat-alive. The current tuning sets the multiplier to **0.1 times the requested
health drop**, and **0.2 times** that drop when Dreamcloud Crystal is equipped.

With Dreamcloud Crystal it triggers on every hit. Without it, it needs 3 hits or more than 5 ticks
since the last trigger. It can reflect even though the maid loses no health. A protection bauble
that cancels the hit outright prevents this health-write path. Soul Book cancels later, inside the
health write after Silver has already seen the requested drop, so Silver still fires on a
Soul Book-blocked hit.

### Bleeding Heart

The current tuning sets its heal ratio to 0.01, so Bleeding Heart heals the owner or the maid for
1 percent of the post-mitigation damage on each damage event where the maid is the source (the
stock value is 10 percent). It fires on each Chaos Book split piece, not on true damage, and has
no distance limit to the owner.

### Ember Blood Ring

On outgoing damage, before the hit is resolved, it computes
`percent = clamp(1 - current health / max health, 0, 0.26316)` and multiplies the hit by
`1 + percent`. It is +0 percent at full health and +26.316 percent at 26.316 percent health or
below; the current tuning lowers the cap from the stock 0.5. The code uses missing health only; the
tooltip's "below or above" wording does not describe a second branch. It skips the Chaos Book split
events (`chaos_book` and `chaos_book2`) so those five pieces do not multiply again.

### Lesser offensive baubles

- **Wound Rime Blade**: records the target's health and adds 15 suppress-heal charges per hit. Each
  attempted heal consumes one charge and is canceled until charges run out. It is not in the
  observed maid's kit, and the Warden does not heal.
- **Fragrant Ingenuity**: gives the maid +2 favor when she eats, with no explicit cooldown in the
  bauble's own tick path. When she feeds the owner, the owner gets one random beneficial effect at
  amplifier 0 for 2400 ticks, or with Dreamcloud Crystal two distinct effects at amplifier 1 to 9
  for 2400 to 4800 ticks. It is a favor and owner-buff item, not a direct combat multiplier.
- **Spring Bloom: Return**: needs spell casts to build stacks. None of its trigger, heal or cooldown
  parts run without a spell provider.
- **Time Trace Ring**: reduces spell cooldown by 25 percent per favor level. It has no spell cooldown
  to reduce here.
- **Spell Range Table, Spell Whitelist and Spell Overlimit Core**: their only spell-side functions
  are inert without providers. Spell Overlimit Core's bauble class itself does nothing; it is
  checked only when deciding whether a spell book can be added.

## Surviving a hit

### Hard protection first

Protection baubles cancel a whole matching hit for 1 durability. They are not damage reduction.
Their durability and the matching damage-source tag are:

| Bauble | Durability | Cancels | Extra effect |
| --- | --- | --- | --- |
| Fire Protect | 128 | `IS_FIRE` | Fire Resistance 300 ticks and extinguishes |
| Drown Protect | 64 | `IS_DROWNING` | Refills air |
| Explosion Protect | 32 | `IS_EXPLOSION` | None |
| Fall Protect | 32 | `IS_FALL` | None |
| Projectile Protect | 64 | `IS_PROJECTILE` | None |
| Magic Protect | 128 | `WITCH_RESISTANT_TO` | Removes all effects |
| Nimble Fabric | 64 | `IS_PROJECTILE` | Tries up to 16 teleports to a safe spot |

Vanilla 1.21.1's `WITCH_RESISTANT_TO` tag includes `minecraft:magic`, `minecraft:indirect_magic`,
`minecraft:sonic_boom` and `minecraft:thorns`. **Magic Protect therefore cancels a Warden sonic boom
completely for 1 durability**, and its "removes all effects" is only a minor cost because
Dreamcloud Crystal re-applies its beneficial dimension buffs. With Unbreaking and 1 durability
repaired per second, a 128-durability Magic Protect is effectively permanent against a sonic boom
every few seconds.

The stock TLM death saves are separate from this table. The Ultramarine Orb Elixir has 6 durability
and restores full health on death; it breaks at 0 and fails against damage that bypasses
invulnerability. A vanilla Totem of Undying also works in a bauble slot through TLM's
`UndyingTotemBauble` and is consumed on use. Dreamcloud Crystal's revive is disabled in this
tuning.

### The health-write pipeline

For a normal hit that is not canceled by a hard protection, the layers apply in this order. The
order matters because some effects see the requested health drop and some see the final one.

1. **Hairpin owner sampling**, if equipped. The hit is replayed through the owner's defenses and the
   owner's resulting health loss replaces the incoming amount before the maid's own armor and other
   reductions. The owner does not lose that health and their armor takes no durability damage. The
   owner must be in the same dimension; there is no distance check. The current tuning caps the
   mitigation this can remove at 0.05 (`hairpinOwnerMitigationCap 0.05`), so the step can reduce the
   incoming amount by at most 5 percent; its effect-removal and effect-duration parts still work as
   before.
2. **Maid armor, Resistance and enchantment protection.** These are the vanilla formulas. The sample
   maid has armor 20 and toughness 10, with no Protection enchantments.
3. **Silver Cercis Crown** looks at the requested drop and queues its retaliation, with the Dream
   multiplier if applicable. This happens before the next two steps.
4. **Soul Book** caps the hit at 20 percent of max health and cancels a hit entirely if it arrives
   within 10 ticks of the last allowed one. It sets the allowed-hit timestamp only for a hit it lets
   through. At 156 HP with Dreamcloud Crystal the cap is 31.2; at 104 HP without it the cap is 20.8.
   The 10-tick window is 0.5 seconds; a Normal Warden's melee interval is longer, so that window
   rarely binds in this fight.
5. **Flow Core** reduces the hit by 0.2 percent per favor level (`flowCoreDamageReduction 0.002`,
   2 percent at favor 10) and heals 0.00001 of max health per favor level every 30 ticks
   (`flowCoreHealthRegenRate 0.00001`; about 0.016 HP per trigger at 156 HP and favor 10).
6. **Dreamcloud Crystal** applies its fractional Resistance in the Overworld and End (level 1 at
   0.05 potency, or 1 percent), then a 0.99 multiplier, and caps the final hit at 40. The cap is
   not the live constraint at 156 HP with Soul Book present.
7. **Double Heart Chain**, if present, is the final handler. With Dreamcloud Crystal and an owner
   present, the current tuning leaves 99 percent on the maid
   (`dreamDoubleHeartChainShareRatio 0.99`) and the owner takes none. Without Dreamcloud Crystal,
   if the owner is within 32 blocks, the maid and owner each take 80 percent
   (`doubleHeartChainShareRatio 0.8`), with the owner actually damaged. It is not in the observed
   kit.

For a Normal Warden melee hit on a max-favor maid wearing Dreamcloud Crystal, assuming no Hairpin
and no Double Heart Chain: 30 raw, armor 20 and toughness 10 gives 14.0. Flow Core cuts 2 percent
to 13.72, Dreamcloud Crystal's fractional Resistance cuts 1 percent to 13.58, and its 0.99
multiplier takes the hit to about **13.45 HP**. Soul Book's 31.2 HP cap does not apply because
13.45 is below it, and the 40-damage cap does not either. At 156 HP the maid can absorb about 11
such hits before the Warden's own damage ends her.

Had the hit been on Hard, 45 raw becomes 27.0 after armor, then about 25.9 after Flow and Dream.
It is still below the 31.2 Soul Book cap; the cap only becomes meaningful above 31.2 post-armor
damage.

The fixed sustain is now small: Flow Core heals about 0.016 HP every 30 ticks, Dreamcloud Crystal
heals 0.25 HP every 50 ticks in the Overworld (0.1 HP/s), and Bleeding Heart returns 1 percent of
damage dealt. TLM's own 0.05 HP per second, food, canteens, potions and the Ultramarine Orb
Elixir's death save remain. A Normal Warden's sonic boom is 10 damage and bypasses armor, but
Magic Protect cancels it for one durability. Slowness from Impeding, full knockback immunity from
Rock Crystal and Darkness immunity from Dreamcloud Crystal add control and defense without
changing those numbers.

### What the layered defense does not cover

- Dreamcloud Crystal does not include `sonic_boom` or indirect magic in its own immunity list.
  Magic Protect does, so the cancellation depends on that bauble being equipped and having
  durability.
- Soul Book's 20 percent cap does not reduce a hit already below 20.8 (104 HP) or 31.2 (156 HP with
  Dreamcloud Crystal), and the 10-tick window does not help against a slower attacker. It is the
  high-hit cases above that floor where the cap becomes the main layer.
- True damage ignores these health-write reductions. TLM Spell's own true damage rejects maids as
  targets, and the Warden has no true-damage attack to use against her. Another mod's true damage or
  a non-maid bypass path would not be covered by this analysis.
- A hard protection bauble only cancels its matching tag. It does not reduce the other damage types.
- Hairpin's owner sample can remove at most 5 percent of ordinary damage in this tuning: the
  mitigation cap is 0.05, so the maid takes at least 95 percent of the raw amount before her own
  armor. Its negative-effect removal, blocking at favor 3 and beneficial-effect extension still
  work.

## The observed Warden kill

This section is the 15 December 2026 log from 1.4.5, before Maid Overhaul's combat scaling and
defensive retune. It is kept as the historical baseline; the numbers below are **not** current
damage. The log records a level 3 Danmaku maid fighting a 500 HP Warden.
Her relevant offensive stack was a Multishot Gohei with Quick Charge 3, Chaos Book and Dreamcloud
Crystal. The offhand shield is not used by the Danmaku task.

With all three Multishot projectiles hitting, one volley is:

- **45 regular damage** from 3 projectiles times 5 Chaos split pieces times 3.0.
- **30 Chaos true damage** from 3 projectiles times 10 Warden true damage.
- **6.6 Dream true damage** from 3 projectiles times the 2.2 hit added by Dreamcloud Crystal.
- **81.6 total damage** per volley.

The logged true-damage requests are 36.6 per volley, which is 30 from Chaos plus 6.6 from Dream.
The Warden's health drops by 45 regular damage between true logs, matching the three times five
split hits. The true-damage log runs from 30.566 to 36.076, **5.51 seconds**, with six 36.6
applications. Successive volleys are about 1.1 seconds apart, which makes 81.6 damage per volley
about **74 DPS** steady state. After the last logged true hit the Warden is at 9.36 HP and the next
ordinary hit finishes it. This is the observed stack's output, not a projection from item tooltips.

The isolated log entry of 1.041 true damage is consistent with Silver Cercis Crown reflecting a
small health drop at 1.6 times, but the log does not show the incoming hit separately, so that
source is not confirmed.

### How much comes from the two main baubles

The same Multishot Gohei without Chaos Book and Dreamcloud Crystal is only 3 times 2.2, **6.6 per
volley**. The table separates the contributions:

| Stack on a three-projectile volley | Regular damage | True damage | Total |
| --- | --- | --- | --- |
| Neither | 6.6 | 0 | 6.6 |
| Chaos Book only | 45.0 | 15.0 | 60.0 |
| Dreamcloud Crystal only | 6.6 | 6.6 | 13.2 |
| Both | 45.0 | 36.6 | 81.6 |

Chaos Book raises each weak projectile to a 15-damage floor and adds a separate 5.0 true hit, doubled
by Dream. Dreamcloud Crystal adds a true hit equal to the projectile and doubles the Chaos true
portion. The pair is synergistic with Multishot because each of the three projectiles gets the full
floor and the full true payload. That synergy, not the favor table, is the damage outlier in the
Warden kill.

The 1.4.5 observation predates the 1.5.8 retune: the sustain that let the defense survive without
the Hairpin (Flow Core, Dream regeneration and Bleeding Heart) is now reduced to small nonzero
values, and the Hairpin owner sample can remove at most 5 percent of a hit.

## Tools and gear a maid can actually use

- **Weapons:** any vanilla or modded item accepted by TLM's melee task. The gohei is the special
  Danmaku weapon; swords, axes, tridents and other weapons work through normal melee. TLM's
  projectile weapon tasks use normal bows and crossbows where a task accepts them.
- **Armor and shields:** any armor and shield in the normal equipment slots. The sample maid has
  netherite boots and leggings, a diamond chestplate and helmet, all with Mending and Unbreaking,
  and a diamond shield in the offhand. Her armor gives 20 armor and 10 toughness; the configured
  equipment modifiers add that at runtime, while the saved base attribute is 0. An offhand shield
  is auto-raised against projectile hits; it does not stop the Warden's sonic boom, which Magic
  Protect handles.
- **Baubles:** only the TLM bauble handler, with 10, 20 or 30 useable slots by favor. There is no
  Curios inventory. The observed 30-slot build uses 29 of its slots: 18 TLM Spell baubles and 11
  base TLM baubles.
- **Protection baubles:** their effects are damage-triggered, not permanent immunity. They can be
  enchanted with Mending and Unbreaking; `setNoRepair` on some items only blocks anvil combining.
- **Backpack:** 36 slots at the top size, used for carrying supplies, not combat stats. It is also
  why the Ender Pocket's remote access is useful.
- **Enchantments:** normal anvil and enchanting behavior applies where the item supports it. TLM's
  Gohei supports Multishot, Quick Charge, Speedy, Impeding, Ender's Ender, Mending and Unbreaking as
  listed above. Power, Punch, Flame and Infinity are not Danmaku enchantments.
- **Spell books and scrolls:** none can be cast here because no spell provider is loaded.
  Iron's Spellbooks, Goety, Ars Nouveau, Psi, Useful Magic and SlashBlade are not installed. The
  Youkai's Feasts cooking mod is not Youkai's Homecoming, so its cooking effects do not enable spell
  providers either.

## Where these values come from

The values were read from the installed TLM 1.5.4, Vanilla Companion 1.1.0, TLM Spell 1.9.2 and
Maid Overhaul 0.1.0 jars and the server configs, not from tooltips alone. The observed kit and the
Warden kill log are from the 15 December 2026 snapshot of 1.4.5 and are historical. The tooltip
omissions and differences called out above are: Dreamcloud Crystal's +100 percent attack speed,
its silent target-acquisition guard, the current Dream and Hairpin overrides in Maid Overhaul's
config, and the 1.9.2 recipe gaps. The two pages that cover the remaining systems are [[Maid Upgrades]] for
acquisition and [[Touhou Little Maid: Spell]] for the add-on catalog. The general player combat
rules, including shields, parry windows and stamina, are in [[Combat]].

## Related

- [[Touhou Little Maid]] for the base mod, favor and the ten-level table.
- [[Maid Upgrades]] for recipes, altar power and what is craftable here.
- [[Touhou Little Maid: Spell]] for the add-on's items, boss content and provider gating.
- [[Combat]] for the player's own combat rules.
