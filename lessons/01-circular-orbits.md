# Lesson 1 – Why things stay in orbit

**An orbit is falling sideways fast enough to keep missing the ground.**

Gravity pulls with acceleration `g = mu / r²` towards the centre (`mu = G·M`, `r` from
the centre, not from the surface). To fly in a circle you need a centripetal
acceleration `v² / r`. Set them equal:

```
v² / r = mu / r²      →      v = sqrt(mu / r)
```

The time for one circle is the circumference divided by the speed, which gives
Kepler's third law:

```
T = 2π · sqrt(r³ / mu)
```

## Kerbin numbers

| | Value |
|---|---|
| mu | 3.5316 × 10¹² m³/s² |
| radius | 600 km |
| surface gravity `mu/R²` | 9.81 m/s² (like Earth, on a planet 1/10 the size) |
| 80 km orbit: `r` | 680 km |
| 80 km orbit: speed | **2,279 m/s** |
| 80 km orbit: period | **31.2 minutes** |
| Kerbin around Kerbol | 426 Kerbin days = one year |

Most of the 3,400 m/s it takes to reach orbit is this sideways speed. Only a small
part is the climb. That is why a rocket turns east soon after launch (the gravity turn).

## Try it in KSP

1. In an 80 km orbit, open the orbit info in map view: the speed shows about 2,279 m/s.
2. Run `python -m orbitschool.lab` (read only, never steers): it compares the game's
   speed with `sqrt(mu/r)`.
3. Higher orbits are **slower**: at 250 km you fly about 2,038 m/s. Try `circular_speed`.

## Check with Python

```python
from orbitschool import physics as p
k = p.BODIES["Kerbin"]
p.circular_speed(k.mu, k.radius + 80_000)          # 2278.9
p.orbital_period(k.mu, k.radius + 80_000) / 60     # 31.2 minutes
```

**Exercise:** At what altitude is a Kerbin orbit exactly 6 hours long (one Kerbin
day)? That is the stationary orbit. Hint: solve `T = 2π sqrt(r³/mu)` for `r`.
Answer: about 2,869 km altitude.
