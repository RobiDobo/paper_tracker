# Summary for Design_and_Implementation_of_a_Complete_Wearable_S.pdf

Based on the extracted details, this paper does not present a non-ionizing radiation dosimetry study.

1. **Core Method**: What did they do?
- Designed a wearable smart insole for diabetic foot monitoring, not for radiation exposure assessment.
- Characterized plantar pressure sensors — Velostat (0.172–5.25 kg), FSR (0–10 kg, hysteretic), and piezoelectric — and thermistors for plantar temperature.
- Selected **16 FSR-402 sensors** (~126.7 mm² active area, 10 kΩ voltage divider) and **8 NTC thermistors** for gait pressure/temperature mapping in 12 subjects at 40 Hz.
- Calibrated pressure assuming 80–600 kPa peaks, corresponding to 10–76 N (1.03–7.75 kg) on the FSR-402's 126.677 mm² active area.
- Calibrated thermistors over 20–50°C using an exponential Resistance–Temperature fit R=24710·e^(−0.036T), R²=0.996, inverted via the ESP32 12-bit ADC voltage-divider equation.
- Implemented ESP32/TinyPICO MCU, Li-Po power supply, and insole enclosure design, with BLE selected over Wi-Fi/ZigBee.
- Multiplexed the 16 FSR and 8 temperature channels (16:1 and 8:1) into a ~119-byte BLE v4.2 packet (<251-byte limit). BLE transmission at ~5 V drew 0.05–0.14 A, implying ~12 h operation from a 4.81 Wh battery.

2. **Main Conclusions**: What were the key dosimetry results?
- **None.** No non-ionizing radiation dosimetry methods, data, or results are presented — no SAR, power density, E/H-field measurements, or exposure compliance assessment.
- The only RF parameters cited are for range/power context only: Bluetooth transmit power of 0 dBm with 2 dBi antennas used for a 17–23 m nominal (~15 m measured) range estimate, and general BLE protocol values of -20 to +20 dBm, typically +4 dBm (nRF52832) to +8 dBm (nRF52840). These are not presented as dosimetry results.

3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
- No dosimetry limitations or future work are reported in the extracted sections, because no radiation exposure evaluation was performed.
- The references [21]–[46] cover only plantar-pressure sensing, diabetic foot thermography, and BLE hardware, with no dosimetry methodology described.