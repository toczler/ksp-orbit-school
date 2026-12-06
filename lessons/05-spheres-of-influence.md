# Lesson 5 – Spheres of influence (patched conics)

**KSP never lets two bodies pull at once. It switches from one to the next at a border.**

In reality, every body pulls on you all the time (the n-body problem, which has no
closed solution). KSP simplifies: around each body there is a **sphere of
influence** (SOI). Inside it, only that body counts, and your path is an exact
conic section (circle, ellipse, parabola or hyperbola). At the border KSP switches the
reference body and stitches the next conic on. That is what "patched conics" means.

The border is where the small body's pull disturbs more than the big body's.
Laplace's estimate:

```
r_SOI = a · (m_small / m_big)^(2/5)
```

| Body | Orbit radius a | SOI (formula) | SOI (KSP) |
|---|---|---|---|
| Mun | 12,000 km | 2,430 km | 2,430 km |
| Minmus | 47,000 km | 2,247 km | 2,247 km |
| Duna (around Kerbol) | 20.7 million km | 47,900 km | 47,922 km |

KSP computes its spheres of influence with exactly this formula, so the table matches.

## What it means for flying

- Each patch in map view is one conic. The planned arrival periapsis at Duna is the
  periapsis of the **next** patch.
- At a moon flyby you leave its SOI with a new direction: a gravity assist, free
  delta-v. Unplanned it is a nuisance. Dunabussard flight 3 swung past the Mun on the
  way out and left Kerbin far too fast, so the autopilots now avoid moons.

**Exercise:** Compute Ike's SOI around Duna (`a` = 3,200 km, `mu` = 1.86 × 10¹⁰) and
compare it with the Tracking Station.
