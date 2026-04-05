"""Orbital mechanics calculations for KSP."""

import math

from ksp_db_calc.bodies import BODIES


def default_parking_altitude(body: dict) -> float:
    """Returns a default parking orbit altitude for the given body."""
    if body["has_atmosphere"]:
        return body["atmosphere_height"] * 1.15  
    else:
        return body["eq_radius"] + 100_000  # 100 km above surface