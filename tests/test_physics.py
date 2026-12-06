"""Every number quoted in the lessons is checked here."""
from pathlib import Path
import math
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from orbitschool import physics as p

K = p.BODIES["Kerbin"]
SUN = p.BODIES["Kerbol"]
LKO = K.radius + 80_000          # the 80 km parking orbit of all our missions


class Lesson1Circular(unittest.TestCase):
    def test_surface_gravity_of_kerbin_is_earthlike(self):
        self.assertAlmostEqual(p.surface_gravity(K.mu, K.radius), 9.81, places=2)

    def test_low_kerbin_orbit(self):
        self.assertAlmostEqual(p.circular_speed(K.mu, LKO), 2279, delta=1)
        self.assertAlmostEqual(p.orbital_period(K.mu, LKO) / 60, 31.2, delta=.1)

    def test_kerbin_year(self):
        days = p.orbital_period(SUN.mu, K.sma) / 21600     # 6-hour Kerbin days
        self.assertAlmostEqual(days, 426.1, delta=.2)


class Lesson2Ellipses(unittest.TestCase):
    def test_vis_viva_on_a_circle(self):
        self.assertAlmostEqual(p.vis_viva(K.mu, LKO, LKO), p.circular_speed(K.mu, LKO))

    def test_mun_transfer(self):
        dv1, _, t = p.hohmann(K.mu, LKO, p.BODIES["Mun"].sma)
        self.assertAlmostEqual(dv1, 856, delta=2)
        self.assertAlmostEqual(t / 3600, 7.4, delta=.1)

    def test_minmus_transfer(self):
        dv1, _, t = p.hohmann(K.mu, LKO, p.BODIES["Minmus"].sma)
        self.assertAlmostEqual(dv1, 921, delta=2)
        self.assertAlmostEqual(t / 21600, 9.0, delta=.1)

    def test_eccentricity(self):
        self.assertEqual(p.eccentricity(LKO, LKO), 0)
        self.assertAlmostEqual(p.eccentricity(LKO, p.BODIES["Minmus"].sma), .971, delta=.001)


class Lesson3Rocket(unittest.TestCase):
    def test_terrier_stage(self):
        # 7.61 t with 4 t of fuel, Isp 345 s (Dunabussard transfer stage + lander).
        self.assertAlmostEqual(p.rocket_delta_v(345, 7.61, 3.61), 2522, delta=3)

    def test_doubling_delta_v_needs_more_than_double_fuel(self):
        one = p.propellant_for(345, 1000, 1.0)
        two = p.propellant_for(345, 2000, 1.0)
        self.assertGreater(two, 2 * one)

    def test_burn_time_is_shorter_than_with_constant_mass(self):
        constant = 7_610 * 900 / 60_000
        self.assertLess(p.burn_time(345, 60_000, 7_610, 900), constant)


class Lesson4Escape(unittest.TestCase):
    def test_escape_is_sqrt2_times_orbit(self):
        self.assertAlmostEqual(p.escape_speed(K.mu, LKO) / p.circular_speed(K.mu, LKO), math.sqrt(2))

    def test_minmus_is_almost_escape(self):
        # 06.12.2026: from 112 km, escape needs 923 m/s, Minmus ~900. A 959 m/s
        # plan left Kerbin for good.
        r = K.radius + 112_000
        escape = p.escape_speed(K.mu, r) - p.circular_speed(K.mu, r)
        minmus, _, _ = p.hohmann(K.mu, r, p.BODIES["Minmus"].sma)
        self.assertAlmostEqual(escape, 923, delta=2)
        self.assertLess(escape - minmus, 25)

    def test_oberth_effect(self):
        # The same 500 m/s burn, made by a craft falling in on an escape
        # trajectory: low down it gives far more leftover speed than high up.
        def leftover(r):
            return p.hyperbolic_excess(K.mu, r, p.escape_speed(K.mu, r) + 500)
        self.assertAlmostEqual(leftover(LKO), 1864, delta=3)
        self.assertAlmostEqual(leftover(K.radius + 10_000_000), 1032, delta=3)

    def test_duna_ejection(self):
        v_inf, _, _ = p.hohmann(SUN.mu, K.sma, p.BODIES["Duna"].sma)
        self.assertAlmostEqual(v_inf, 918, delta=3)
        self.assertAlmostEqual(p.burn_from_circular(K.mu, LKO, v_inf), 1072, delta=3)


class Lesson5SOI(unittest.TestCase):
    def test_laplace_matches_ksp(self):
        for name in ("Mun", "Minmus", "Duna", "Eve"):
            b = p.BODIES[name]
            parent = p.BODIES[b.parent]
            self.assertAlmostEqual(p.soi_radius(b.sma, b.mu, parent.mu) / b.soi, 1, delta=.01, msg=name)


class Lesson6Windows(unittest.TestCase):
    def test_duna_phase_angle(self):
        self.assertAlmostEqual(p.hohmann_phase_angle(SUN.mu, K.sma, p.BODIES["Duna"].sma), 44.4, delta=.3)

    def test_eve_is_behind(self):
        self.assertAlmostEqual(p.hohmann_phase_angle(SUN.mu, K.sma, p.BODIES["Eve"].sma), -54.1, delta=.5)

    def test_duna_windows_are_two_years_apart(self):
        tk = p.orbital_period(SUN.mu, K.sma)
        td = p.orbital_period(SUN.mu, p.BODIES["Duna"].sma)
        self.assertAlmostEqual(p.synodic_period(tk, td) / 21600, 914, delta=5)


class Lesson7Planes(unittest.TestCase):
    def test_minmus_plane_change_low_versus_far(self):
        low = p.plane_change(p.circular_speed(K.mu, LKO), 6)
        a = (LKO + p.BODIES["Minmus"].sma) / 2
        far = p.plane_change(p.vis_viva(K.mu, p.BODIES["Minmus"].sma, a), 6)
        self.assertAlmostEqual(low, 239, delta=1)
        self.assertAlmostEqual(far, 4.8, delta=.1)

    def test_ninety_degrees_costs_more_than_the_orbit_speed(self):
        v = p.circular_speed(K.mu, LKO)
        self.assertGreater(p.plane_change(v, 90), v)


class Lesson8Landing(unittest.TestCase):
    def test_stopping_distance(self):
        g = p.surface_gravity(p.BODIES["Mun"].mu, p.BODIES["Mun"].radius)
        self.assertAlmostEqual(g, 1.63, delta=.01)
        self.assertAlmostEqual(p.stopping_distance(100, 10, g), 597, delta=2)

    def test_thin_air_means_fast_parachute(self):
        # Same lander, same parachute: Duna's air is ~1/15 as dense as Kerbin's.
        kerbin = p.terminal_velocity(2500, 9.81, 1.2, 1.0, 30)
        duna = p.terminal_velocity(2500, 2.94, 0.08, 1.0, 30)
        self.assertGreater(duna, 2 * kerbin)


if __name__ == "__main__":
    unittest.main()
