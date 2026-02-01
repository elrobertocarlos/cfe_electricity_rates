"""Sensor platform for CFE Electricity Rates."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription

from .entity import CFEElectricityRatesEntity

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from .coordinator import CFEElectricityRatesDataUpdateCoordinator
    from .data import CFEElectricityRatesConfigEntry

ENTITY_DESCRIPTIONS = (
    SensorEntityDescription(
        key="basic",
        name="CFE Basic Rate",
        icon="mdi:lightning-bolt",
        native_unit_of_measurement="MXN/kWh",
        suggested_display_precision=3,
    ),
    SensorEntityDescription(
        key="intermediate_1",
        name="CFE Intermediate 1 Rate",
        icon="mdi:lightning-bolt",
        native_unit_of_measurement="MXN/kWh",
        suggested_display_precision=3,
    ),
    SensorEntityDescription(
        key="intermediate_2",
        name="CFE Intermediate 2 Rate",
        icon="mdi:lightning-bolt",
        native_unit_of_measurement="MXN/kWh",
        suggested_display_precision=3,
    ),
    SensorEntityDescription(
        key="exceeding",
        name="CFE Exceeding Rate",
        icon="mdi:lightning-bolt",
        native_unit_of_measurement="MXN/kWh",
        suggested_display_precision=3,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,  # noqa: ARG001 Unused function argument: `hass`
    entry: CFEElectricityRatesConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the sensor platform."""
    async_add_entities(
        CFEElectricityRatesSensor(
            coordinator=entry.runtime_data.coordinator,
            entity_description=entity_description,
        )
        for entity_description in ENTITY_DESCRIPTIONS
    )


class CFEElectricityRatesSensor(CFEElectricityRatesEntity, SensorEntity):
    """CFE Electricity Rates Sensor class."""

    def __init__(
        self,
        coordinator: CFEElectricityRatesDataUpdateCoordinator,
        entity_description: SensorEntityDescription,
    ) -> None:
        """Initialize the sensor class."""
        super().__init__(coordinator)
        self.entity_description = entity_description
        self._attr_unique_id = (
            f"{coordinator.config_entry.entry_id}_{entity_description.key}"
        )

    @property
    def native_value(self) -> float | None:
        """Return the native value of the sensor."""
        tier_data = self.coordinator.data.get(self.entity_description.key)
        if tier_data:
            return tier_data.get("rate")
        return None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return additional state attributes."""
        tier_data = self.coordinator.data.get(self.entity_description.key, {})
        return {
            "applicable": tier_data.get("applicable", False),
            "season": self.coordinator.data.get("season"),
            "cycle_end_date": self.coordinator.data.get("cycle_end_date"),
            "min_kwh": tier_data.get("min_kwh"),
            "max_kwh": tier_data.get("max_kwh"),
        }
