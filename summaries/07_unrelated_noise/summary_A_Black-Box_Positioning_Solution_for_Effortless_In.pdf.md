# Summary for A_Black-Box_Positioning_Solution_for_Effortless_In.pdf

Based on the extracted details, this is a pedestrian positioning paper, not a non-ionizing radiation dosimetry study.

**1. Core Method**: What did they do?
They developed and tested a PDRS black-box pedestrian dead-reckoning module. The hardware uses an ESP32 MCU with a BMI270 IMU and BME280 barometer, with onboard sensor fusion via I²C/SPI/UART and FreeRTOS firmware. Experiments evaluated pedestrian dead-reckoning positioning performance, including step detection, distance, loop-closure, latency, power consumption, and thermal performance. No dosimetry methods were used.

**2. Main Conclusions**: What were the key dosimetry results?
There are **no dosimetry results** in this paper — no SAR, non-ionizing radiation exposure, or field-strength measurements for the mentioned BLE, WiFi, or LTE device.

The quantitative results reported are positioning metrics only:
- 0.16% step detection error
- 1.87% distance / travel distance error
- 3.5 m loop-closure error
- 2.5 ms latency
- 52.35 mA consumption

**3. Limitations / Future Work**: What are the gaps mentioned by the authors?
The provided extracts contain no dosimetry-related limitations or future work, as dosimetry is out of scope for the paper. No specific author-stated limitations or future-work items are listed in the extracted conclusion/bibliography section.