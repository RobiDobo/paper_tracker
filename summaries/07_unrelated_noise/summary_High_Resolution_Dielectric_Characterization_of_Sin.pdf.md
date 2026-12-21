# Summary for High_Resolution_Dielectric_Characterization_of_Sin.pdf

### 1. Core Method

- **Sensors:** Two planar microwave resonators on fused silica coupled to PDMS microfluidic channels (35–110 µm high):
  - **Coplanar waveguide (CPW):** ~2.51–2.7 GHz, electrode gap narrowed from 400 µm to 50 µm in the sensing region.
  - **Split-ring resonator (SRR):** ~4.2–4.33 GHz, operated on a 4–8 GHz harmonic, 30 µm gap.
- **Sensing principle:** Particles/cells flowing at 0.3–1 µL/min through the narrow gap perturb the local capacitance and resonance frequency. Shift is modelled as $|Δf| = G·V·K_{CM}$, where $V$ is particle volume, $K_{CM}$ is the Clausius–Mossotti contrast, and $G$ scales with resonance frequency $f_0$ and local $|E|^2$ relative to resonator-averaged $|E|^2$. Signal $\propto E^2$, so narrow gaps intensify the field in the sensing volume.
  - Medium: $\varepsilon_m \approx 78$
  - Polystyrene: $\varepsilon \approx 3$, $|K_{CM}| \approx 0.5$
  - Cells: $\varepsilon \approx 50$, $|K_{CM}| \approx 0.1$
- **Readout:** Heterodyne lock-in Frequency-Locked Loop tracking of S21 resonance shift, ~1 Hz bandwidth. System: VNA ZNB40, circulator PE8401, up/down-conversion with Zurich MFLI lock-in, 4.5 MHz low-pass. Frequency shift is proportional to capacitance change from the particle/cell.

### 2. Main Conclusions

**Dosimetry:** No SAR, absorbed power, incident power density, or resonator input power is reported in the extracted sections. Exposure dose to particles/cells therefore cannot be quantified from the reported information.

**Performance results reported instead of dosimetry:**
- **20 µm polystyrene:** CPW mean shifts of 40.4, 28.9, and 12.8 kHz at channel heights of 35, 55, and 110 µm respectively. Single-event resolution: 124, 99, 134; ensemble resolution: 17.9, 13.6, 10.8.
- **SRR:** 31.2 kHz shift for 20 µm polystyrene with 0.43 kHz noise, resolution 72.
- **SNR / stability:** Single-particle SNR ~100 (CPW) and ~70 (SRR); ensemble SNR 10–18. Allan deviations ~4×10⁻⁸ (CPW) and 7.5×10⁻⁷ (SRR).
- Microwave shift linearly tracks optically measured particle size and separates polystyrene from cells.
- Ensemble spread is dominated by vertical particle position in the non-uniform E-field.
- **Single trapped cell:** Mean Δf = 4.87 kHz, σ/mean = 0.09 by microwave vs 0.17 optically — better precision than optical sizing.
- **Internal-structure sensitivity:** 50% DMSO (15 min pretreatment) reduced Δf by 28% over 30 min (6.43 → 4.64 kHz) vs ~7% for control (5.46 → 5.11 kHz), despite unchanged ~13.7 µm diameter, indicating sensitivity beyond size to internal dielectric properties.

### 3. Limitations / Future Work

- **No dosimetry:** No SAR, absorbed-power, or incident-power-density characterization is reported, so local field strength, heating, and biological exposure effects cannot be assessed or reproduced.
- **Position dependence:** Strong dependence on vertical position in the non-uniform field and on channel height causes large ensemble variability (ensemble resolution 10.8–17.9 vs single-event 99–134) and a >3× drop in shift from 35 µm to 110 µm height.
- No additional dosimetry methods, exposure parameters, or future-work plans are presented in the final extracted section, which contains only references [25]–[68] on microwave/impedance sensing, dielectrophoresis, resonant biosensors, and THz devices.