"""The physics behind the lessons, one small function per formula.

Pure Python, no game needed. Units: metres, seconds, kilograms, m/s.
mu is the gravitational parameter G*M of the body you orbit (KSP lists it
as "GM" in the Tracking Station / KSPedia); radii are measured from the
centre of the body, so altitude + body radius.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

G0 = 9.80665          # standard gravity, used in the rocket equation (Isp in seconds)


@dataclass(frozen=True)
class Body:
    name: str
    mu: float                  # m^3/s^2
    radius: float              # m
    atmosphere: float = 0.0    # height of the atmosphere, m
    sma: float = 0.0           # semi-major axis of its own orbit, m
    soi: float = 0.0           # sphere of influence, m
    parent: str = ""


# Stock KSP 1.12 values.
BODIES = {b.name: b for b in (
    Body("Kerbol", 1.1723328e18, 261_600_000.0, 600_000.0),
    Body("Moho", 1.6860938e11, 250_000.0, 0.0, 5_263_138_304.0, 9_646_663.0, "Kerbol"),
    Body("Eve", 8.1717302e12, 700_000.0, 90_000.0, 9_832_684_544.0, 85_109_365.0, "Kerbol"),
    Body("Kerbin", 3.5316e12, 600_000.0, 70_000.0, 13_599_840_256.0, 84_159_286.0, "Kerbol"),
    Body("Mun", 6.5138398e10, 200_000.0, 0.0, 12_000_000.0, 2_429_559.0, "Kerbin"),
    Body("Minmus", 1.7658e9, 60_000.0, 0.0, 47_000_000.0, 2_247_428.0, "Kerbin"),
    Body("Duna", 3.0136321e11, 320_000.0, 50_000.0, 20_726_155_264.0, 47_921_949.0, "Kerbol"),
)}


# --- lesson 1: circular orbits ------------------------------------------------

def surface_gravity(mu, radius):
    """g = mu / R^2."""
    return mu / radius ** 2


def circular_speed(mu, r):
    """Gravity supplies exactly the centripetal force: v^2 / r = mu / r^2."""
    return math.sqrt(mu / r)


def orbital_period(mu, sma):
    """Kepler's third law: T = 2 pi sqrt(a^3 / mu)."""
    return 2 * math.pi * math.sqrt(sma ** 3 / mu)


# --- lesson 2: ellipses -------------------------------------------------------

def vis_viva(mu, r, sma):
    """Speed anywhere on an orbit: v^2 = mu (2/r - 1/a). Energy conservation."""
    return math.sqrt(mu * (2 / r - 1 / sma))


def sma_from_apsides(periapsis_r, apoapsis_r):
    return (periapsis_r + apoapsis_r) / 2


def eccentricity(periapsis_r, apoapsis_r):
    return (apoapsis_r - periapsis_r) / (apoapsis_r + periapsis_r)


def hohmann(mu, r1, r2):
    """Two burns from circular r1 to circular r2: (dv1, dv2, transfer time)."""
    a = sma_from_apsides(r1, r2)
    dv1 = vis_viva(mu, r1, a) - circular_speed(mu, r1)
    dv2 = circular_speed(mu, r2) - vis_viva(mu, r2, a)
    return dv1, dv2, orbital_period(mu, a) / 2


# --- lesson 3: the rocket equation ----------------------------------------------

def rocket_delta_v(isp, wet_mass, dry_mass):
    """Tsiolkovsky: dv = Isp g0 ln(m_wet / m_dry)."""
    return isp * G0 * math.log(wet_mass / dry_mass)


def propellant_for(isp, delta_v, dry_mass):
    """How much propellant a dry mass needs for this delta-v."""
    return dry_mass * (math.exp(delta_v / (isp * G0)) - 1)


def thrust_to_weight(thrust, mass, g):
    return thrust / (mass * g)


def burn_time(isp, thrust, wet_mass, delta_v):
    """Exact burn time: the rocket gets lighter while it burns."""
    flow = thrust / (isp * G0)
    return wet_mass * (1 - math.exp(-delta_v / (isp * G0))) / flow


# --- lesson 4: escape -------------------------------------------------------------

def escape_speed(mu, r):
    """Kinetic energy = depth of the gravity well: v = sqrt(2 mu / r)."""
    return math.sqrt(2 * mu / r)


def hyperbolic_excess(mu, r, v):
    """v_inf: the speed left over far away. sqrt(v^2 - v_esc^2), or 0 if bound."""
    return math.sqrt(max(0.0, v * v - 2 * mu / r))


def burn_from_circular(mu, r, v_inf):
    """Burn from a circular orbit to leave with v_inf (Oberth: deep is cheap)."""
    return math.sqrt(v_inf ** 2 + 2 * mu / r) - circular_speed(mu, r)


# --- lesson 5: spheres of influence --------------------------------------------------

def soi_radius(sma, mu_small, mu_big):
    """Laplace: r_SOI = a (m / M)^(2/5). KSP switches the reference body here."""
    return sma * (mu_small / mu_big) ** 0.4


# --- lesson 6: transfer windows --------------------------------------------------------

def hohmann_phase_angle(mu, r1, r2):
    """Where the target must be (degrees ahead of you) at departure."""
    _, _, t = hohmann(mu, r1, r2)
    target_motion = math.sqrt(mu / r2 ** 3) * t
    return math.degrees(math.pi - target_motion)


def synodic_period(period1, period2):
    """Time between two equal constellations, e.g. two transfer windows."""
    return 1 / abs(1 / period1 - 1 / period2)


# --- lesson 7: plane changes -------------------------------------------------------------

def plane_change(v, degrees):
    """Turning the velocity vector without changing its size: 2 v sin(di/2)."""
    return 2 * v * math.sin(math.radians(degrees) / 2)


# --- lesson 8: landing -------------------------------------------------------------------

def stopping_distance(speed, thrust_acceleration, g):
    """Suicide burn: falling at speed, braking with (a - g): d = v^2 / (2 (a - g))."""
    return speed ** 2 / (2 * (thrust_acceleration - g))


def terminal_velocity(mass, g, air_density, drag_coefficient, area):
    """Drag = weight: v = sqrt(2 m g / (rho Cd A))."""
    return math.sqrt(2 * mass * g / (air_density * drag_coefficient * area))
