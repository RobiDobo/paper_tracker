# Summary for i-CardiAx__Wearable_IoT-Driven_System_for_Early_Se.pdf

**1. Core Method: What did they do?**

- Developed a wearable IoT system for continuous vital-sign sensing, including heart rate (HR) and respiratory rate (RR).
- Used PPG optical emitters driven by an IS31FL3194 LED driver.
- Implemented on-board processing on an ARM Cortex-M33, with DSP tasks scheduled every 2 s for HR and 30 s for RR.
- Used Bluetooth Low Energy (BLE) communication, with BLE TX period of 1 s.
- Characterized electrical power consumption using a Nordic Power Profiler Kit II, with currents up to ~6 mA.
- Validated HR/RR accuracy in 10 seated subjects against Polar H10 and GIMA cuff reference devices.

**2. Main Conclusions: What were the key dosimetry results?**

- **No non-ionizing radiation dosimetry results are reported.** No SAR, power density, field strength, EIRP, transmit power (dBm), antenna parameters, exposure distances, optical irradiance/fluence, duty-cycle dosimetry, or exposure-limit/compliance assessments are provided for the BLE radio or the PPG optical emitters.
- The only related data are electrical power profiling for battery-lifetime estimation:
  - Sleep power: 0.152 mW
  - Average power for always-on sensing, processing, and BLE transmission: 0.77 mW, estimated to give ~2 weeks' operation from a 100 mAh battery
  - BLE advertising: 1 s period, 2.8 mW, 14 µJ
  - 1-byte BLE transmission: 1.39 mW, 20.9 µJ every 2 min
- Vital-sign validation results were:
  - RR error: −0.119 ± 0.7 brpm (R² = 0.82)
  - HR error: 0.829 ± 2.8 bpm

**3. Limitations / Future Work: What are the gaps mentioned by the authors?**

- No dosimetry methods, exposure data, or compliance assessments are reported in the extracted sections.
- Missing information includes: BLE transmit power, antenna characteristics, SAR / field strength / power density, exposure distances, PPG optical irradiance/fluence and duty cycle, and comparison to exposure limits.
- RF and optical components are described only in electrical terms — BLE communication and PPG LED driving for power profiling — not for non-ionizing radiation exposure assessment.