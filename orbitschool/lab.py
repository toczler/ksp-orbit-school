"""Live lab: compare the running game with the formulas (read only).

Connects to KSP through kRPC, reads the active vessel and prints what the
game shows next to what the lessons' formulas predict. It never touches the
controls, so it is safe to run during any flight.

    python -m orbitschool.lab            # one snapshot
    python -m orbitschool.lab --watch 2  # every 2 seconds, Ctrl+C to stop
"""
from __future__ import annotations

import argparse
import math
import time

from . import physics as p


def snapshot(conn):
    sc = conn.space_center
    v = sc.active_vessel
    o = v.orbit
    body = o.body
    mu, radius = body.gravitational_parameter, body.equatorial_radius
    r = o.radius
    flight = v.flight(body.non_rotating_reference_frame)
    speed = flight.speed
    rows = [
        ("Vessel / body", f"{v.name} around {body.name}", ""),
        ("Distance from centre r", f"{r / 1000:,.1f} km", f"altitude {r - radius:,.0f} m + radius {radius / 1000:,.0f} km"),
        ("Speed (game, inertial)", f"{speed:,.1f} m/s", ""),
        ("Vis-viva sqrt(mu(2/r-1/a))", f"{p.vis_viva(mu, r, o.semi_major_axis):,.1f} m/s",
         "lesson 2"),
        ("Circular speed here", f"{p.circular_speed(mu, r):,.1f} m/s", "lesson 1"),
        ("Escape speed here", f"{p.escape_speed(mu, r):,.1f} m/s", "lesson 4"),
    ]
    if o.eccentricity < 1:
        rows += [
            ("Period (game)", f"{o.period / 60:,.1f} min", ""),
            ("Period 2 pi sqrt(a^3/mu)", f"{p.orbital_period(mu, o.semi_major_axis) / 60:,.1f} min", "lesson 1"),
            ("Eccentricity (game / apsides)",
             f"{o.eccentricity:.4f} / {p.eccentricity(o.periapsis, o.apoapsis):.4f}", "lesson 2"),
        ]
    else:
        rows.append(("Hyperbolic excess v_inf", f"{p.hyperbolic_excess(mu, r, speed):,.1f} m/s",
                     "lesson 4: you are leaving"))
    rows += [
        ("Plane change of 1 deg here", f"{p.plane_change(speed, 1):,.1f} m/s", "lesson 7"),
        ("Gravity here mu/r^2", f"{mu / r ** 2:.3f} m/s^2", ""),
    ]
    if v.available_thrust > 0:
        rows.append(("Thrust/weight (local gravity)", f"{v.available_thrust / (v.mass * mu / r ** 2):.2f}", "lesson 3"))
    if body.has_atmosphere and flight.mean_altitude < body.atmosphere_depth:
        rows.append(("Air density", f"{flight.atmosphere_density:.4f} kg/m^3", "lesson 8"))
    return rows


def show(rows):
    width = max(len(r[0]) for r in rows)
    for name, value, note in rows:
        print(f"{name:<{width}}  {value:>22}  {note}")
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--watch", type=float, metavar="SECONDS", help="repeat every N seconds")
    parser.add_argument("--address", default="127.0.0.1")
    args = parser.parse_args(argv)
    import krpc
    conn = krpc.connect(name="Orbit school lab (read only)", address=args.address)
    try:
        while True:
            show(snapshot(conn))
            if not args.watch:
                break
            time.sleep(args.watch)
    except KeyboardInterrupt:
        pass
    finally:
        conn.close()


if __name__ == "__main__":
    main()
