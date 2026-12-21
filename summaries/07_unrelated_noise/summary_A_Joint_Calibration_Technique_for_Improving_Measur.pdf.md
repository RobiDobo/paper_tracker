# Summary for A_Joint_Calibration_Technique_for_Improving_Measur.pdf

## 1. Core Method
The authors developed a **joint V–I probe calibration technique** for RF atmospheric-pressure plasma jets (APPJs). They used:

- A **shielded adapter box** with known test loads:  
  \(Z_d = 50\,\Omega + j\omega C_d\), with \(C_d = 15\text{–}83\,\text{pF}\).
- A synchronized setup that independently measures “true” voltage and current, separate from the V–I probes.
- An **FFT-based alias-correction algorithm** using **2028 samples at 2.5 GS/s**.
- A **12-bit, 2.5 GS/s oscilloscope** in averaging mode (~256 samples).
- Complex calibration constants to correct probe amplitude and phase errors near \(90^\circ\), including cable-phase effects (~4.5 cm cable ≈ \(1^\circ\) at 13.56 MHz) and probe-placement gaps.

For the Tektronix P6015A voltage probe and Lecroy CP031A current probe, they obtained:

\[
C_V = 0.90 \angle -77.35^\circ,\qquad
C_I = 1.47 \angle -71.65^\circ.
\]

The method ties the voltage and current probes together by comparing each to independently known true signals, eliminating the \(>90^\circ\) systematic phase error seen with uncalibrated probes.

## 2. Main Conclusions
Post-calibration APPJ measurements gave accurate phase relationships, RMS amplitudes, average RF power, complex plasma impedance, and harmonic spectra. Key dosimetry results:

- Calibrated probes produced **consistent average power estimates** \(P_{av}\) that differed markedly from the generator-reported input power \(P_{in}\).
- The derived APPJ input impedance \(Z_p\) was **predominantly capacitive**, with a resistive component that increased with delivered power.
- Specific measured impedances:
  - Helium:  
    \[
    Z_p \approx 93.6 - j1139\,\Omega,\quad P_{av}\approx 9.8\,\text{W}
    \]
  - Argon:  
    \[
    Z_p \approx 81.5 - j1173\,\Omega,\quad P_{av}\approx 7.7\,\text{W}
    \]

The technique resolves phase shifts up to ~\(90^\circ\) without overshoot and enables reliable estimates of RF power, gas-flow rates, and other discharge parameters.

## 3. Limitations / Future Work
The supplied extracted details **do not explicitly state author-identified limitations or future work**. Therefore, no author-stated gaps can be summarized without speculation.

Implicit constraints from the described method include:

- Calibration constants are **probe-specific** and depend on the shielded adapter/known-load calibration.
- The method requires a **high-speed digitizing oscilloscope**, averaging, and FFT alias correction.
- The demonstrated measurements are at **13.56 MHz** and for specific APPJ/probe configurations; broader frequency/probe generality is not established in the provided excerpt.

**DOI:** 10.1063/5.0124816