"""Orbital mechanics calculations for KSP."""

import math

from ksp_db_calc.bodies import BODIES


def vis_viva(body: str, r: float, r_pe: float, r_ap: float) -> float:
    """Calculate orbital velocity at radius r using the vis-viva equation.

    Parameters
    ----------
    body:  Name of the body being orbited (must exist in BODIES).
    r:     Orbital radius at the current point (m).
    r_pe:  Periapsis radius (m).
    r_ap:  Apoapsis radius (m).

    Returns
    -------
    Orbital velocity at radius *r* (m/s).
    """
    gm = BODIES[body]["gm"]
    a = (r_pe + r_ap) / 2
    return math.sqrt(gm * (2 / r - 1 / a))
