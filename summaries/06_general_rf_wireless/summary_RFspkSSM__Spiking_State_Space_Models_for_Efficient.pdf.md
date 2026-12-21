# Summary for RFspkSSM__Spiking_State_Space_Models_for_Efficient.pdf

Based solely on the extracted details provided:

### 1. Core Method: What did they do?

The paper proposes RFspkSSM / OscSpikeSSM, a family of spiking state-space models for mmWave radar signal processing and human sensing, evaluated for gesture recognition and pose estimation.

Key technical components reported:
- **OscSpikeSSM dynamics:** Underdamped second-order oscillator dynamics with spike feedback and subtractive reset.
- **Discretization and stability:** Damped-IMEX discretization with a Schur-stability audit, reporting $\rho_{max}$ 0.975–0.989 and positive Jury margins.
- **Efficient sequence processing:** Newton-based approximate parallel scan with K=2, giving a 1.4–1.6× speedup at comparable accuracy.
- **RF-SpecSpkSSM:** Oscillator banks replacing conventional range/Doppler FFTs for FMCW processing, e.g., on 960 chirps × 512 ADC samples, retaining 41 range bins (~0–6 m) × 31 Doppler bins (−7.5 to 7.5 m/s) for the Aircraft Marshalling Signals dataset v2 (11 classes, 13,320 train / 962 test samples).
- **Applications evaluated:**
  - mm-OscSpikeSSM for Google Soli radar gesture recognition
  - MMVR-OscSpikeSSM for weakly-supervised 3D pose estimation
  - EgoHands-OscSpikeSSM for radar-IMU fusion for 21-joint hand pose estimation
  - Benchmarks on AOPHand, mmFiT, MMActivity, Google Soli, and Aircraft Marshalling Signals

Performance was assessed by classification accuracy, MPJPE for pose, parameters, memory, latency, and **theoretical compute energy** estimated from MAC/AC counts using Horowitz 45 nm CMOS proxies (EMAC = 4.6 pJ, EAC = 0.9 pJ). Examples given include RF-SpecSpkSSM at 0.6M parameters, 61.4% accuracy, 2.4 MiB memory, 5.4 ms latency, and 0.9 mJ/sample theoretical compute energy; and mm-OscSpikeSSM at 48.409 µJ/sample and 8.568 ms latency.

### 2. Main Conclusions: What were the key dosimetry results?

**There are no dosimetry results.**

The extracted sections report no:
- SAR (specific absorption rate)
- Incident or absorbed power density
- E-field / H-field strength
- Transmit power or RF exposure parameters for human assessment
- Compliance assessment against exposure limits

The reported "energy" values (µJ–mJ/sample) are theoretical computational energy proxies, not RF energy absorbed by tissue. Other physical quantities reported are non-dosimetric, such as pose spatial scales in centimetres and spatial spans (5, 5, 8 m).

The actual conclusions in the extracted text concern model accuracy/efficiency trade-offs, stability of the discretization, and speedup from the approximate parallel scan.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No dosimetry limitations or future work are mentioned in the extracted details, because dosimetry is not addressed at all.

Gaps evident from the absence of content:
- No measurement or reporting of emitted RF power, incident fields, SAR, or power density for the human-facing radar datasets used.
- No phantom, probe, computational dosimetry, or exposure-limit compliance analysis.
- Energy/latency claims are based on theoretical FLOPs/MAC/AC proxies, not measured hardware RF or system power.

In short, the paper as extracted is focused entirely on efficient spiking radar ML models, with no non-ionizing radiation dosimetry methods, data, or results.