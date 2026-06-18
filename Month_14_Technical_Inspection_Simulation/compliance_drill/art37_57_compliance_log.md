# Shell Art. 37 & 57 Compliance Inspection Sheet

## 1. Emergency Stop (Art. 37 Compliance)
- **Criterion:** Activating E-Stop must physically isolate the battery from the propulsion system.
- **Verification:** Multimeter reading across VESC input power drops to 0V.
- **Pass Time:** < 100ms.

## 2. BMS Safety (Art. 57 Compliance)
- **Criterion:** The battery management system must trip the contactor on cell over-voltage, cell under-voltage, or cell over-temperature.
- **Verification:** Simulate UV error code from BMS. Contactor opens automatically.
