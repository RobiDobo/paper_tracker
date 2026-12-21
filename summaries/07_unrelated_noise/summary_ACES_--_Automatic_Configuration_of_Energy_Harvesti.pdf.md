# Summary for ACES_--_Automatic_Configuration_of_Energy_Harvesti.pdf

Based solely on the extracted details provided:

### 1. **Core Method**
The paper describes **ACES**, a reinforcement-learning system for automatic configuration of battery-less energy-harvesting sensors.

- **Hardware/application:** Battery-less sensor nodes using BLE 4.2 for communication and light sensing + PIR motion sensing.
- **Electrical characterization:** Performed with a National Instruments USB-6210, including e.g. 199 µA for light sensing + BLE transmission, and 31 µA solar panel current at 200 lux.
- **Environmental logging:** Indoor illuminance was logged from 0 to ≥2000 lux every 5 minutes for 15 days in five locations to model energy availability.
- **Modeling / control:** The measurements were used to model supercapacitor charging and discharging in a reinforcement-learning simulator. Q-learning used discretized illuminance as a state input — along with state-of-charge and weekday/weekend — to adapt duty-cycle control and evaluate PIR motion-event detection.

Location-average illuminances reported in Table 11 to explain sensing-rate and dead-time differences were: Window 3,888–4,518 lux, Conference Room 455–520 lux, Middle Office 281–340 lux, Stairs Access 181–184 lux, and Door 99–117 lux.

### 2. **Main Conclusions**
**No non-ionizing radiation dosimetry results are reported.**

- No methods, data, or results for dose, SAR, irradiance spectrum, power density, RF exposure, or exposure-limit assessment are presented.
- Light/illuminance was measured solely as the energy-harvesting input for duty-cycle adaptation, not as a human-exposure dose metric.
- BLE links are mentioned only as the communication method, with no RF exposure measurements.
- The only radiation-adjacent operational finding noted is node failure at ~60 lux versus normal operation at ~110 lux, reported in the context of energy availability.

### 3. **Limitations / Future Work**
- No limitations or future work related to non-ionizing radiation dosimetry are mentioned in the extracted sections.
- The final extracted section contains only bibliography references [45]–[67] on energy-harvesting sensors, reinforcement learning, and embedded systems, with no dosimetry gaps discussed.