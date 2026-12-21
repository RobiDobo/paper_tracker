# Summary for A_Self-Calibrating_SDR_for_High_Fidelity_Beam-_and.pdf

Based solely on the extracted details provided:

### 1. Core Method
A 3.0–3.5 GHz self-calibrating SDR for high-fidelity beam/null-forming.

- Uses a directionally coupled reference transmitter and per-channel FIR filters to estimate and correct timing, phase, and gain mismatches between channels.
- Self-calibration is performed by QPSK-pilot correlation and an N-point IDFT matched-filter peak search to estimate per-channel timing ($\tau_m$) and phase ($\phi_m$) offsets.
- Performance is evaluated via normalized beampatterns and the average nulling ratio $\bar{Q}$ for a beam at $\theta_0 = 25^\circ$ and a null at $\theta_1 = 0^\circ$.

### 2. Main Conclusions
**Key dosimetry results: None.**

This section reports no non-ionizing radiation dosimetry methods, data, or results — no SAR, incident power density, or field-strength exposure assessments are reported.

The reported technical results instead are:

- A null depth of ~30 dB requires calibration errors within $\pm0.5$ dB and $\pm5^\circ$.
- **Simulation** ($N=1024$, $M=8$, $\sigma^2=10^{-6}$): $\bar{Q}$ improves from 7.63 dB to **-35.08 dB** with two-stage calibration, versus -11.49 dB with one-stage calibration.
- **Experiment** ($M=7$, 200 active subcarriers): $\bar{Q}$ improves from -13.12 dB to **-45.85 dB** (SD: -13.89 to -50.33 dB).

### 3. Limitations / Future Work
No explicit limitations or future work are stated in the extracted details provided. The only constraint noted is the stringent calibration accuracy requirement ($\pm0.5$ dB, $\pm5^\circ$) needed to achieve ~30 dB null depth.