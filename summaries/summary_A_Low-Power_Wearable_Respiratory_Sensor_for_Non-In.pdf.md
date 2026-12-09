# Summary for A_Low-Power_Wearable_Respiratory_Sensor_for_Non-In.pdf

Based solely on the extracted details provided, the paper reports **no non-ionizing radiation dosimetry methods, data, or results** — no SAR, field-strength, power-density, transmit-power, duty-cycle, or exposure-limit assessment.

### 1. Core Method: What did they do?

**Device:**
- Passive piezoresistive Force Sensing Resistor (FSR) in a 10 kΩ voltage divider as a belt-mounted respiratory sensor at the upper abdomen.
- Arduino prototype at 5 V; custom PCB version uses a 1.8 V regulated rail from an LM3670 buck converter (>90% efficiency), 1.7–3.6 V supply.
- Custom Bluetooth Low Energy board, 2.5 × 2.5 cm PCB with nRF52832 MCU and Johanson 2450AT18B100E chip antenna via an on-PCB matching network.
- Low-rate telemetry: 17.5 ms BLE packet interval carrying eight 14-bit ADC samples (~7.31 kbps payload).

**Respiratory / stress-decoding study:**
- Study in 12 participants using mental arithmetic and Stroop tasks, with an exploratory cold-pressor condition.
- Post-task stress questionnaire used for binary phase labeling.
- 28 respiratory features extracted; best model used six time-domain features with a one-hidden-layer neural network for binary stress classification.
- Historical comparison table with prior stress-detection studies, and reporting of representative waveforms and motion artifacts.

### 2. Main Conclusions: What were the key dosimetry results?

**None reported.**

- No quantitative RF dosimetry is given for the 2.4 GHz BLE radio: no transmit power, average radiated power, duty-cycle exposure metric, SAR, E/H-field strength, or incident power density.
- No antenna-to-body distance is specified, despite the belt-mounted PCB position at the upper abdomen.
- No comparison to exposure limits is performed. The radio/antenna are mentioned only via datasheet references and qualitative operating parameters above.

The reported performance conclusions are physiological/classification-related, not dosimetric:
- Clear respiratory waveforms across postures, ~500 mV normal-breathing swings.
- Exploratory ~20% amplitude increase during cold-pressor.
- Best binary classification accuracy of 88.0%.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

The extracted sections do not present dosimetry results or a dosimetry assessment plan. The gaps identified from the extraction are:

- **Missing RF exposure parameters:** transmit power, packet duration/true duty cycle, average power, antenna-to-body spacing, and near-field coupling are not specified.
- **Missing exposure metrics:** no SAR, power-density, or field-strength measurements/calculations, and no evaluation against limits.
- **Study limitations noted in content:** small exploratory sample (n=12), motion artifacts observed, and cold-pressor finding described as exploratory only.

In short, low-power operation is inferred qualitatively from the low data-rate BLE design and >90% efficient 1.8 V regulator, but this is not a substitute for a reported dosimetry assessment.