# KSP Orbit School – learn orbital mechanics with Kerbal Space Program

*Deutsch: [README.de.md](README.de.md)*

Eight short lessons on the physics of spaceflight, each with the formula, real numbers
from Kerbal Space Program, a short Python check and something to try in the game.
The examples come from autopilot missions flown in KSP:
[Munfalke 1](https://github.com/toczler/ksp-munfalke) (Mun and back) and
[Dunabussard](https://github.com/toczler/ksp-dunabussard) (Duna lander), including the
mistakes they made.

| # | Lesson | Key idea |
|---|---|---|
| 1 | [Why things stay in orbit](lessons/01-circular-orbits.md) | `v = sqrt(mu/r)`: an orbit is falling sideways |
| 2 | [Ellipses and the Hohmann transfer](lessons/02-ellipses-and-hohmann.md) | vis-viva; prograde raises the far side |
| 3 | [The rocket equation](lessons/03-rocket-equation.md) | `dv = Isp g0 ln(m_wet/m_dry)`; why stages |
| 4 | [Escape and the Oberth effect](lessons/04-escape-and-oberth.md) | burn deep in the gravity well |
| 5 | [Spheres of influence](lessons/05-spheres-of-influence.md) | patched conics, `a (m/M)^(2/5)` |
| 6 | [Transfer windows](lessons/06-transfer-windows.md) | phase angle 44° to Duna, every 914 days |
| 7 | [Plane changes](lessons/07-plane-changes.md) | `2 v sin(di/2)`: tilt where you are slow |
| 8 | [Coming down](lessons/08-landing.md) | suicide burn, terminal velocity, heat |

## Python

No game needed for the formulas (Python 3.9+, standard library only):

```bash
python -m unittest discover -s tests       # checks every number quoted in the lessons
python -c "from orbitschool import physics as p; print(p.circular_speed(3.5316e12, 680_000))"
```

With the game running and the [kRPC](https://krpc.github.io/krpc/) server started
(KSP 1.12.5, kRPC 0.6.0, `pip install -r requirements.txt`), the lab shows the game
next to the formulas. It only reads, it never steers:

```bash
python -m orbitschool.lab --watch 2
```

## Notes

Kerbal Space Program is a trademark of Take-Two Interactive; this is an unofficial
fan project. KSP's planets are smaller than real ones (Kerbin has a radius of 600 km),
but the physics is the same. Made by **Toczler** with AI assistance (Claude).
License: [MIT](LICENSE).
