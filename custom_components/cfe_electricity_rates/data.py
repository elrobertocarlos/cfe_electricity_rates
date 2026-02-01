"""Custom types for CFE Electricity Rates."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .coordinator import CFEElectricityRatesDataUpdateCoordinator


type CFEElectricityRatesConfigEntry = ConfigEntry[CFEElectricityRatesData]


@dataclass
class CFEElectricityRatesData:
    """Data for the CFE Electricity Rates integration."""

    coordinator: CFEElectricityRatesDataUpdateCoordinator
    integration: Integration
