"""Constants for CFE Electricity Rates."""

from logging import Logger, getLogger

LOGGER: Logger = getLogger(__package__)

DOMAIN = "cfe_electricity_rates"
ATTRIBUTION = "CFE Electricity Rates"

# Default billing cycle day (1-28)
DEFAULT_BILLING_CYCLE_DAY = 15

# Tariff descriptions for UI dropdown
TARIFF_DESCRIPTIONS = {
    "1": "1 - <25°C | 250 kWh",
    "1A": "1A - 25°C | 300 kWh",
    "1B": "1B - 28°C | 400 kWh",
    "1C": "1C - 30°C | 850 kWh",
    "1D": "1D - 31°C | 1,000 kWh",
    "1E": "1E - 32°C | 2,000 kWh",
    "1F": "1F - 33°C | 2,500 kWh",
}

# Summer months per tariff
TARIFF_SUMMER_MONTHS = {
    "1": [],  # No summer season
    "1A": [5, 6, 7, 8, 9, 10],  # May to October
    "1B": [5, 6, 7, 8, 9, 10],  # May to October
    "1C": [5, 6, 7, 8, 9, 10],  # May to October
    "1D": [5, 6, 7, 8, 9, 10],  # May to October
    "1E": [4, 5, 6, 7, 8, 9, 10],  # April to October
    "1F": [4, 5, 6, 7, 8, 9, 10],  # April to October
}

# ============================================================================
# TARIFA 1 - Menos de 25°C (No summer season)
# ============================================================================
TARIFA_1_RATES = {
    "basic": {
        1: 1.110,
        2: 1.113,
        3: 1.116,
        4: 1.119,
        5: 1.122,
        6: 1.125,
        7: 1.128,
        8: 1.132,
        9: 1.136,
        10: 1.140,
        11: 1.144,
        12: 1.148,
    },
    "intermediate_1": {
        1: 1.349,
        2: 1.353,
        3: 1.357,
        4: 1.361,
        5: 1.365,
        6: 1.369,
        7: 1.373,
        8: 1.377,
        9: 1.381,
        10: 1.385,
        11: 1.389,
        12: 1.393,
    },
    "intermediate_2": {
        1: 0.00,
        2: 0.00,
        3: 0.00,
        4: 0.00,
        5: 0.00,
        6: 0.00,
        7: 0.00,
        8: 0.00,
        9: 0.00,
        10: 0.00,
        11: 0.00,
        12: 0.00,
    },
    "exceeding": {
        1: 3.944,
        2: 3.956,
        3: 3.968,
        4: 3.980,
        5: 3.992,
        6: 4.004,
        7: 4.016,
        8: 4.028,
        9: 4.041,
        10: 4.054,
        11: 4.067,
        12: 4.080,
    },
}

TARIFA_1_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 140},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 141, "max_kwh": None},
}

# ============================================================================
# TARIFA 1A - 25°C (Summer: May-October)
# ============================================================================
TARIFA_1A_SUMMER_RATES = {
    "basic": {5: 1.004, 6: 1.007, 7: 1.010, 8: 1.013, 9: 1.016, 10: 1.019},
    "intermediate_1": {5: 1.163, 6: 1.167, 7: 1.171, 8: 1.175, 9: 1.179, 10: 1.183},
    "intermediate_2": {5: 0.00, 6: 0.00, 7: 0.00, 8: 0.00, 9: 0.00, 10: 0.00},
    "exceeding": {5: 3.992, 6: 4.004, 7: 4.016, 8: 4.028, 9: 4.041, 10: 4.054},
}

TARIFA_1A_NON_SUMMER_RATES = {
    "basic": {11: 1.144, 12: 1.148, 1: 1.110, 2: 1.113, 3: 1.116, 4: 1.119},
    "intermediate_1": {11: 1.389, 12: 1.393, 1: 1.349, 2: 1.353, 3: 1.357, 4: 1.361},
    "intermediate_2": {11: 0.00, 12: 0.00, 1: 0.00, 2: 0.00, 3: 0.00, 4: 0.00},
    "exceeding": {11: 4.067, 12: 4.080, 1: 3.944, 2: 3.956, 3: 3.968, 4: 3.980},
}

TARIFA_1A_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 100},
    "intermediate_1": {"min_kwh": 101, "max_kwh": 150},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 151, "max_kwh": None},
}

TARIFA_1A_NON_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 150},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 151, "max_kwh": None},
}

# ============================================================================
# TARIFA 1B - 28°C (Summer: May-October)
# ============================================================================
TARIFA_1B_SUMMER_RATES = {
    "basic": {5: 1.004, 6: 1.007, 7: 1.010, 8: 1.013, 9: 1.016, 10: 1.019},
    "intermediate_1": {5: 1.163, 6: 1.167, 7: 1.171, 8: 1.175, 9: 1.179, 10: 1.183},
    "intermediate_2": {5: 0.00, 6: 0.00, 7: 0.00, 8: 0.00, 9: 0.00, 10: 0.00},
    "exceeding": {5: 3.992, 6: 4.004, 7: 4.016, 8: 4.028, 9: 4.041, 10: 4.054},
}

TARIFA_1B_NON_SUMMER_RATES = {
    "basic": {11: 1.144, 12: 1.148, 1: 1.110, 2: 1.113, 3: 1.116, 4: 1.119},
    "intermediate_1": {11: 1.389, 12: 1.393, 1: 1.349, 2: 1.353, 3: 1.357, 4: 1.361},
    "intermediate_2": {11: 0.00, 12: 0.00, 1: 0.00, 2: 0.00, 3: 0.00, 4: 0.00},
    "exceeding": {11: 4.067, 12: 4.080, 1: 3.944, 2: 3.956, 3: 3.968, 4: 3.980},
}

TARIFA_1B_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 125},
    "intermediate_1": {"min_kwh": 126, "max_kwh": 225},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 226, "max_kwh": None},
}

TARIFA_1B_NON_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 175},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 176, "max_kwh": None},
}

# ============================================================================
# TARIFA 1C - 30°C (Summer: May-October)
# ============================================================================
TARIFA_1C_SUMMER_RATES = {
    "basic": {5: 1.004, 6: 1.007, 7: 1.010, 8: 1.013, 9: 1.016, 10: 1.019},
    "intermediate_1": {5: 1.163, 6: 1.167, 7: 1.171, 8: 1.175, 9: 1.179, 10: 1.183},
    "intermediate_2": {5: 1.495, 6: 1.500, 7: 1.505, 8: 1.510, 9: 1.515, 10: 1.520},
    "exceeding": {5: 3.992, 6: 4.004, 7: 4.016, 8: 4.028, 9: 4.041, 10: 4.054},
}

TARIFA_1C_NON_SUMMER_RATES = {
    "basic": {11: 1.144, 12: 1.148, 1: 1.110, 2: 1.113, 3: 1.116, 4: 1.119},
    "intermediate_1": {11: 1.389, 12: 1.393, 1: 1.349, 2: 1.353, 3: 1.357, 4: 1.361},
    "intermediate_2": {11: 0.00, 12: 0.00, 1: 0.00, 2: 0.00, 3: 0.00, 4: 0.00},
    "exceeding": {11: 4.067, 12: 4.080, 1: 3.944, 2: 3.956, 3: 3.968, 4: 3.980},
}

TARIFA_1C_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 150},
    "intermediate_1": {"min_kwh": 151, "max_kwh": 300},
    "intermediate_2": {"min_kwh": 301, "max_kwh": 450},
    "exceeding": {"min_kwh": 451, "max_kwh": None},
}

TARIFA_1C_NON_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 175},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 176, "max_kwh": None},
}

# ============================================================================
# TARIFA 1D - 31°C (Summer: May-October)
# ============================================================================
TARIFA_1D_SUMMER_RATES = {
    "basic": {5: 1.004, 6: 1.007, 7: 1.010, 8: 1.013, 9: 1.016, 10: 1.019},
    "intermediate_1": {5: 1.163, 6: 1.167, 7: 1.171, 8: 1.175, 9: 1.179, 10: 1.183},
    "intermediate_2": {5: 1.495, 6: 1.500, 7: 1.505, 8: 1.510, 9: 1.515, 10: 1.520},
    "exceeding": {5: 3.992, 6: 4.004, 7: 4.016, 8: 4.028, 9: 4.041, 10: 4.054},
}

TARIFA_1D_NON_SUMMER_RATES = {
    "basic": {11: 1.144, 12: 1.148, 1: 1.110, 2: 1.113, 3: 1.116, 4: 1.119},
    "intermediate_1": {11: 1.389, 12: 1.393, 1: 1.349, 2: 1.353, 3: 1.357, 4: 1.361},
    "intermediate_2": {11: 0.00, 12: 0.00, 1: 0.00, 2: 0.00, 3: 0.00, 4: 0.00},
    "exceeding": {11: 4.067, 12: 4.080, 1: 3.944, 2: 3.956, 3: 3.968, 4: 3.980},
}

TARIFA_1D_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 175},
    "intermediate_1": {"min_kwh": 176, "max_kwh": 400},
    "intermediate_2": {"min_kwh": 401, "max_kwh": 600},
    "exceeding": {"min_kwh": 601, "max_kwh": None},
}

TARIFA_1D_NON_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 200},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 201, "max_kwh": None},
}

# ============================================================================
# TARIFA 1E - 32°C (Summer: April-October)
# ============================================================================
TARIFA_1E_SUMMER_RATES = {
    "basic": {
        4: 0.836,
        5: 0.839,
        6: 0.842,
        7: 0.845,
        8: 0.848,
        9: 0.851,
        10: 0.854,
    },
    "intermediate_1": {
        4: 1.036,
        5: 1.039,
        6: 1.042,
        7: 1.045,
        8: 1.048,
        9: 1.051,
        10: 1.054,
    },
    "intermediate_2": {
        4: 1.344,
        5: 1.348,
        6: 1.352,
        7: 1.356,
        8: 1.360,
        9: 1.364,
        10: 1.368,
    },
    "exceeding": {
        4: 3.980,
        5: 3.992,
        6: 4.004,
        7: 4.016,
        8: 4.028,
        9: 4.041,
        10: 4.054,
    },
}

TARIFA_1E_NON_SUMMER_RATES = {
    "basic": {11: 1.144, 12: 1.148, 1: 1.110, 2: 1.113, 3: 1.116},
    "intermediate_1": {11: 1.389, 12: 1.393, 1: 1.349, 2: 1.353, 3: 1.357},
    "intermediate_2": {11: 0.00, 12: 0.00, 1: 0.00, 2: 0.00, 3: 0.00},
    "exceeding": {11: 4.067, 12: 4.080, 1: 3.944, 2: 3.956, 3: 3.968},
}

TARIFA_1E_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 300},
    "intermediate_1": {"min_kwh": 301, "max_kwh": 750},
    "intermediate_2": {"min_kwh": 751, "max_kwh": 900},
    "exceeding": {"min_kwh": 901, "max_kwh": None},
}

TARIFA_1E_NON_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 200},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 201, "max_kwh": None},
}

# ============================================================================
# TARIFA 1F - 33°C (Summer: April-October)
# ============================================================================
TARIFA_1F_SUMMER_RATES = {
    "basic": {
        4: 0.836,
        5: 0.839,
        6: 0.842,
        7: 0.845,
        8: 0.848,
        9: 0.851,
        10: 0.854,
    },
    "intermediate_1": {
        4: 1.036,
        5: 1.039,
        6: 1.042,
        7: 1.045,
        8: 1.048,
        9: 1.051,
        10: 1.054,
    },
    "intermediate_2": {
        4: 2.518,
        5: 2.526,
        6: 2.534,
        7: 2.542,
        8: 2.550,
        9: 2.558,
        10: 2.566,
    },
    "exceeding": {
        4: 3.980,
        5: 3.992,
        6: 4.004,
        7: 4.016,
        8: 4.028,
        9: 4.041,
        10: 4.054,
    },
}

TARIFA_1F_NON_SUMMER_RATES = {
    "basic": {11: 1.144, 12: 1.148, 1: 1.110, 2: 1.113, 3: 1.116},
    "intermediate_1": {11: 1.389, 12: 1.393, 1: 1.349, 2: 1.353, 3: 1.357},
    "intermediate_2": {11: 0.00, 12: 0.00, 1: 0.00, 2: 0.00, 3: 0.00},
    "exceeding": {11: 4.067, 12: 4.080, 1: 3.944, 2: 3.956, 3: 3.968},
}

TARIFA_1F_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 300},
    "intermediate_1": {"min_kwh": 301, "max_kwh": 1200},
    "intermediate_2": {"min_kwh": 1201, "max_kwh": 2500},
    "exceeding": {"min_kwh": 2501, "max_kwh": None},
}

TARIFA_1F_NON_SUMMER_CONSUMPTION_RANGES = {
    "basic": {"min_kwh": 0, "max_kwh": 75},
    "intermediate_1": {"min_kwh": 76, "max_kwh": 200},
    "intermediate_2": {"min_kwh": None, "max_kwh": None},
    "exceeding": {"min_kwh": 201, "max_kwh": None},
}

# ============================================================================
# Tariff configuration lookup
# ============================================================================
TARIFF_CONFIG = {
    "1": {
        "summer_rates": TARIFA_1_RATES,
        "non_summer_rates": TARIFA_1_RATES,
        "summer_ranges": TARIFA_1_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1_CONSUMPTION_RANGES,
    },
    "1A": {
        "summer_rates": TARIFA_1A_SUMMER_RATES,
        "non_summer_rates": TARIFA_1A_NON_SUMMER_RATES,
        "summer_ranges": TARIFA_1A_SUMMER_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1A_NON_SUMMER_CONSUMPTION_RANGES,
    },
    "1B": {
        "summer_rates": TARIFA_1B_SUMMER_RATES,
        "non_summer_rates": TARIFA_1B_NON_SUMMER_RATES,
        "summer_ranges": TARIFA_1B_SUMMER_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1B_NON_SUMMER_CONSUMPTION_RANGES,
    },
    "1C": {
        "summer_rates": TARIFA_1C_SUMMER_RATES,
        "non_summer_rates": TARIFA_1C_NON_SUMMER_RATES,
        "summer_ranges": TARIFA_1C_SUMMER_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1C_NON_SUMMER_CONSUMPTION_RANGES,
    },
    "1D": {
        "summer_rates": TARIFA_1D_SUMMER_RATES,
        "non_summer_rates": TARIFA_1D_NON_SUMMER_RATES,
        "summer_ranges": TARIFA_1D_SUMMER_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1D_NON_SUMMER_CONSUMPTION_RANGES,
    },
    "1E": {
        "summer_rates": TARIFA_1E_SUMMER_RATES,
        "non_summer_rates": TARIFA_1E_NON_SUMMER_RATES,
        "summer_ranges": TARIFA_1E_SUMMER_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1E_NON_SUMMER_CONSUMPTION_RANGES,
    },
    "1F": {
        "summer_rates": TARIFA_1F_SUMMER_RATES,
        "non_summer_rates": TARIFA_1F_NON_SUMMER_RATES,
        "summer_ranges": TARIFA_1F_SUMMER_CONSUMPTION_RANGES,
        "non_summer_ranges": TARIFA_1F_NON_SUMMER_CONSUMPTION_RANGES,
    },
}
