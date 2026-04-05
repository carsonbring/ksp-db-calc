"""Kerbal Space Program celestial body data.

All values sourced from KSP 1.12 wiki. SI units throughout:
  - radius, atmosphere_height, soi, orbit_radius: meters
  - eccentricity: dimensionless
  - mass: kg
  - gm: m³/s²
  - gravity, escape_velocity: m/s² or m/s
  - rotation_period: seconds
  - atmosphere_pressure: Pa (pascals)
  - temperature: K (kelvin)

For bodies without atmospheres, atmosphere_height, atmosphere_pressure,
and temperature are set to 0 / 0.0 / None respectively.
"""

BODIES: dict[str, dict] = {
    # ── Star ──────────────────────────────────────────────────────────
    "Kerbol": {
        "type": "star",
        "parent": None,
        "orbit_radius": None,                # no parent
        "eccentricity": None,                # no parent
        "eq_radius": 261_600_000,            # m
        "mass": 1.7565459e28,                 # kg
        "gm": 1.1723328e18,                  # m³/s²
        "asl_gravity": 17.1,                  # m/s²
        "escape_velocity": 94_672.01,         # m/s
        "rotation_period": 432_000,           # s
        "soi": float("inf"),                  # m
        "has_atmosphere": True,
        "atmosphere_height": 600_000,         # m
        "atmosphere_pressure": 16_000_000,    # Pa  (≈158 atm)
        "asl_temperature": 5840,              # K
    },

    # ── Moho ──────────────────────────────────────────────────────────
    "Moho": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 5_263_138_304,       # m
        "eccentricity": 0.2,
        "eq_radius": 250_000,
        "mass": 2.5263314e21,
        "gm": 1.6860938e11,
        "asl_gravity": 2.70,
        "escape_velocity": 1_161.41,
        "rotation_period": 1_210_000,
        "soi": 9_646_663,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },

    # ── Eve system ────────────────────────────────────────────────────
    "Eve": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 9_832_684_544,       # m
        "eccentricity": 0.01,
        "eq_radius": 700_000,
        "mass": 1.2243980e23,
        "gm": 8.1717302e12,
        "asl_gravity": 16.7,
        "escape_velocity": 4_831.96,
        "rotation_period": 80_500,
        "soi": 85_109_365,
        "has_atmosphere": True,
        "atmosphere_height": 90_000,
        "atmosphere_pressure": 506_625,       # Pa  (5 atm)
        "asl_temperature": 400,
    },
    "Gilly": {
        "type": "moon",
        "parent": "Eve",
        "orbit_radius": 31_500_000,          # m
        "eccentricity": 0.55,
        "eq_radius": 13_000,
        "mass": 1.2420363e17,
        "gm": 8.2894498e6,
        "asl_gravity": 0.049,
        "escape_velocity": 35.71,
        "rotation_period": 28_255,
        "soi": 126_123.27,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },

    # ── Kerbin system ─────────────────────────────────────────────────
    "Kerbin": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 13_599_840_256,      # m
        "eccentricity": 0.0,
        "eq_radius": 600_000,
        "mass": 5.2915158e22,
        "gm": 3.5316000e12,
        "asl_gravity": 9.81,
        "escape_velocity": 3_431.03,
        "rotation_period": 21_549.425,
        "soi": 84_159_286,
        "has_atmosphere": True,
        "atmosphere_height": 70_000,
        "atmosphere_pressure": 101_325,       # Pa  (1 atm)
        "asl_temperature": 288,
    },
    "Mun": {
        "type": "moon",
        "parent": "Kerbin",
        "orbit_radius": 12_000_000,          # m
        "eccentricity": 0.0,
        "eq_radius": 200_000,
        "mass": 9.7599066e20,
        "gm": 6.5138398e10,
        "asl_gravity": 1.63,
        "escape_velocity": 807.08,
        "rotation_period": 138_984.38,
        "soi": 2_429_559.1,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },
    "Minmus": {
        "type": "moon",
        "parent": "Kerbin",
        "orbit_radius": 47_000_000,          # m
        "eccentricity": 0.0,
        "eq_radius": 60_000,
        "mass": 2.6457580e19,
        "gm": 1.7658000e9,
        "asl_gravity": 0.491,
        "escape_velocity": 242.61,
        "rotation_period": 40_400,
        "soi": 2_247_428.4,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },

    # ── Duna system ───────────────────────────────────────────────────
    "Duna": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 20_726_155_264,      # m
        "eccentricity": 0.051,
        "eq_radius": 320_000,
        "mass": 4.5154270e21,
        "gm": 3.0136321e11,
        "asl_gravity": 2.94,
        "escape_velocity": 1_372.41,
        "rotation_period": 65_517.859,
        "soi": 47_921_949,
        "has_atmosphere": True,
        "atmosphere_height": 50_000,
        "atmosphere_pressure": 6_755,         # Pa  (0.0667 atm)
        "asl_temperature": 243,
    },
    "Ike": {
        "type": "moon",
        "parent": "Duna",
        "orbit_radius": 3_200_000,           # m
        "eccentricity": 0.03,
        "eq_radius": 130_000,
        "mass": 2.7821615e20,
        "gm": 1.8568369e10,
        "asl_gravity": 1.10,
        "escape_velocity": 534.48,
        "rotation_period": 65_517.862,
        "soi": 1_049_598.9,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },

    # ── Dres ──────────────────────────────────────────────────────────
    "Dres": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 40_839_348_203,      # m
        "eccentricity": 0.145,
        "eq_radius": 138_000,
        "mass": 3.2190937e20,
        "gm": 2.1484489e10,
        "asl_gravity": 1.13,
        "escape_velocity": 557.98,
        "rotation_period": 34_800,
        "soi": 32_832_840,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },

    # ── Jool system ───────────────────────────────────────────────────
    "Jool": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 68_773_560_320,      # m
        "eccentricity": 0.05,
        "eq_radius": 6_000_000,
        "mass": 4.2332127e24,
        "gm": 2.8252800e14,
        "asl_gravity": 7.85,
        "escape_velocity": 9_704.43,
        "rotation_period": 36_000,
        "soi": 2_455_985_200,
        "has_atmosphere": True,
        "atmosphere_height": 200_000,
        "atmosphere_pressure": 1_519_880,     # Pa  (15 atm)
        "asl_temperature": 222,
    },
    "Laythe": {
        "type": "moon",
        "parent": "Jool",
        "orbit_radius": 27_184_000,          # m
        "eccentricity": 0.0,
        "eq_radius": 500_000,
        "mass": 2.9397311e22,
        "gm": 1.9620000e12,
        "asl_gravity": 7.85,
        "escape_velocity": 2_801.43,
        "rotation_period": 52_980.879,
        "soi": 3_723_645.8,
        "has_atmosphere": True,
        "atmosphere_height": 50_000,
        "atmosphere_pressure": 60_795,        # Pa  (0.6 atm)
        "asl_temperature": 270,
    },
    "Vall": {
        "type": "moon",
        "parent": "Jool",
        "orbit_radius": 43_152_000,          # m
        "eccentricity": 0.0,
        "eq_radius": 300_000,
        "mass": 3.1087655e21,
        "gm": 2.0748150e11,
        "asl_gravity": 2.31,
        "escape_velocity": 1_176.01,
        "rotation_period": 105_962.09,
        "soi": 2_406_401.4,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },
    "Tylo": {
        "type": "moon",
        "parent": "Jool",
        "orbit_radius": 68_500_000,          # m
        "eccentricity": 0.0,
        "eq_radius": 600_000,
        "mass": 4.2332127e22,
        "gm": 2.8252800e12,
        "asl_gravity": 7.85,
        "escape_velocity": 3_068.81,
        "rotation_period": 211_926.36,
        "soi": 10_856_518,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },
    "Bop": {
        "type": "moon",
        "parent": "Jool",
        "orbit_radius": 128_500_000,         # m
        "eccentricity": 0.235,
        "eq_radius": 65_000,
        "mass": 3.7261090e19,
        "gm": 2.4868349e9,
        "asl_gravity": 0.589,
        "escape_velocity": 276.62,
        "rotation_period": 544_507.4,
        "soi": 1_221_060.9,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },
    "Pol": {
        "type": "moon",
        "parent": "Jool",
        "orbit_radius": 179_890_000,         # m
        "eccentricity": 0.17085,
        "eq_radius": 44_000,
        "mass": 1.0813507e19,
        "gm": 7.2170208e8,
        "asl_gravity": 0.373,
        "escape_velocity": 181.12,
        "rotation_period": 901_902.62,
        "soi": 1_042_138.9,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },

    # ── Eeloo ─────────────────────────────────────────────────────────
    "Eeloo": {
        "type": "planet",
        "parent": "Kerbol",
        "orbit_radius": 90_118_820_000,      # m
        "eccentricity": 0.26,
        "eq_radius": 210_000,
        "mass": 1.1149224e21,
        "gm": 7.4410815e10,
        "asl_gravity": 1.69,
        "escape_velocity": 841.83,
        "rotation_period": 19_460,
        "soi": 119_082_940,
        "has_atmosphere": False,
        "atmosphere_height": 0,
        "atmosphere_pressure": 0.0,
        "asl_temperature": None,
    },
}
