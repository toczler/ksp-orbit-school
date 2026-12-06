# Lesson 7 – Plane changes

**Changing direction costs as much as changing speed, so change direction where you are slow.**

To tilt an orbit by an angle `Δi` without changing the speed `v`, the velocity vector
has to swing round:

```
dv = 2 · v · sin(Δi / 2)
```

A 60° tilt costs as much as your whole orbital speed. A 90° tilt costs more than that.

## Minmus: 6° tilted

Minmus orbits 6° out of Kerbin's equator. Where do you pay for that?

| Plane change of 6° … | Speed there | Cost |
|---|---|---|
| in the 80 km orbit | 2,279 m/s | **239 m/s** |
| at the apoapsis of the transfer ellipse | 46 m/s | **4.8 m/s** |

Fifty times cheaper far out. That is why Minmusmeise flies the transfer in Kerbin's
equator plane and corrects the plane far out on the way, with a sideways ("normal")
part in the course correction.

## Polar orbits

A polar orbit over Duna (Dunamilan, for mapping) is tilted 90° against the equator.
Done in a 300 km Duna orbit, that would cost about 980 m/s. Aimed during the cruise,
weeks before arrival, it costs a few m/s: the arrival point only has to be moved
sideways a little.

```python
from orbitschool import physics as p
p.plane_change(2279, 6)    # 239
p.plane_change(46.3, 6)    # 4.8
```

**Exercise:** In KSP, drag the normal handle of a node in LKO and at the apoapsis of a
Minmus transfer. Compare how far you have to pull for the same tilt.
