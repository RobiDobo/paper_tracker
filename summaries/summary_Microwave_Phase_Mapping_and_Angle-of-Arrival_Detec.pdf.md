# Summary for Microwave_Phase_Mapping_and_Angle-of-Arrival_Detec.pdf

### 1. Core Method

- Used an all-dielectric, non-conductive Rb vapor-cell electrometer (~25 mm polycarbonate enclosure) with minimal field perturbation, suitable for near-field probing, read out by 780 nm probe / 480 nm coupling electromagnetically-induced transparency (EIT).
- Optical parameters: 30 µW / 1.2 mm probe and 62 mW / 1.0 mm coupling beams.
- Three coherent CW RF fields were heterodyned at the atoms. Lock-in measurement of the kHz beat-note phases ($\phi_i-\phi_j$) was performed over a scanned grid (36×36 cm area; ±10 mm scans detailed), allowing extraction of each field's spatial phase front without prior calibration of source or detection-path delays, using linear transformation Eq. A13.
- Local wavevector was obtained from $\mathbf{k}=\nabla\phi$, giving polar/azimuthal angle-of-arrival for each source.
- Experiments were performed at two independent carrier frequencies:
  - 7.262 GHz, 66D$_{5/2}$→67P$_{3/2}$
  - 12.0073 GHz, 56D$_{5/2}$→57P$_{3/2}$
- Sources were 0.4–2 m away, offset by kHz amounts (0, 26, and 38 kHz relative offsets; -12 kHz, -26 kHz, and 38 kHz in the detailed description).
- Proposed dosimetry-relevant extension: replace the single scanning sensor with a simultaneous sensor array, with each sensor treated to first order as independent and non-interacting for spatial phase mapping.

### 2. Main Conclusions

- Near-planar wavefronts were measured at both 7.262 GHz and 12.0073 GHz.
- Atomically derived polar/azimuthal incidence-angle distributions agreed excellently:
  1. between the two independent carrier frequencies, and
  2. with geometrically measured antenna pointing angles / known antenna positions.
- This demonstrates non-perturbing, omnidirectional electric-field phase mapping and angle-of-arrival detection relevant to dosimetry as a field-sensing technique.
- No tissue phantom, SAR, absorbed-dose, or quantitative power-density measurements were reported.

### 3. Limitations / Future Work

- Dosimetry relevance is currently limited to non-perturbing E-field phase sensing rather than exposure assessment. Complete field characterization is pending calibrated amplitude readout.
- For a simultaneous array, consistent inter-sensor phase readings require independent per-sensor calibration of the post-detection response $\Theta_{post}(\omega)$, measurable by exposing each sensor to an amplitude-modulated field from each antenna individually.
- N = 3 fields is identified as the minimum permitting complete spatial-phase determination from demodulated beat signals. Additional fields could improve precision and noise robustness — both reconstruction approaches gave identical results — at increased system complexity.