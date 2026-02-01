"""Adds config flow for CFE Electricity Rates."""

from __future__ import annotations

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers import selector

from .const import DEFAULT_BILLING_CYCLE_DAY, DOMAIN, TARIFF_DESCRIPTIONS

CONF_BILLING_CYCLE_DAY = "billing_cycle_day"
CONF_TARIFF = "tariff"


class CFEElectricityRatesFlowHandler(config_entries.ConfigFlow, domain=DOMAIN):
    """Config flow for CFE Electricity Rates."""

    VERSION = 1

    async def async_step_user(
        self,
        user_input: dict | None = None,
    ) -> config_entries.ConfigFlowResult:
        """Handle a flow initialized by the user."""
        _errors = {}
        if user_input is not None:
            tariff = user_input[CONF_TARIFF]
            billing_day = user_input[CONF_BILLING_CYCLE_DAY]
            return self.async_create_entry(
                title=f"CFE Tarifa {tariff} (Day {billing_day})",
                data=user_input,
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_TARIFF,
                        default=(user_input or {}).get(CONF_TARIFF, "1"),
                    ): selector.SelectSelector(
                        selector.SelectSelectorConfig(
                            options=[
                                selector.SelectOptionDict(
                                    value=key,
                                    label=value,
                                )
                                for key, value in TARIFF_DESCRIPTIONS.items()
                            ],
                            mode=selector.SelectSelectorMode.DROPDOWN,
                        ),
                    ),
                    vol.Required(
                        CONF_BILLING_CYCLE_DAY,
                        default=(user_input or {}).get(
                            CONF_BILLING_CYCLE_DAY, DEFAULT_BILLING_CYCLE_DAY
                        ),
                    ): vol.All(vol.Coerce(int), vol.Range(min=1, max=28)),
                },
            ),
            errors=_errors,
            description_placeholders={
                "tariff_info": "Select your CFE tariff based on your region's"
                "temperature."
                "The limit shown is the monthly consumption threshold before"
                "higher rates apply."
            },
        )
