# Stamina

Stamina is a **combat** budget, not a movement tax. That is the single most important thing to know,
because it is not how the mod behaves by default.

## What costs stamina

| Action | Cost |
| --- | --- |
| Swinging a weapon | A chunk of the bar, hit or miss |
| Using a shield | A small amount |
| Sprinting, jumping, swimming, climbing, mining | **Free** |

You can run, jump, swim and mine all day. You cannot swing forever.

## The numbers that matter

- The bar is **100 points**.
- A weapon swing costs **15**, so a full bar is about **seven swings**.
- Recovery is paused for **1.25 seconds** after any spend. This is deliberate: it keeps a burst a
  burst instead of letting the bar trickle back between swings.
- After that pause it refills at **20 per second** while moving, and **40 per second** standing still.
- Running the bar dry pins it for **2 seconds**, with slowed movement and attacks and no sprinting.

## How to fight with it

- **Burst, then reposition.** Seven swings is a fight's worth. Do your damage, then spend the refill
  time moving rather than mashing.
- **Stand still to refill twice as fast.** If the fight is over, stop walking and the bar comes back
  quickly. This is the counter-intuitive one.
- **Do not drain the bar on purpose.** The 2 second exhausted state is longer than the pause, and it
  costs you movement exactly when you need it.
- **Sprinting is limited by hunger, not stamina.** Sprinting stops at three icons or below, so a low
  food bar stops your escape first.

## Tirelessness

The **Tirelessness** potion does not make you immune to stamina costs here. That is a change from
the mod's default.

Instead it:

- Doubles recovery, to **2.5 times** the normal rate (50 per second moving, 100 standing).
- Shortens the pause after a swing from 1.25 seconds to **0.75 seconds**.
- Shows a small golden particle aura while it runs.

It is a real buff, and it does not let you swing forever. Use it as a recovery accelerant, not a
free-combat button.

Note that the potion is transient: logging out, dying or the server stopping drops whatever is left
of it.

## Where this comes from

The bar and the costs are **Stamina For Tweakers**, with a small server-side companion mod that
rewrites the Tirelessness potion. The tuning specifics are not player-facing; if a number here ever
disagrees with what you feel in game, the page is wrong and staff can fix it.

Combat itself, including why your reach feels different, is in [[Combat]].

## Read more upstream

**Upstream:** [Stamina For Tweakers](https://modrinth.com/mod/stamina-for-tweakers) lists every
feature and config key, but does not explain how the bar plays. The pool size, the swing cost, the gate
and the Tirelessness rewrite are this server's.
