# Summary for The_ArduSiPM_a_compact_trasportable_Software_Hardw.pdf

### 1. **Core Method**: What did they do?

The paper presents **ArduSiPM**, a compact transportable readout system for SiPM-coupled scintillators for particle detection — not a dosimeter design with dose calibration.

- **Platform:** Arduino DUE (SAM3X8E) + custom shield
- **Bias supply:** Temperature-compensated 30–100 V for SiPM operation
- **Front-end chain:** Fast preamplifier, 7 ns programmable discriminator, 1 µs peak-hold
- **Digitization:** 12-bit, 1 MSPS ADC
- **Timing/counting:** 25 ns timer-counter for timestamping and rate counting over fixed acquisition windows, default 1 s (counts = frequency)
- **Acquisition:** Per-pulse relative time (≤25 ns precision) and 12-bit amplitude stored via interrupt/buffer, with negligible dead time claimed
- **Control/power:** Remote control via Wi-Fi/TCP-IP; >10 h Li-polymer battery operation in the envisioned application
- **Validation/demonstrations:**
  - Analog-chain linearity validated by calibration-pulse ADC readout
  - Sr-90 spectrum acquired with BC408 coupled to SensL MicroSL10035-X18 SiPM (35 µm pixels, 576 pixels)
  - 10×10 mm BC408 used as CERN UA9 beam monitor/trigger for spot and time-profile measurement
  - For radioguided surgery: p-terphenyl scintillator (30,000 photons/MeV, low-density, gamma-transparent) coupled to SiPM, detecting tens of photons from Y-90 beta particles as a portable PMT replacement

### 2. **Main Conclusions**: What were the key dosimetry results?

**None.** Part 1 contains **no non-ionizing or ionizing dosimetry results** — no dose, dose rate, dose equivalent, calibration factor, or dose-response data are reported.

The conclusions are engineering/performance only:

- Good/very good analog linearity
- Maximum rates of about **20 MHz in rate-only mode, 4–6 kHz with amplitude, and 1–2 kHz with arrival time**
- Feasibility of a compact, transportable SiPM readout as a portable alternative to PMT systems

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?

No explicit author-stated limitations or future-work items, and no dosimetric validation, are included in the extracted details.

Gaps evident from the content:

- No dosimetry calibration, traceability, energy/angular dependence, dose linearity, or uncertainty assessment
- Demonstrations limited to a Sr-90 spectrum, CERN UA9 beam monitoring/triggering, and the Y-90 radioguided-surgery concept — not dosimetric commissioning
- Throughput trade-off: rate capability drops from ~20 MHz (rate-only) to 1–6 kHz when amplitude and/or timestamp information is recorded