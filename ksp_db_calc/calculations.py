from ksp_db_calc.orbit import Orbit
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
    a = -target_body["gm"] / v_infinity**2



   
  
