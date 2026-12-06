# Lesson 4 – Escape, hyperbolas and the Oberth effect

**Above escape speed the ellipse breaks open into a hyperbola, and you never come back.**

To leave a planet for good, the kinetic energy must at least fill the "gravity well":

```
v_escape = sqrt(2 · mu / r) = sqrt(2) · v_circular
```

What is left far away is the **hyperbolic excess speed**:

```
v_inf = sqrt(v² − v_escape²)
```

## A real mistake (06.12.2026)

The first Minmusmeise flight planned a 959 m/s transfer burn from a 112 km orbit.
From there **escape needs only 923 m/s**, and a Minmus transfer about 900 m/s.
The burn sent the craft out of Kerbin's sphere of influence. Minmus is only
25 m/s from "goodbye", so the autopilot now refuses any course that is not a
closed orbit.

## The Oberth effect

A burn gives more energy where you are already fast: kinetic energy grows with `v²`,
so the same `dv` adds more energy at high speed. Deep in the gravity well, at
periapsis, you are fastest.

| 500 m/s burn on an escape trajectory, made … | v_inf afterwards |
|---|---|
| at 80 km above Kerbin | **1,864 m/s** |
| at 10,000 km above Kerbin | 1,032 m/s |

That is why interplanetary burns happen in **low** orbit: Duna needs `v_inf` = 918 m/s.
From 80 km it costs only **1,072 m/s**, not 918 + 950.

```python
from orbitschool import physics as p
k = p.BODIES["Kerbin"]
p.burn_from_circular(k.mu, k.radius + 80_000, 918)    # 1072
```

**Exercise:** In KSP, put a node in LKO and add prograde until the orbit line leaves the
screen ("Escape"). Compare the delta-v with `escape_speed − circular_speed`.
