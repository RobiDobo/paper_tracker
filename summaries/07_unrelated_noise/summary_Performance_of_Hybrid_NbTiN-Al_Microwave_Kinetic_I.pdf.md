# Summary for Performance_of_Hybrid_NbTiN-Al_Microwave_Kinetic_I.pdf

### 1. Core Method

- Measured detector Noise Equivalent Power (NEP) at **90 Hz modulation** as a function of estimated optical loading, $P_{calc}$ / $P_{850\,\mathrm{GHz}}$.
- Compared measured NEP to the theoretical photon-noise limit:
  
  $$NEP_{calc} = \left[2P_{calc}\left(h\nu(1+m_B) + \Delta/\eta_{pb}\right)\right]^{1/2}$$
  
  using $\eta_{pb}=0.4$ for 40 nm Al.
- Estimated cryogenic amplifier noise from measurements at **300 kHz** and accounted for it in identifying the photon-noise-limited regime.
- Performed the comparison for both **phase and amplitude readout**, over the white-noise band $1$–$10^4$ Hz.

### 2. Main Conclusions

- **Photon-noise-limited operation for $P_{850\,\mathrm{GHz}} \ge 10$ fW** in both phase and amplitude readout.
- Phase and amplitude NEP values **agree within 1.4×**.
- Measured NEP follows $NEP \propto \sqrt{P_{calc}}$, as expected for photon-noise-limited operation.
- Fitted optical efficiency: $\epsilon = 1.04 \pm 0.24$, consistent with unity within the uncertainty.
- At **1 pW loading**, the white photon-noise level in $1$–$10^4$ Hz is:
  - Phase: **-71.4 dBc/Hz**
  - Amplitude: **-90 dBc/Hz**
- This corresponds to an estimated multiplexing capability, for 10% sensitivity degradation, of:
  - **~8027 simultaneous tones in phase**
  - **115 tones in amplitude**

### 3. Limitations / Future Work

No separate future-work statement is given in the extracted details. Implied limitations from the reported results are:

- Photon-noise-limited operation is demonstrated only for $P_{850\,\mathrm{GHz}} \ge 10$ fW; below this level other noise, including amplifier noise, is not shown to be subdominant.
- The optical efficiency fit has a large uncertainty, $\pm0.24$ around 1.04 ($\sim$23%).
- Absolute NEP comparison depends on the estimated loading $P_{calc}$, the assumed $\eta_{pb}=0.4$, and the amplifier-noise estimate from 300 kHz measurements.
- Amplitude readout, despite giving similar NEP, has a much poorer multiplexing projection (115 vs ~8027 tones), making phase readout strongly preferred for large tone counts.
- The extracted references 15–18 section itself presents no additional dosimetry methods, data, or results; the cited works provide background on quasiparticle generation efficiency, radio astronomy, quasioptical systems, and the DESHIMA filterbank.