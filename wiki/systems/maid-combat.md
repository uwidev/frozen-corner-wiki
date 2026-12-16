# Maid Combat

This is the live 1.4.5 reference for what a maid can do in a fight. Production is not running the
maid overhaul: favor stops at level 3, the attack stat is 1.0 at every level, and almost all of the
damage growth in the observed Warden kill comes from two TLM Spell baubles. The stat sheet looks
weak while the effective numbers are not.

All values below are for the server's Normal difficulty. HP means health points; 2 HP is one heart.
"Stock" means the unmodified mod default when the server and add-ons have not overridden it.

> **Scope.** This page covers TLM 1.5.4, Vanilla Companion 1.1.0 and TLM Spell 1.9.2 as installed
> in pack 1.4.5. The ten-level favor table, stances, Defend task, family and HUD in
> [[Touhou Little Maid]] are the undeployed overhaul and do not run here.

## What changes a maid's numbers

| Component | Installed build | What it changes |
| --- | --- | --- |
| Touhou Little Maid | 1.5.4 | Melee, Danmaku, favor thresholds, bauble slots, tasks, altar |
| Touhou Little Maid: Vanilla Companion | 1.1.0 | Health and attack by favor, attack reach, Danmaku charge time |
| Touhou Little Maid: Spell | 1.9.2 | Two tasks, 23 bauble bindings, boss content |
| Touhou Maid: Affection | 1.7.5.3 | Player rescue only, not a maid heal or revive |

Iron's Spellbooks and Curios are not installed. TLM Spell spell providers are inactive. That
matters for the combat conclusion: passive baubles such as Dreamcloud Crystal, Chaos Book, Soul
Book, Flow Core and Magic Protect still work, while the spell system around them does not. The
Spell add-on's own article is [[Touhou Little Maid: Spell]]; the recipes are in [[Maid Upgrades]].

> **Baseline conclusion.** Production's stat sheet is already below stock TLM: top health is 40
> against 80, base attack is 1.0 against 6.0, and favor buys no reach. The Warden outlier still
> appears because Chaos Book and Dreamcloud Crystal turn one 2.2-damage projectile into 15 regular
> plus 12.2 true damage, and Multishot triples that to 81.6 per volley. Spell casting, the Defend
> task and the ten-level table are not part of the kill. Hairpin is an extra layer in the observed
> kit, but the damage and the fixed sustain do not depend on it.

## Favor and the stat sheet

Favor thresholds are unchanged from stock: **0, 64, 192 and 384**, giving levels 0 to 3. Level 3 is
the maximum. Production uses the Vanilla Companion values, not the stock TLM table.

| Favor points | Level | Max health (live) | Base attack damage (live) | Bauble slots |
| --- | --- | --- | --- | --- |
| 0 to 63 | 0 | 20 | 1.0 | 10 |
| 64 to 191 | 1 | 26 | 1.0 | 10 |
| 192 to 383 | 2 | 32 | 1.0 | 20 |
| 384 and up | 3 | 40 | 1.0 | 30 |

The combat additions that are easy to miss:

- **Base attack speed is 4.0** at every level. It is not increased by favor.
- **Attack damage is 1.0 at every level** in production. Stock TLM would be 2.0, 3.0, 4.0 and 6.0
  and would give 0, 1, 3 and 5 blocks of extra attack reach by level. Vanilla Companion removes
  both the attack growth and the reach bonus.
- **Max health** is 20, 26, 32 and 40, compared with stock TLM's 20, 30, 40 and 80. Vanilla
  Companion halves maximum health relative to stock at the top level.
- **The bauble handler always has 30 slots**, but the container locks the second row below favor 2
  and the third row below favor 3. Ten slots is the working limit until 192 favor, and 20 until 384.
- **Dreamcloud Crystal raises max health by 50 percent** through an attribute modifier. At favor 3
  that turns 40 HP into **60 HP**. At lower favor it scales with the current base.
- **The maid has a 36-slot backpack**, not additional combat slots. Curios is absent, so the
  Dreamcloud Crystal's Curios slot bonus and the separate Curios accessory inventory do nothing.

## Melee attacks

The `Attack` task uses TLM's melee behavior. The cooldown between swings is `20 / attack speed`
ticks, rounded down by the game's timer. The swing always applies the full weapon hit; a maid never
receives the player's attack-strength penalty for swinging early. Weapon attack damage and attack
speed modifiers apply, and the weapon's enchantments apply normally.

| Weapon | Hit damage | Attack speed | Swing interval | Raw DPS |
| --- | --- | --- | --- | --- |
| Unarmed | 1.0 | 4.0 | 5 ticks | 4.0 |
| Hakurei or Sanae Gohei | 5.0 | 2.0 | 10 ticks | 10.0 |
| Netherite sword | 8.0 | 1.6 | 12 ticks | 13.3 |
| Netherite axe | 10.0 | 0.8 | 25 ticks | 8.0 |

The Gohei adds 4 damage and removes 2 attack speed. Both Gohei variants have the same 5.0 damage at
2.0 attack speed. Sharpness and other weapon enchantments raise the hit normally. The numbers in
the table exclude armor, enchantment protection and all baubles.

The swing intervals are what the task schedules, not always what lands. Vanilla ignores an equal
hit while the target's invulnerable time is above 10, so a Dreamcloud Crystal sword's 6-tick swings
still land at the ordinary 12-tick pace on their own. Chaos Book clears the timer; the Chaos Book
section below works through what that changes.

Attack reach is `ENTITY_INTERACTION_RANGE` plus the favor reach bonus. The base is **2.0 blocks**,
and production adds **0** at all levels, so a maid's melee check requires the target to be under
2.0 blocks away. Stock TLM would add up to 5 blocks. A maid on a broom does not use ranged attacks;
that is a travel mode, not a combat upgrade.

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

Per-projectile damage is the **base attack damage** times the pattern multiplier. It is not the
weapon's added damage and not the maid's total attack-damage attribute. On production the base value
is 1.0, so the actual per-projectile values are:

| Pattern | Multiplier | Damage per projectile |
| --- | --- | --- |
| Single target, no Multishot | 1.0 | 2.0 |
| Single target, Multishot | 1.2 | 2.2 |
| 8-shot fan | 1.2 | 2.2 |
| 32-shot fan | 1.5 | 2.5 |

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

TLM Spell adds two tasks but none of the spell providers on production. Their tooltip asks for a
spell book, and `hasSpellBook` returns true anyway, so the tasks can be selected without one. What
they then do is very different.

- **Spell Combat** runs a melee fallback. Every **8 ticks** (0.4 seconds) it zeroes the target's
  invulnerable time, attempts to cast a spell, and does nothing if there is no provider. If the
  target is within `meleeRange + 1`, which is **3.5 blocks**, it calls the normal maid melee attack.
  This ignores weapon attack speed and the normal attack cooldown. With a netherite sword at 8
  damage per hit that is 20 raw DPS before enchantments, Chaos Book or Dreamcloud Crystal.
- **Ranged Spell** has no physical fallback. Every 5 ticks it zeroes the target's invulnerable time
  and attempts a cast. There is no spell to cast, so it never deals damage on production.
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
of `max(original / 5, 3.0)` each. It zeroes the target's invulnerable time before each piece and
again when the split finishes. The total direct damage is therefore `max(original, 15.0)`, so any
hit below 15 is raised to 15 and any larger hit keeps its value, split five ways. Against a
2.2-damage Danmaku projectile, five 3.0 hits are 15 regular damage.

The final reset matters beyond the split. The target begins the maid's next swing with
`invulnerableTime` at 0, so the melee task's full attack rate reaches it. Without Chaos Book,
vanilla ignores an equal hit while that timer is above 10: a Dreamcloud Crystal sword's 6-tick
swings are wasted at 6-tick spacing and land only at the ordinary 12-tick pace. With Chaos Book
equipped they all land. Compare a netherite sword at favor 3: Chaos Book without Dreamcloud
Crystal gives its 12-tick task cooldown about 1.67 landed hits per second; adding Dreamcloud
Crystal doubles attack speed from 1.6 to 3.2, shortens the schedule to 6 ticks, and the 6-tick
swings now land, about 3.33 hits per second. The reset is per original hit, not per split piece.
Danmaku is unaffected because its charge and shoot intervals never read attack speed.

Each original hit also queues true damage of `max(5.0, 1 percent of target max health)` times **2**
when Dreamcloud Crystal is equipped, or times 1 without it. A 500 HP Warden takes
`max(5, 5) * 2 = 10` Chaos true damage per projectile. This true portion is queued once per original
hit, not once per split piece. The split pieces use `InfoDamageSource` and are not themselves split
again or allowed to trigger the hurt-head true-damage handlers.

The head handlers only run for the original hit. That is why a three-projectile volley produces
three Chaos true requests and not fifteen.

### Dreamcloud Crystal

At max favor, with 40 base health, Dreamcloud Crystal adds +50 percent max health, to 60 HP, and
+100 percent attack speed. The attack speed applies to the melee cooldown only, never to Danmaku
charge. The tooltip lists most of the effects but not the attack-speed bonus. The doubled rate is
not extra hits by itself: vanilla ignores an equal hit while the target's invulnerable time is
above 10, so a 6-tick sword schedule lands at the ordinary 12-tick pace unless something clears
the timer. Chaos Book does that on every hit, which is why the two baubles are paired for fast
melee; the reset is described under Chaos Book above.

On ordinary damage it applies `min(amount * 0.7, 40)` as the final multiplier and absolute cap. It
is the last health handler before Double Heart Chain, if that is present. It blocks all
non-beneficial effects and immunizes the wearer to fire, drowning, explosion, direct vanilla magic
and lava. The sonic boom is neither direct magic nor one of those types, so it is not in this
immune list.

It also has these combat-relevant effects:

- **Extra true damage**: each original hit queues true damage equal to the hit amount, adjusted for
  target invulnerability frames. This adds 2.2 true to a 2.2-projectile hit. It is not multiplied by
  Chaos Book's split count and does not recurse during queued true damage.
- **Splash**: enemies within 5 blocks of the primary target take 10 percent of the true-damage bonus
  as true damage. Players and maids are excluded. The observed fight had no other valid targets in
  range, so the Warden took no splash damage.
- **Aura**: other maids within 20 blocks get +50 percent attack damage and one third spell cooldown.
  The wearer is excluded. The attack-damage modifier is a normal attribute modifier, so it boosts
  melee weapon damage but not the base attack value Danmaku reads.
- **Repair**: repairs 1 durability per second on the wearer's items, including armor, weapons,
  shields and baubles.
- **Random buffs**: every 600 ticks, 30 seconds, gives two distinct beneficial effects at amplifier
  1 to 9, which is level 2 to 10, for 600 to 1200 ticks, 30 to 60 seconds. The production whitelist
  uses `regex:` patterns for vanilla and several installed mods; the blacklist excludes invisibility
  and listed modded effects. A high-level Resistance roll is possible.
- **Dimension buffs**: every 20 ticks, in the Overworld the wearer gets Saturation II, Resistance II
  and Regeneration II for 300 ticks. In the Nether it gets Strength III, Speed III and Haste III. In
  the End it gets Night Vision IV, Resistance IV and Strength IV.
- **Revival**: on death, the chance is `max(0, 1 - 0.1 * n)` where `n` is successful revives in the
  last 2400 ticks (120 seconds). It restores full health and gives 300 ticks, 15 seconds, of
  invulnerability. The item is not consumed. The first revive is 100 percent, the tenth 10 percent
  and the eleventh 0 percent. The crystal remembers up to ten timestamps.
- **Aggro guard**: a mob is prevented from acquiring the maid as a target unless it is a boss in the
  boss entity tag that the maid has hit within the last 6000 ticks. Non-boss mobs already targeting
  her may keep their current target until the next target change.
- **Owner interactions**: the aura affects other maids, not the owner. The wearer repairs her own
  items. The revive and the true-damage add are on the wearer, not nearby maids.

The 40-damage cap and the 0.7 multiplier are applied after armor and Resistance. Against a 60 HP
maid the Soul Book cap of 12 is much tighter than the Dream cap.

### Silver Cercis Crown

Silver Cercis watches the requested health decrease before Soul Book, Flow Core or Dreamcloud
Crystal process it. The target is the maid's last attacker, or her current target if the last
attacker is not combat-alive. It deals true damage equal to **0.8 times the requested health drop**,
and **1.6 times** that drop when Dreamcloud Crystal is equipped.

With Dreamcloud Crystal it triggers on every hit. Without it, it needs 3 hits or more than 5 ticks
since the last trigger. It can reflect even though the maid loses no health. Against a Normal
Warden melee hit after armor and Resistance, the requested drop is 8.4, so the Dream version queues
**13.44 true damage** to the Warden. A protection bauble that cancels the hit outright prevents this
health-write path. Soul Book cancels later, inside the health write after Silver has already seen
the requested drop, so Silver still fires on a Soul Book-blocked hit.

### Bleeding Heart

On each damage event where the maid is the source, Bleeding Heart heals the owner, if she has one
in the same dimension, and the maid by **10 percent of the post-mitigation damage**. It fires on
each Chaos Book split piece. A three-projectile volley against the Warden produces 15 pieces of
3.0, so it heals each of them **4.5 HP per volley**. True damage does not fire a damage event, so
Dreamcloud Crystal's true bonus and Chaos Book's true portion do not heal. The heal is not limited
by distance to the owner.

### Ember Blood Ring

On outgoing damage, before the hit is resolved, it computes
`percent = clamp(1 - current health / max health, 0, 0.5)` and multiplies the hit by
`1 + percent`. It is +0 percent at full health and +50 percent at half health or below. The code
uses missing health only; the tooltip's "below or above" wording does not describe a second branch.
It skips the Chaos Book split events (`chaos_book` and `chaos_book2`) so those five pieces do not
multiply again.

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
  to reduce on production.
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
`UndyingTotemBauble` and is consumed on use. Dreamcloud Crystal's revive is another, non-consumed
layer.

### The health-write pipeline

For a normal hit that is not canceled by a hard protection, the layers apply in this order. The
order matters because some effects see the requested health drop and some see the final one.

1. **Hairpin owner sampling**, if equipped. The hit is replayed through the owner's defenses and the
   owner's resulting health loss replaces the incoming amount before the maid's own armor and other
   reductions. The owner does not lose that health and their armor takes no durability damage. The
   owner must be in the same dimension; there is no distance check. If the owner's hurt produces no
   health decrease, for example a creative or spectator owner, or a fully absorbed hit, the captured
   amount is 0 and the maid takes 0.
2. **Maid armor, Resistance and enchantment protection.** These are the vanilla formulas. The sample
   maid has armor 20 and toughness 10, with no Protection enchantments.
3. **Silver Cercis Crown** looks at the requested drop and queues its retaliation, with the Dream
   multiplier if applicable. This happens before the next two steps.
4. **Soul Book** caps the hit at 20 percent of max health and cancels a hit entirely if it arrives
   within 10 ticks of the last allowed one. It sets the allowed-hit timestamp only for a hit it lets
   through. At 60 HP the cap is 12. The 10-tick window is 0.5 seconds; a Normal Warden's melee
   interval is longer, so that window rarely binds in this fight.
5. **Flow Core** multiplies by `1 - 0.15 * favor level`, and heals `max health * 0.025 * favor level`
   every 10 ticks. At favor 3 the damage multiplier is 0.55 and the heal is 4.5 HP every 0.5 seconds,
   or 9 HP per second.
6. **Dreamcloud Crystal** multiplies by 0.7 and caps the final hit at 40. The cap is not the live
   constraint at 60 HP with Soul Book present.
7. **Double Heart Chain**, if present, is the final handler. With Dreamcloud Crystal it always halves
   the damage and does not involve the owner. Without Dreamcloud Crystal, if the owner is within 32
   blocks, the maid and owner each take 50 percent, with the owner actually damaged. It is not in the
   observed kit.

For a Normal Warden melee hit on the observed maid, assuming no Hairpin and no Double Heart Chain:
30 raw, armor 20 and toughness 10 gives 14.0, Resistance II (40 percent) gives 8.4, Flow Core gives
4.62, and Dreamcloud Crystal gives **3.234 HP**. Soul Book's 12 HP cap does not apply because 8.4
is already below it. Her 60 HP can absorb about 18 such hits before healing.

Had the hit been on Hard, 45 raw becomes 27.0 after armor, 16.2 after Resistance II, is clamped to
12 by Soul Book, then becomes 6.6 after Flow and 4.62 after Dream. The Soul Book cap is meaningful
above 16.2 post-armor and Resistance damage; it is not what drove the Normal result.

The healing on top of that is larger than the damage the Warden can land. Flow Core gives 9 HP per
second and Regeneration II gives about 0.8 HP per second. A full three-projectile Chaos volley
heals 4.5 HP via Bleeding Heart, about 4.1 HP per second at a 1.1-second volley. That is roughly
13.9 HP per second of fixed sustain before random buffs, in addition to a 3.234 HP cost per melee
hit. A Normal Warden's sonic boom is 10 damage and bypasses armor, but Magic Protect cancels it for one
durability. Slowness from Impeding, full knockback immunity from Rock Crystal and Darkness immunity
from Dreamcloud Crystal add control and defense without changing those numbers.

### What the layered defense does not cover

- Dreamcloud Crystal does not include `sonic_boom` or indirect magic in its own immunity list.
  Magic Protect does, so the cancellation depends on that bauble being equipped and having
  durability.
- Soul Book's 20 percent cap does not reduce a hit already below 12 on this build, and the 10-tick
  window does not help against a slower attacker. It is the 40 HP and above high-hit cases where the
  cap becomes the main layer.
- True damage ignores these health-write reductions. TLM Spell's own true damage rejects maids as
  targets, and the Warden has no true-damage attack to use against her. Another mod's true damage or
  a non-maid bypass path would not be covered by this analysis.
- A hard protection bauble only cancels its matching tag. It does not reduce the other damage types.
- Hairpin zeros ordinary damage when the owner's sample produces no health decrease. That is a
  strong defensive state, but it requires the Hairpin and a suitable owner state; it is not the
  reason the normal-stat layers are strong.

## The observed Warden kill

The production log from 15 December 2026 records a level 3 Danmaku maid fighting a 500 HP Warden.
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

The defense does not need Hairpin to work. Without any Hairpin or owner sampling, the same maid
takes 3.234 HP per Normal Warden melee hit and heals far more than that per second. The observed
kill's 74 DPS and near-total mitigation both survive the removal of Hairpin. The item is an
additional layer, and an unusually strong one, but it is not the sole cause of either number.

## Tools and gear a maid can actually use

- **Weapons:** any vanilla or modded item accepted by TLM's melee task. The gohei is the special
  Danmaku weapon; swords, axes, tridents and other weapons work through normal melee. TLM's
  projectile weapon tasks use normal bows and crossbows where a task accepts them.
- **Armor and shields:** any armor and shield in the normal equipment slots. The sample maid has
  netherite boots and leggings, a diamond chestplate and helmet, all with Mending and Unbreaking,
  and a diamond shield in the offhand. Her armor gives 20 armor and 10 toughness; the configured
  equipment modifiers add that at runtime, while the saved base attribute is 0.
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
- **Spell books and scrolls:** none can be cast on production because no spell provider is loaded.
  Iron's Spellbooks, Goety, Ars Nouveau, Psi, Useful Magic and SlashBlade are not installed. The
  Youkai's Feasts cooking mod is not Youkai's Homecoming, so its cooking effects do not enable spell
  providers either.

## Where these values come from

The live values were read from the installed TLM 1.5.4, Vanilla Companion 1.1.0 and TLM Spell 1.9.2
jars and the production configs, not from tooltips alone. The observed kit and the Warden kill log
are from the 15 December 2026 snapshot of the live server. The tooltip omissions and differences
called out above are: Dreamcloud Crystal's +100 percent attack speed, its silent target-acquisition
guard, Hairpin's owner-health sampling with no owner damage, and the 1.9.2 recipe gaps. The stock
comparison uses the same TLM 1.5.4 favor methods before Vanilla Companion's mixin. The two pages
that cover the remaining systems are [[Maid Upgrades]] for acquisition and [[Touhou Little Maid:
Spell]] for the add-on catalog. The general player combat rules, including shields, parry windows
and stamina, are in [[Combat]].

## Related

- [[Touhou Little Maid]] for the base mod and the undeployed overhaul preview.
- [[Maid Upgrades]] for recipes, altar power and what is craftable on production.
- [[Touhou Little Maid: Spell]] for the add-on's items, boss content and provider gating.
- [[Combat]] for the player's own combat rules.
