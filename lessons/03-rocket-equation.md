# Lesson 3 – The rocket equation

**A rocket pushes itself forward by throwing its own mass backwards.**

Konstantin Tsiolkovsky's equation tells you how much speed change (delta-v) a stage
can give:

```
dv = Isp · g0 · ln(m_wet / m_dry)
```

- `Isp` is the specific impulse in seconds (the engine's fuel efficiency; Terrier 345 s
  in vacuum, Swivel 250–320 s). `Isp · g0` is the exhaust speed: 3,383 m/s for the Terrier.
- `m_wet / m_dry` is the mass ratio: full mass divided by mass without fuel.

## Why the logarithm hurts

Twice the delta-v does not need twice the fuel. It needs the mass ratio **squared**.
Every kilogram of fuel must also carry the fuel burned after it. That is why rockets
have stages: drop empty tanks and engines, and the next mass ratio starts fresh.

| Dunabussard transfer stage + lander | Value |
|---|---|
| mass full / empty | 7.61 t / 3.61 t |
| Isp (Terrier) | 345 s |
| delta-v | **2,522 m/s** |

## Thrust-to-weight and burn time

- **TWR** = thrust / (mass · g). Below 1 on the pad you do not lift off. Above about 1.3
  the climb is efficient.
- **Burn time**: the rocket gets lighter while it burns, so the exact time is
  `t = m · (1 − e^(−dv / (Isp·g0))) / flow`, a bit shorter than `m·dv/F`.
  Long burns sweep an arc of the orbit. Our autopilots start them half the burn time
  before the node.

## Try it in KSP

1. In the VAB, open the delta-v panel (bottom right) and compare it with
   `rocket_delta_v(isp, wet_t, dry_t)`.
2. Add one more fuel tank and watch how little the delta-v grows.

**Exercise:** How much fuel does a 2 t dry lander need for 2,000 m/s with a Terrier?
(`propellant_for(345, 2000, 2.0)`: 1.61 t.)
