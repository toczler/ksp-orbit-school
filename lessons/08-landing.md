# Lesson 8 – Coming down: air, parachutes and the suicide burn

**Landing means getting rid of all the orbital speed, without hitting anything.**

## Without air (Mun, Minmus)

Only the engine can brake. Falling at speed `v` with thrust acceleration `a` against
gravity `g`, you need this height to stop:

```
d = v² / (2 · (a − g))
```

Mun (g = 1.63 m/s²), 100 m/s down, engine gives 10 m/s²: **597 m**. Start the burn
later and you hit the ground; start it earlier and you waste fuel hovering. Lighting the
engine at exactly the last moment is the *suicide burn*. Our autopilots keep a margin
(2.5× the distance + 300 m) because the ground is rarely flat.

## With air (Kerbin, Duna, Eve)

Drag grows with air density and speed squared. A falling craft reaches its
**terminal velocity**, where drag equals weight:

```
v_t = sqrt(2 · m · g / (rho · Cd · A))
```

Duna's air is only about 1/15 as dense as Kerbin's. The same parachute leaves you more
than twice as fast, even though gravity is lower. Dunabussard therefore uses its
parachute **and** the engine for the last few hundred metres, and it brakes by the sink
rate, not the total speed: the air takes away most of the horizontal speed for free.

## Heat

Entering at orbital speed compresses the air in front of the craft so hard that it
glows. The shock heating grows roughly with `v³`. Coming back from Minmus
(≈ 3,200 m/s) is hotter than from LKO (2,300 m/s). A shallow entry (periapsis
30–35 km at Kerbin) spreads the heat over a longer time.

**Exercise:** Compute your lander's stopping distance on Minmus (g = 0.49 m/s²) from
50 m/s with a TWR of 2 (measured in Kerbin g). Why can you start the burn so late there?
