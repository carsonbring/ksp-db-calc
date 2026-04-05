import math
class Orbit:
    body: dict
    periapsis: float
    apoapsis: float
    
    def __init__(self, body: dict, periapsis: float, apoapsis: float):   
        self.body = body
        self.periapsis = periapsis
        self.apoapsis = apoapsis

    @property
    def semi_major_axis(self) -> float:
        return (self.periapsis + self.apoapsis) / 2
    
    def velocity_at(self, r: float) -> float:
        """vis-viva equation"""
        return math.sqrt(self.body["gm"] * (2 / r - 1 / self.semi_major_axis))
