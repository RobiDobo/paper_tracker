# Summary for Mentaid_OS__a_declarative_architecture_for_wearabl.pdf

Based solely on the provided excerpts:

### 1. Core Method: What did they do?

The paper validates the Mentaid OS firmware/scheduling architecture on an nRF5340 bench wearable, with no participants.

* **Sensing:** 200 Hz electrodermal activity (EDA) and photoplethysmography (PPG) recording, with firmware scheduling and record-rate checks.
* **Electrochemical Impedance Spectroscopy (EIS):** AD5941 sweeps from 1–100 kHz on an RC network / test load, marked on a combined schedule. Sweeps used 15 mV peak-to-peak excitation, no DC bias, at 41 logarithmically spaced frequencies, compared with a Keysight E4980AL LCR meter at 5.3 mV RMS.
* **Iontophoresis actuation:** Set to 500 µA for 30 s into a 5.496 kΩ resistor test load. The actuation includes its own timed stop, so stimulation does not depend on a scheduled stop, and a current-acceptance policy.
* **Combined schedule test:** A combined schedule of electrodermal/optical sensing, impedance sweeps, and iontophoresis into a test load completed 42 of 42 actions.

No on-skin testing was performed; testing was limited to isolated resistors / RC networks.

### 2. Main Conclusions: What were the key dosimetry results?

**None.** No non-ionizing radiation dosimetry methods, exposure quantities, or quantitative dosimetry results are reported.

Specifically, there are no measurements or calculations of:
- SAR
- Incident power density
- Electric or magnetic field strength / exposure
- Optical irradiance
- Current density or charge dose

No dose or safety-limit results are given.

The only dose-relevant quantitative values reported are device-reported actuation parameters, not independently measured exposure:
- Iontophoresis reported by the device at 501.0 ± 0.4 µA into a 5.496 kΩ load, for a 500 µA, 30 s setpoint. The current was not measured independently.
- EIS excitation parameters as listed above, with no electrical or optical dose parameters reported.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

The excerpts identify a complete absence of dosimetry assessment:

* **Bench-only validation:** Testing on isolated resistors/RC networks rather than skin, and with no participants.
* **No specified dose parameters:** The combined schedule reports no dose parameters for iontophoresis, EIS, EDA, or PPG.
* **No independent verification:** Iontophoresis current is device-reported only.
* **No exposure assessment:** SAR, field, power density, and optical irradiance were neither measured nor calculated, and no comparison to exposure limits was made.
* **Bibliography-only coverage:** Optical wearable references are cited by title only, with no irradiance or exposure-limit data presented.

In short, the sections validate scheduling and bench actuation/sensing functionality, but provide no dosimetry methods or results to support safety or dose conclusions.