# Lesson 2 – Ellipses and the Hohmann transfer

**Burning prograde does not make you go up. It raises the other side of the orbit.**

Orbits are ellipses with the planet at one focus. The lowest point is the
**periapsis**, the highest the **apoapsis**. The size is given by the semi-major axis
`a = (r_pe + r_ap) / 2`. The speed anywhere follows from energy conservation, the
*vis-viva equation*:

```
v² = mu · (2/r − 1/a)
```

On a circle `a = r` and this gives `sqrt(mu/r)` again (lesson 1).

## The Hohmann transfer

To get from a low circular orbit `r1` to a high one `r2`, you need two burns:

1. **Prograde at r1:** turns the circle into an ellipse with its apoapsis at `r2`.
   `dv1 = vis_viva(r1, a) − sqrt(mu/r1)`
2. **Prograde at the apoapsis:** turns the ellipse into a circle at `r2`.

The flight takes half an ellipse period.

| From 80 km Kerbin orbit to … | dv1 | Flight time |
|---|---|---|
| the Mun (12,000 km) | **856 m/s** | 7.4 hours |
| Minmus (47,000 km) | **921 m/s** | 9.0 days |

Minmus is four times farther away but costs only 65 m/s more: far out, gravity is
weak, so the last kilometres are almost free. The flip side is lesson 4.

## Try it in KSP

1. Put a manoeuvre node in your 80 km orbit and drag **prograde**: the apoapsis on the
   *opposite* side climbs, while your own altitude stays.
2. Burn about 856 m/s with the Mun about 110° ahead of you. The Mun should then pass
   near your apoapsis.

## Check with Python

```python
from orbitschool import physics as p
k = p.BODIES["Kerbin"]
p.hohmann(k.mu, k.radius + 80_000, p.BODIES["Mun"].sma)   # (856, 229, 26685 s)
```

**Exercise:** How fast are you at the apoapsis of the Minmus transfer ellipse?
(`vis_viva(mu, 47e6, a)`: about 46 m/s. You will need this in lesson 7.)
