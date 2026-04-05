from ksp_db_calc.bodies import BODIES
from ksp_db_calc.engines import ENGINES
from ksp_db_calc.orbit import Orbit
import math
import logging

def hohmann_injection_dv(current_orbit: Orbit, target_body: dict) -> float:
    """Delta-v for the first burn of a Hohmann transfer from current_orbit to target_body's orbital radius.
    Both must orbit the same parent body."""
    r = current_orbit.periapsis
    v_current = current_orbit.velocity_at(r)
    transfer = Orbit(body=current_orbit.body, periapsis=r, apoapsis=target_body["orbit_radius"])
    v_needed = transfer.velocity_at(r)
    return abs(v_needed - v_current)

def hohmann_arrival_dv(transfer: Orbit, target_body: dict, parking_alt: float, encounter_radius: float | None) -> float:
    """Delta-v for the capture burn at target_body after arriving on a Hohmann transfer.
    Both must orbit the same parent body."""
    v_transfer = transfer.velocity_at(target_body["orbit_radius"])

    target_body_periapsis = target_body["orbit_radius"] * (1 - target_body["eccentricity"])
    target_body_apoapsis = target_body["orbit_radius"] * (1 + target_body["eccentricity"])
    target_body_orbit = Orbit(body=transfer.body, periapsis=target_body_periapsis, apoapsis=target_body_apoapsis)

    if encounter_radius is None:
        encounter_radius = target_body_orbit.semi_major_axis

    # Velocity of target body at encounter
    v_body = target_body_orbit.velocity_at(encounter_radius)

    # Hyperbolic excess velocity at encounter
    v_infinity = abs(v_transfer - v_body)
    logging.debug(f"Hohmann transfer hyperbolic excess velocity: {v_infinity:.2f} m/s")

    r = target_body["eq_radius"] + parking_alt
    
    # Solving for semi-major axis of hyperbolic capture orbit using vis-viva at periapsis (capture burn point)
    # at an infinite distance, 2/r term goes to zero, so we can rearrange to find the semi-major axis of the hyperbolic trajectory:
    a = -target_body["gm"] / v_infinity**2

    # Calculate actual velocity at periapsis of the hyperbolic trajectory
    v_capture = math.sqrt(target_body["gm"] * (2/r - 1/a))

    # Velocity needed for a circular orbit at the parking altitude
    v_circular = math.sqrt(target_body["gm"] / r)

    # Delta-v for the capture burn
    return abs(v_capture - v_circular)


def ascent_dv(body: dict, parking_alt: float) -> float:
    """Delta-v for ascending from the surface to a circular parking orbit."""
    if body["has_atmosphere"]:
        return body["escape_velocity"]
    return math.sqrt(body["gm"] / (body["eq_radius"] + parking_alt))


def landing_dv(body: dict, parking_alt: float) -> float:
    """Delta-v for landing from a circular parking orbit at the given altitude."""
    r = body["eq_radius"] + parking_alt 

    # Assuming circular parking orbit
    # This isn't too accurate for bodies with significant atmospheres, but it's a quick conservative estimate
    return math.sqrt(body["gm"] / r)

def hohmann_escape_dv(current_orbit: Orbit, parking_alt: float) -> float:
    """Delta-v for escaping from current_orbit to a Hohmann transfer to target_body's orbital radius.
    Both must orbit the same parent body."""
    target_body = BODIES[current_orbit.body["parent"]]

    current_body_periapsis = current_orbit.body["orbit_radius"] * (1 - current_orbit.body["eccentricity"])
    current_body_apoapsis = current_orbit.body["orbit_radius"] * (1 + current_orbit.body["eccentricity"])
    current_body_orbit = Orbit(body=target_body, periapsis=current_body_periapsis, apoapsis=current_body_apoapsis)
    
    # Velocity of current body at semi major axis (estimate for encounter velocity)
    v_body = current_body_orbit.velocity_at(current_body_orbit.semi_major_axis)

    r = current_orbit.body["orbit_radius"] 
    transfer = Orbit(body=target_body, periapsis=target_body["eq_radius"] + parking_alt, apoapsis=current_orbit.body["orbit_radius"])
    v_transfer = transfer.velocity_at(r)
    v_infinity = abs(v_body - v_transfer)
    a = -current_orbit.body["gm"] / v_infinity**2
    v_capture = math.sqrt(current_orbit.body["gm"] * (2/current_orbit.periapsis - 1/a))

    v_circular = math.sqrt(current_orbit.body["gm"] / current_orbit.periapsis)
    return abs(v_capture - v_circular)

def hohmann_circularization_dv(current_orbit: Orbit ) -> float:
    """Delta-v for the second burn of a Hohmann transfer to circularize at target_body's orbital radius.
    Both must orbit the same parent body."""
    r = current_orbit.periapsis
    v_current = current_orbit.velocity_at(r)
    circular = Orbit(body=current_orbit.body, periapsis=current_orbit.periapsis, apoapsis=current_orbit.periapsis)
    v_circular = circular.velocity_at(r)
    return abs(v_circular - v_current)

def fuel_required(engine: dict, dv: float, dry_mass: float) -> float:
    """Returns the fuel mass required to achieve the given delta-v with the specified ISP."""
    g0 = 9.81  # m/s^2
    if engine not in ENGINES:
        raise ValueError(f"Unknown engine: {engine}")
    
    isp = ENGINES[engine]["isp_vac"]
    if isp is None:
        raise ValueError(f"{engine} has no vacuum Isp (atmosphere-only engine)")
   
    mass_ratio = math.exp(dv / (isp * g0))
    return dry_mass * (mass_ratio - 1)

