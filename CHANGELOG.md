# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-01

### Added
- Initial release of CFE Electricity Rates integration
- Support for all 7 CFE residential tariffs (1, 1A, 1B, 1C, 1D, 1E, 1F)
- 4-tier rate structure sensors (Basic, Intermediate 1, Intermediate 2, Exceeding)
- Automatic seasonal rate switching (summer/non-summer)
- Configurable billing cycle day (1-28)
- Pre-calculated 2026 official rates from SHCP
- Tariff-specific summer periods
- Multiple entry support for different billing cycles
- Unique ID generation per sensor to prevent conflicts
- Device information with dynamic tariff display
- Rate applicability tracking per tier and season
- Consumption range attributes for each tier
- Next billing cycle end date tracking
- Hourly automatic rate updates
- English translations
- Spanish translations
- Comprehensive README documentation
- Configuration flow with tariff selection dropdown
- Helpful tariff selection guidance in UI

### Fixed
- Unique ID conflicts when creating multiple sensors
- Device showing as "Unnamed device"
- Configuration flow allowing duplicate entries

[1.0.0]: https://github.com/elrobertocarlos/cfe_electricity_rates/releases/tag/v1.0.0
