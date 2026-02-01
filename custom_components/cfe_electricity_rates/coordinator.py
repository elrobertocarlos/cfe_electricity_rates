"""DataUpdateCoordinator for CFE Electricity Rates."""

from __future__ import annotations

from datetime import date, datetime, timedelta
from typing import TYPE_CHECKING, Any

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    LOGGER,
    TARIFF_CONFIG,
    TARIFF_SUMMER_MONTHS,
)

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant

    from .data import CFEElectricityRatesConfigEntry


class CFEElectricityRatesDataUpdateCoordinator(DataUpdateCoordinator):
    """Class to manage fetching CFE electricity rate data."""

    config_entry: CFEElectricityRatesConfigEntry

    def __init__(
        self, hass: HomeAssistant, billing_cycle_day: int, tariff: str
    ) -> None:
        """Initialize coordinator."""
        super().__init__(
            hass,
            LOGGER,
            name="CFE Electricity Rates",
            update_interval=timedelta(hours=1),
        )
        self.billing_cycle_day = billing_cycle_day
        self.tariff = tariff
        self.tariff_config = TARIFF_CONFIG[tariff]
        self.summer_months = TARIFF_SUMMER_MONTHS[tariff]

    def _calculate_next_cycle_end_date(self, current_date: date) -> date:
        """Calculate the next billing cycle end date."""
        # If current day is before or equal to cycle day, next end is this month
        if current_date.day <= self.billing_cycle_day:
            # Try to create date with cycle day in current month
            try:
                return date(
                    current_date.year, current_date.month, self.billing_cycle_day
                )
            except ValueError:
                # Day doesn't exist in this month (e.g., Feb 30)
                if current_date.month == 12:
                    next_month = date(current_date.year + 1, 1, 1)
                else:
                    next_month = date(current_date.year, current_date.month + 1, 1)
                return next_month - timedelta(days=1)
        else:
            # Current day is past cycle day, next end is next month
            if current_date.month == 12:
                next_month = 1
                next_year = current_date.year + 1
            else:
                next_month = current_date.month + 1
                next_year = current_date.year

            try:
                return date(next_year, next_month, self.billing_cycle_day)
            except ValueError:
                # Day doesn't exist in next month
                if next_month == 12:
                    following_month = date(next_year + 1, 1, 1)
                else:
                    following_month = date(next_year, next_month + 1, 1)
                return following_month - timedelta(days=1)

    def _is_summer_season(self, month: int) -> bool:
        """Check if the given month is in summer season for this tariff."""
        return month in self.summer_months

    async def _async_update_data(self) -> dict[str, Any]:
        """Update data via date calculations."""
        # Get current date and calculate next cycle end date
        current_date = datetime.now().date()
        cycle_end_date = self._calculate_next_cycle_end_date(current_date)

        # Determine season based on the cycle end date month
        is_summer = self._is_summer_season(cycle_end_date.month)
        season = "summer" if is_summer else "non_summer"

        # Select appropriate rate table and consumption ranges
        if is_summer:
            rate_table = self.tariff_config["summer_rates"]
            consumption_ranges = self.tariff_config["summer_ranges"]
        else:
            rate_table = self.tariff_config["non_summer_rates"]
            consumption_ranges = self.tariff_config["non_summer_ranges"]

        # Get month from cycle end date for rate lookup
        cycle_month = cycle_end_date.month

        # Build data structure for all four tiers
        data: dict[str, Any] = {
            "season": season,
            "cycle_end_date": cycle_end_date.isoformat(),
        }

        for tier in ["basic", "intermediate_1", "intermediate_2", "exceeding"]:
            # Get rate for this tier and month
            rate = rate_table[tier].get(cycle_month, 0.00)

            # Determine if tier is applicable (rate > 0)
            applicable = rate > 0.00

            # Get consumption ranges
            tier_range = consumption_ranges[tier]

            data[tier] = {
                "rate": rate,
                "applicable": applicable,
                "min_kwh": tier_range["min_kwh"],
                "max_kwh": tier_range["max_kwh"],
            }

        return data
