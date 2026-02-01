# CFE Electricity Rates

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/custom-components/hacs)

A Home Assistant integration that provides real-time electricity rates for Mexico's CFE (Comisión Federal de Electricidad) residential tariffs.

## Features

- 🇲🇽 **All 7 CFE Residential Tariffs**: Tarifa 1, 1A, 1B, 1C, 1D, 1E, and 1F
- 📊 **4-Tier Rate Structure**: Basic, Intermediate 1, Intermediate 2, and Exceeding consumption tiers
- 🌡️ **Seasonal Rates**: Automatic switching between summer and non-summer rates
- 📅 **Billing Cycle Tracking**: Configure your specific billing cycle day (1-28)
- 🔄 **Automatic Updates**: Rates update hourly based on your billing cycle
- 📈 **2026 Official Rates**: Uses pre-calculated rates from SHCP (Secretaría de Hacienda)

## Supported Tariffs

| Tariff | Temperature | Consumption Limit | Summer Period |
|--------|-------------|-------------------|---------------|
| **1**  | < 25°C      | 250 kWh          | None          |
| **1A** | 25°C        | 300 kWh          | May - Oct     |
| **1B** | 28°C        | 400 kWh          | May - Oct     |
| **1C** | 30°C        | 850 kWh          | May - Oct     |
| **1D** | 31°C        | 1,000 kWh        | May - Oct     |
| **1E** | 32°C        | 2,000 kWh        | Apr - Oct     |
| **1F** | 33°C        | 2,500 kWh        | Apr - Oct     |

## Installation

### HACS (Recommended)

1. Open HACS in your Home Assistant instance
2. Click on "Integrations"
3. Click the three dots in the top right corner
4. Select "Custom repositories"
5. Add this repository URL: `https://github.com/elrobertocarlos/cfe_electricity_rates`
6. Select category "Integration"
7. Click "Add"
8. Search for "CFE Electricity Rates"
9. Click "Download"
10. Restart Home Assistant

### Manual Installation

1. Copy the `custom_components/cfe_electricity_rates` folder to your Home Assistant `custom_components` directory
2. Restart Home Assistant

## Configuration

1. Go to **Settings** → **Devices & Services**
2. Click **+ Add Integration**
3. Search for **CFE Electricity Rates**
4. Select your tariff from the dropdown (based on your region's temperature)
5. Enter your billing cycle day (1-28, found on your CFE bill)
6. Click **Submit**

### Multiple Entries

You can add multiple entries if you want to track different billing cycles or tariffs. Each entry will create a separate device with its own set of sensors.

## Sensors

Each configuration creates 4 sensors representing the consumption tiers:

### 1. CFE Basic Rate
- **Unit**: MXN/kWh
- **Description**: Lowest consumption tier rate
- **Attributes**:
  - `applicable`: Whether this tier applies in current season
  - `season`: Current season (summer/non_summer)
  - `cycle_end_date`: Next billing cycle end date
  - `min_kwh`: Minimum kWh for this tier
  - `max_kwh`: Maximum kWh for this tier

### 2. CFE Intermediate 1 Rate
- **Unit**: MXN/kWh
- **Description**: First intermediate consumption tier
- **Attributes**: Same as Basic Rate

### 3. CFE Intermediate 2 Rate
- **Unit**: MXN/kWh
- **Description**: Second intermediate tier (only applicable for Tarifa 1C-1F during summer)
- **Attributes**: Same as Basic Rate
- **Note**: Shows `applicable: false` when not used by your tariff/season

### 4. CFE Exceeding Rate
- **Unit**: MXN/kWh
- **Description**: Highest consumption tier (penalty rate)
- **Attributes**: Same as Basic Rate

## Usage Examples

### Calculate Your Bill

Use template sensors to calculate your estimated bill based on consumption:

\`\`\`yaml
template:
  - sensor:
      - name: "CFE Estimated Bill"
        unit_of_measurement: "MXN"
        state: >
          {% set consumption = states('sensor.energy_consumed') | float %}
          {% set basic_rate = states('sensor.cfe_basic_rate') | float %}
          {% set basic_max = state_attr('sensor.cfe_basic_rate', 'max_kwh') %}
          {% set int1_rate = states('sensor.cfe_intermediate_1_rate') | float %}
          {% set int1_max = state_attr('sensor.cfe_intermediate_1_rate', 'max_kwh') %}
          
          {% if consumption <= basic_max %}
            {{ (consumption * basic_rate) | round(2) }}
          {% elif consumption <= int1_max %}
            {{ ((basic_max * basic_rate) + ((consumption - basic_max) * int1_rate)) | round(2) }}
          {% else %}
            {# Add logic for higher tiers #}
          {% endif %}
\`\`\`

### Track Rate Changes

Create automations to notify when rates change seasons:

\`\`\`yaml
automation:
  - alias: "CFE Rate Season Changed"
    trigger:
      - platform: state
        entity_id: sensor.cfe_basic_rate
        attribute: season
    action:
      - service: notify.mobile_app
        data:
          title: "CFE Rates Updated"
          message: "Season changed to {{ state_attr('sensor.cfe_basic_rate', 'season') }}"
\`\`\`

### Energy Dashboard Integration

Add rate sensors to your Energy Dashboard for cost tracking:

1. Go to **Settings** → **Dashboards** → **Energy**
2. Under "Grid consumption", click "Add consumption"
3. Select your energy meter
4. For "Use an entity tracking the total costs", select `sensor.cfe_basic_rate` (or create a template sensor that selects the appropriate tier based on consumption)

## Tariff Selection Guide

Your CFE tariff is determined by your region's minimum summer temperature. Check your CFE bill or use this guide:

- **Tarifa 1**: Mexico City, Toluca, Puebla, Querétaro (coolest climates)
- **Tarifa 1A-1D**: Various temperate regions (25-31°C)
- **Tarifa 1E**: Mexicali, parts of Sonora (32°C)
- **Tarifa 1F**: La Paz, Cabo San Lucas, Baja California Sur (33°C, hottest)

## Understanding Consumption Tiers

CFE uses progressive pricing where higher consumption pays more per kWh:

**Example: Tarifa 1F in Summer**
- **Basic (0-300 kWh)**: ~0.84 MXN/kWh
- **Intermediate 1 (301-1,200 kWh)**: ~1.04 MXN/kWh
- **Intermediate 2 (1,201-2,500 kWh)**: ~2.53 MXN/kWh
- **Exceeding (2,501+ kWh)**: ~4.00 MXN/kWh

Staying within your tariff's limit (shown in the configuration UI) helps you avoid the high-consumption DAC tariff penalty.

## Rate Updates

This integration uses the official 2026 CFE rates published by SHCP. Rates include the monthly adjustment factor (1.00311) and increase approximately 3.8% throughout the year.

**Note**: CFE typically updates rates in January each year. This integration will need to be updated when 2027 rates are published.

## Troubleshooting

### "Tariff not configured" Error

If you see this error after updating, you need to reconfigure the integration:
1. Go to **Settings** → **Devices & Services**
2. Find "CFE Electricity Rates"
3. Click the three dots → **Delete**
4. Re-add the integration and select your tariff

### Sensors Show "Unavailable"

- Check Home Assistant logs for errors
- Verify your billing cycle day is between 1-28
- Restart Home Assistant

### Wrong Rates Displayed

- Verify you selected the correct tariff for your region
- Check that the current date/season is correct
- Confirm your billing cycle day matches your CFE bill

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Support

- **Issues**: [GitHub Issues](https://github.com/elrobertocarlos/cfe_electricity_rates/issues)
- **Discussions**: [GitHub Discussions](https://github.com/elrobertocarlos/cfe_electricity_rates/discussions)

## Disclaimer

This integration provides rate information based on official CFE publications. It is not affiliated with or endorsed by CFE. Always verify rates and calculations with your official CFE bill.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Rate data sourced from [CFE Official Tariffs](https://app.cfe.mx/Aplicaciones/CCFE/Tarifas/TarifasCRE/Casa/Casa.aspx)
- 2026 rates from [AppCFEContigo.com.mx](https://appcfecontigo.com.mx/cfe-tarifas/)

---

**Made with ❤️ for the Home Assistant Mexico community**
