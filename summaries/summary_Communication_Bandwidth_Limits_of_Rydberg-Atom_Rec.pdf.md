# Summary for Communication_Bandwidth_Limits_of_Rydberg-Atom_Rec.pdf

### 1. Core Method: What did they do?

This is a room-temperature Cs Rydberg-atom communications receiver study, relevant to non-ionizing dosimetry only insofar as it uses traceable RF electrometry. No dosimetry exposure measurement is performed.

**Atomic sensor and heterodyne scheme**
- Cs vapor cell, 25 mm diameter × 45 mm length, room temperature
- Rydberg transition $|50D_{5/2}, m_J=1/2\rangle \leftrightarrow |51P_{3/2}, m_J=1/2\rangle$ at **5709 MHz**, $n=50$
- Heterodyne EIT / Autler-Townes transduction: a strong local-oscillator (LO) RF field and a weaker signal RF field produce an optical beat note on the probe transmission
- Co-polarized probe/coupling beams: 56 µW / 130 mW, 140 / 130 µm FWHM diameters. Probe detuning and coupling-laser lock set by maximizing and symmetrizing the beat-note response at 5709 MHz

**Traceable field calibration**
- Autler-Townes splitting of the EIT spectrum is Gaussian-fitted versus applied source power, separately for LO and signal, and regressed on $\sqrt{P}$
- Conversion $\Omega = d \cdot E_{RF}/h$ with $d = 1644.57\,ea_0$ for $\pi$-polarization
- Calibration factors: **(77.19 ± 0.55) (V/m)/√W for LO** and **(91.52 ± 1.71) (V/m)/√W for signal**

**Gaussian EIT model**
- EIT lineshape approximated as a Gaussian with $\sigma = (8.97 \pm 0.08)$ MHz, fitted with a linear baseline
- Fit-range dependence over ±50, ±70, ±100 MHz: $\sigma = 8.97, 9.22, 9.38$ MHz (~4.6% variation), NRMSE ≈ 3.08–3.21%
- Normalized Rabi frequencies $\Omega_S/\sigma$ and $\Omega_L/\sigma$ (proportional to signal/LO E-fields) are linked to beat-note power via Eq. 7. Tested $\Omega_S/\sigma = 0.07$–2.15, optimum LO $\Omega_L/\sigma \approx 2$, e.g. 0.86 V/m
- Maximum beatnote −30.66 dBm, photodetection noise −76.5 dBm in 1 kHz RBW (~ −80 dBm floor)

**Two-tone and QPSK validation**
- Two-tone LO/signal measurements of fundamental, IM3, IM5, IM7 products
- $SNDR_{TwoTone} = P_{fund}/(P_N+P_{IM3}+P_{IM5}+P_{IM7})$
- QPSK EVM mapping at 50–100 kbps measured; modeled with Gaussian response at $\Delta_C = 0$ and −10 MHz, assuming uncorrelated photodetection noise and nonlinear distortion

### 2. Main Conclusions: What were the key dosimetry results?

**No direct dosimetric quantities are reported.** No SAR, incident power density, or full calibrated E-field uncertainty budget for exposure assessment is given. Results are limited to receiver performance metrics SNDR/EVM and to normalized, calibrated Rabi frequencies.

Key receiver results transferable to electrometry:
- The Gaussian model accurately reproduces fundamental and IM3 amplitudes and predicts their cancellation conditions over most of the $\Omega_S$–$\Omega_L$–$\Delta_C$ space, with deviations only in the weak-field nonlinear AT regime
- Optimum shifts from weak-signal $\Omega_L/\sigma = 2$ to symmetric $\Omega_S = \Omega_L$ at $\Omega/\sigma \approx 2.49$; −10 MHz coupling detuning gives no benefit
- EVM minima track SNDR maxima through the noise-to-distortion-limited transition: SNR ≈ 50 dB falling to SNDR ≈ 40 dB
- High-field Zones A/B are degraded by Autler–Townes splitting moving the response off the lock point
- Predicted maximum ≈ **5 Mbps QPSK at EVM < 17.5%**, limited by intermodulation distortion and photodetection noise when $P_D/P_S > EVM_{req}^2$; in that regime the specified EVM cannot be achieved irrespective of receiver bandwidth
- An optimum bias balancing conversion efficiency, distortion/EVM-limited bandwidth, and noise is defined for high-dynamic-range electrometry

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

- **No dosimetric application demonstrated:** No SAR, power density, phantom/tissue coupling, or exposure uncertainty analysis. Conversion from beat-note power to equivalent field noise spectral density is via the calibration above only.
- **Constant-$\sigma$ Gaussian approximation:** Assumes constant $\sigma$ / inhomogeneous broadening. Model neglects frequency-dependent atomic and detector response, limiting accuracy at high fields and for broadband operation.
- **Model deviations at extremes:** Deviations in the weak-field nonlinear AT regime, and high-field degradation from AT splitting off lock point.
- **Fit sensitivity:** $\sigma$ varies ~4.6% with fitting window (±50 to ±100 MHz), indicating lineshape model dependence.
- **EVM assumptions:** Analysis assumes uncorrelated photodetection noise and nonlinear distortion.