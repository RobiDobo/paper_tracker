# Summary for VCO-CARE__VCO-based_Calibration-free_Analog_Readou.pdf

### 1. Core Method
- Developed a 65 nm VCO-based, calibration-free analog readout for electrodermal activity (EDA), sized 75×340 µm², with 1.2 µW for the VCO and 2.3 µW total power.
- Placed the skin conductance sensor in a resistive divider with a series current-limiting resistor R1.
- Evaluated safety dosimetry by modeling average current density through the skin for a 1 cm² electrode as a function of:
  - VDD = 0.4–1.1 V
  - R1 = 60, 80, 100 kΩ
- Design was constrained to a 10 µA/cm² safety limit and to keeping the sensor voltage below VCO saturation at ~300 mV.
- Validated the readout in simulation on volunteer data.

### 2. Main Conclusions
- **Key dosimetry results:** Increasing VDD or decreasing R1 extended the measurable conductance range but raised current density above the 10 µA/cm² limit.
- Selected configuration: **R1 = 80 kΩ, VDD = 0.8 V**
  - Maintains **7.3 µA/cm²** for a 1 cm² electrode, within the safety limit
  - Enables measurement up to **20 µS**, covering a 0–20 µS range
  - Balances sensitivity and range while keeping skin electrode current density safe
- In simulation, the readout reproduced a 200 mVpp stress response with 40 pS sensitivity and <0.0025% relative error.
- No radiation dose measurements are reported; dosimetry-relevant safety is handled by electrical current-density modeling and the design choice above.

### 3. Limitations / Future Work
- No radiation dose measurements are reported in the extracted details.
- Safety is addressed by modeling and design choice, rather than by measurement.
- Validation described is simulation on volunteer data only; no hardware measurement results are provided in the extracted details.
- No explicit future work is stated in the extracted details.