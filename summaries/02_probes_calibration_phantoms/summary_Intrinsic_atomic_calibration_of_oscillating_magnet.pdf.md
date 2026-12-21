# Summary for Intrinsic_atomic_calibration_of_oscillating_magnet.pdf

### 1. Core Method

- **Sensor:** Cs double-resonance RF-OPM in a paraffin-coated cell inside mu-metal shielding.
  - Pump: 852.34 nm
  - Probe: 894.59 nm
  - Readout: Faraday polarimetry

- **Intrinsic absolute calibration:** Obtain absolute ULF/VLF $B_{RF}$ dosimetry from RF saturation broadening, without an external reference magnetometer and without coil-geometry corrections.

- **Model:** Fit the Bloch-equation linewidth/amplitude with saturation parameter
  $$ S = \Omega_{RF}/\Gamma, \qquad \Omega_{RF}=\gamma B_{RF}/2 $$
  calibrating $B_{RF}$ directly against the Cs gyromagnetic ratio $\gamma$.

- **Global fit:** $50 \times 10 \times 10$ fit varying:
  - RF detuning: 50 points over 180 Hz
  - RF current: 20–160 $\mu$A in 10 steps
  - Static field / Larmor frequency: 300 Hz–20 kHz in 10 steps of 1970 Hz
  
  including spin-exchange broadening correction.

### 2. Main Conclusions

- **Demonstrated range:** 300 Hz–20 kHz, 0.73–5.80 nT (20–160 $\mu$A).
- **Saturation onset:** $\sim$2.19 nT, $S \approx 0.92$, requiring the Bloch saturation model rather than a linear readout.
- **Spin-exchange-corrected global fit:**
  - $C_{RF} = 36.49 \pm 0.09$ nT/mA
  - $C_{B0} = 65.8041 \pm 0.0003$ nT/mA
  - $\Gamma_1 = 5.14 \pm 0.04$ Hz
  - $M_0 = 0.551 \pm 0.001$ V
- **Validation:** Fitted RF coil factor $\sim$36 nT/mA matched the geometric prediction, confirming intrinsic calibration.
- **Sensitivity:** Calibrated broadband sensitivity of $15\ \text{fT}/\sqrt{\text{Hz}}$, compared with an $11\ \text{fT}/\sqrt{\text{Hz}}$ photon shot-noise limit at 125 $\mu$W probe power.
- **Application:** Reliable above 100 Hz for ULF/VLF magnetic dosimetry, e.g. magnetic induction tomography.

### 3. Limitations / Future Work

- **Optical-noise limited:** Achieved $15\ \text{fT}/\sqrt{\text{Hz}}$ vs. $11\ \text{fT}/\sqrt{\text{Hz}}$ photon shot-noise limit — not yet photon-limited.
- **Frequency floor:** Reliable above 100 Hz; demonstrated from 300 Hz upward, with no established performance below 100 Hz in the extracted details.
- **Nonlinear response:** Saturation above $\sim$2.19 nT and spin-exchange broadening must be modelled in the Bloch fit.
- **Limited demonstrated field range:** 0.73–5.80 nT only.

The trailing bibliography refs. 4–7 cited in the source excerpt — on material-defect and electromagnetic induction imaging and hybrid DC/RF sensing — contains no additional dosimetry methods, data, or results beyond the details above.