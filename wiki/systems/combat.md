# Combat

Combat is **Better Combat** plus **Shield Expansion**, with a stamina budget layered on top. The
damage numbers are vanilla; what changed is how you swing and how you block.

Upstream documentation for Better Combat is thin: its wiki is effectively two pages, and neither
covers the swing model. So this page is the reference for how combat behaves here, rather than a
pointer to someone else's. See [[Mods Reference]] for the full honesty table on
which mods have documentation worth reading.

## How swinging feels

- **Attacks sweep in an arc**, not a single ray. You can hit several mobs at once with one swing.
- **Reach depends on the weapon.** A sword has longer reach than an axe. Spears are longer still.
- **There is a windup.** Attacks are not instant, and the timing differs per weapon type.
- **Attacking slows you slightly** while the swing is in progress.
- **You can dual wield.** Two one-handed weapons give you an offhand attack.

That last one is why your offhand sometimes swings when you did not ask it to.

## Blocking

Shields are not passive. **Shield Expansion** turns them into timed parries:

- **Raise just before the hit lands** and you parry: no damage, and the attacker is staggered.
- Holding the shield up early is much weaker than a timed raise.
- A raised shield can **bounce projectiles** back.
- Some shields can **shove** on a parry.

Seraph shields come in tiers, and the tier decides how forgiving the parry window is. Using a plain
vanilla shield is a real downgrade here.

## Axes and modded weapons

**Axes Are Weapons** means an axe is a viable main weapon with its own attributes, not a tool you
swing in desperation. Modded weapons carry their own reach, speed and damage. Legendary weapons from
Mowzie's Mobs are genuinely stronger, and genuinely break: they have durability and are not unbreakable.

## Mobs that fight back

Mob AI Tweaks gives ordinary mobs new moves. Its pillagers and Plunderers can use boats here:
Boat Guard is a temporary server-only fix for the mod's paddle recursion, so the mob-boat setting
is on without editing the stock jar.

## The stamina interaction

This is the part that ties combat together. Every swing costs stamina, and recovery is paused for
1.25 seconds after a swing.

- You get about **seven swings** per bar.
- **Burst, then wait.** Standing still after the fight refills twice as fast.
- Running the bar dry is a 2 second penalty with slower attacks, which is worse than pausing.
- Drifting in and out of attacks suits this system better than one long trade.

Full numbers are in [[Stamina]].

## Practical advice

- **Bring a shield you trust.** Timed parries are worth far more than armour.
- **Fight in daylight where you can.** Cold nights cost you the slow effect, which costs you the
  escape.
- **Bring food, not just gear.** Attack speed and stagger immunity fall off when your hunger crashes.
  Sit down to eat if the fight allows it.
- **The wilds have teeth.** Monsters and dungeon enemies are harder than vanilla. Do not go into a
  dungeon with yesterday's kit.
- **Know your exit**, and remember that a dungeon without a waystone is a long walk home.

## Read more upstream

**Mod pages:** [Better Combat](https://github.com/ZsoltMolnarrr/BetterCombat/wiki) and
[Shield Expansion](https://github.com/infernalstudios/Shield-Expansion). Both are thin, which is why
the explanation above is ours rather than a link.

## Related

- Starting a gear path: [[Combat and Gear]]
- [[Stamina]]
- [[Death]] for what dying in a fight costs
- [[Hazards]] for what is actually out there
