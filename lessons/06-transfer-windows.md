# Lesson 6 – Transfer windows

**You do not fly to where Duna is. You fly to where Duna will be.**

A Hohmann transfer from Kerbin's orbit to Duna's takes half an ellipse around Kerbol:
**302 Kerbin days**. In that time Duna moves on by about 136°. So at departure Duna
must already be ahead of Kerbin by the **phase angle**:

```
phase = 180° − (Duna's angular speed × flight time) = 44.4°
```

For inner planets the angle is negative: Eve must be **54° behind** Kerbin.

## How often?

The constellation repeats after the **synodic period**:

```
1 / T_syn = | 1/T_Kerbin − 1/T_Duna |
```

Kerbin–Duna: **914 days**, about every 2.1 Kerbin years. A missed window means
waiting two years, which is why the Dunabussard autopilot waits on the pad with time
warp.

## Beyond Hohmann: Lambert

Real orbits are slightly elliptic and inclined, so the best departure is not exactly
at 44.4°. The Dunabussard planner solves **Lambert's problem** instead: "which orbit
connects point A at time t1 with point B at time t2?" It tries many date pairs and
takes the cheapest (a "porkchop plot").

```python
from orbitschool import physics as p
s, k, d = p.BODIES["Kerbol"], p.BODIES["Kerbin"], p.BODIES["Duna"]
p.hohmann_phase_angle(s.mu, k.sma, d.sma)      # 44.4
```

**Exercise:** Compute the phase angle and synodic period for Moho. Why are Moho
windows so frequent?
