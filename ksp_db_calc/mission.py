"""Mission planning: composes orbital calculation functions into full delta-v budgets."""

import math
from dataclasses import dataclass

from ksp_db_calc.bodies import BODIES
from ksp_db_calc.engines import ENGINES
from ksp_db_calc.orbit import Orbit
from ksp_db_calc import calculations

G0 = 9.80665  # standard gravity (m/s²)


@dataclass
class Mission:
    origin: str
    destination: str
    parking_alt_origin: float
    parking_alt_destination: float

    def __post_init__(self):
        if self.origin not in BODIES:
            raise ValueError(f"Unknown body: {self.origin}")
        if self.destination not in BODIES:
            raise ValueError(f"Unknown body: {self.destination}")
        if self.origin == self.destination:
            raise ValueError("Origin and destination must be different")

    @property
    def _origin(self) -> dict:
        return BODIES[self.origin]

    @property
    def _destination(self) -> dict:
        return BODIES[self.destination]

    def _relationship(self) -> str:
        """Determine the hierarchical relationship between origin and destination."""
        if self._destination["parent"] == self.origin:
            return "parent_to_child"
        elif self._origin["parent"] == self.destination:
            return "child_to_parent"
        elif self._origin["parent"] == self._destination["parent"]:
            return "siblings"
        else:
            raise ValueError(
                f"No direct transfer supported between {self.origin} and {self.destination}. "
                f"They must share a parent or have a parent-child relationship."
            )

    def delta_v_budget(self) -> dict[str, float]:
        """Compute the full delta-v budget for this mission, broken down by phase."""
        rel = self._relationship()
        if rel == "parent_to_child":
            return self._parent_to_child()
        elif rel == "child_to_parent":
            return self._child_to_parent()
        else:
            return self._sibling_transfer()

    def _parent_to_child(self) -> dict[str, float]:
        """Planet -> its own moon (e.g., Kerbin -> Mun)."""
        origin = self._origin
        dest = self._destination

        ascent = calculations.ascent_dv(origin, self.parking_alt_origin)

        r_park = origin["eq_radius"] + self.parking_alt_origin
        parking_orbit = Orbit(body=origin, periapsis=r_park, apoapsis=r_park)

        injection = calculations.hohmann_injection_dv(parking_orbit, dest)

        transfer = Orbit(body=origin, periapsis=r_park, apoapsis=dest["orbit_radius"])
        capture = calculations.hohmann_arrival_dv(transfer, dest, self.parking_alt_destination, None)

        landing = 0.0 if dest["has_atmosphere"] else calculations.landing_dv(dest, self.parking_alt_destination)

        return {
            "ascent": ascent,
            "injection": injection,
            "capture": capture,
            "landing": landing,
            "total": ascent + injection + capture + landing,
        }

    def _child_to_parent(self) -> dict[str, float]:
        """Moon -> its parent planet (e.g., Mun -> Kerbin)."""
        origin = self._origin
        dest = self._destination

        ascent = calculations.ascent_dv(origin, self.parking_alt_origin)

        r_park_origin = origin["eq_radius"] + self.parking_alt_origin
        parking_orbit = Orbit(body=origin, periapsis=r_park_origin, apoapsis=r_park_origin)

        escape = calculations.hohmann_escape_dv(parking_orbit, self.parking_alt_destination)

        if dest["has_atmosphere"]:
            circularization = 0.0
            landing = 0.0
        else:
            r_park_dest = dest["eq_radius"] + self.parking_alt_destination
            transfer = Orbit(body=dest, periapsis=r_park_dest, apoapsis=origin["orbit_radius"])
            circularization = calculations.hohmann_circularization_dv(transfer)
            landing = calculations.landing_dv(dest, self.parking_alt_destination)

        return {
            "ascent": ascent,
            "escape": escape,
            "circularization": circularization,
            "landing": landing,
            "total": ascent + escape + circularization + landing,
        }

    def _sibling_transfer(self) -> dict[str, float]:
        """Transfer between two bodies orbiting the same parent.

        Covers both moon-to-moon (e.g., Mun -> Minmus) and
        interplanetary transfers (e.g., Kerbin -> Duna).
        """
        origin = self._origin
        dest = self._destination
        parent = BODIES[origin["parent"]]

        r_origin = origin["orbit_radius"]
        r_dest = dest["orbit_radius"]

        # Hohmann transfer orbit around their common parent
        transfer = Orbit(
            body=parent,
            periapsis=min(r_origin, r_dest),
            apoapsis=max(r_origin, r_dest),
        )

        # Departure: escape from origin with the v_infinity required by the Hohmann.
        # The hyperbolic burn magnitude is the same whether arriving or departing,
        # so we can reuse hohmann_arrival_dv for the departure burn.
        ascent = calculations.ascent_dv(origin, self.parking_alt_origin)

        departure = calculations.hohmann_arrival_dv(
            transfer, origin, self.parking_alt_origin, None
        )

        # Arrival: capture at destination
        capture = calculations.hohmann_arrival_dv(
            transfer, dest, self.parking_alt_destination, None
        )

        landing = 0.0 if dest["has_atmosphere"] else calculations.landing_dv(dest, self.parking_alt_destination)

        return {
            "ascent": ascent,
            "departure": departure,
            "capture": capture,
            "landing": landing,
            "total": ascent + departure + capture + landing,
        }

    def fuel_required(self, engine: str, dry_mass: float) -> float:
        """Fuel mass (kg) needed for the full mission using the Tsiolkovsky rocket equation.

        Args:
            engine: Engine name key from ENGINES (e.g., "LV-909 Terrier").
            dry_mass: Mass of the craft without fuel (kg).
        """
        if engine not in ENGINES:
            raise ValueError(f"Unknown engine: {engine}")
        isp = ENGINES[engine]["isp_vac"]
        if isp is None:
            raise ValueError(f"{engine} has no vacuum Isp (atmosphere-only engine)")
        dv = self.delta_v_budget()["total"]
        mass_ratio = math.exp(dv / (isp * G0))
        return dry_mass * (mass_ratio - 1)
