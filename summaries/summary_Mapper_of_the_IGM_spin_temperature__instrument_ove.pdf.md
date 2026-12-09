# Summary for Mapper_of_the_IGM_spin_temperature__instrument_ove.pdf

**1. Core Method: What did they do?**

This paper reports **no non-ionizing radiation dosimetry** — no SAR, no absorbed/incident power density, and no human-exposure E/H-field measurements relative to limits. It describes the MIST astronomical radiometer for the global 21-cm signal:

* **Instrument:** 25–105 MHz radiometer with a 2.42-m blade dipole without a ground plane.
* **Calibration:** Three-position receiver calibration formalism, Eqs. 5–13, using lab absolute standards to determine antenna temperature, receiver gain $g_R$, and receiver temperature $T_R$, correcting for antenna/receiver mismatch.
* **Electromagnetic simulation:** FEKO method-of-moments simulation with triangular surface meshing and Sommerfeld-integral infinite soil. Aluminum conductivity $3.816\times10^{7}\,\mathrm{S\,m^{-1}}$, 25–125 MHz in 1 MHz steps, for nine soil models: nominal $\sigma_1=0.01\,\mathrm{S\,m^{-1}}$, $\epsilon_{r1}=6$; single- and two-layer variations $\sigma=0.001$–$0.1\,\mathrm{S\,m^{-1}}$, $\epsilon_r=2$–$10$. This is antenna-pattern simulation, not a human phantom / tissue SAR calculation.
* **Field measurements:** 10-s PSDs at 25–105 MHz, balun-output reflection coefficients, and receiver gain/temperature measurements at three sites, with nominal 11–56% beam-efficiency corrections applied.

**2. Main Conclusions: What were the key dosimetry results?**

**Dosimetry results: None reported.** No SAR, power-density, or exposure-limit assessment is presented.

Key antenna / astronomy results reported instead:

* Radiation efficiency $\eta_{\mathrm{rad}}=G/D$ for nominal soil is 99.93–99.99%, changing by up to $\approx$0.08% for single-layer and $\approx$0.007% for two-layer soil variations — comparable to the $\approx$0.01% global 21-cm to foreground ratio.
* Top-hemisphere directivity is strongly soil-sensitive: >20%, sometimes >50%, higher for the $\sigma=0.1\,\mathrm{S\,m^{-1}}$ single-layer model versus nominal. Peak directivity rises from $\approx$0.6 to $\approx$5.1 between 25 and 125 MHz.
* Balun-output reflection coefficients show $\sim$-16 to -25 dB dips near 50 MHz.
* Preliminary 2022 sky measurements yield spectral indices of -2.79, -3.04, and -2.51 at the three sites, summarized as $\approx$-2.5 to $\approx$-3.

**3. Limitations / Future Work: What are the gaps mentioned by the authors?**

No dosimetry gaps are discussed, as exposure assessment is outside the scope.

Limitations highlighted for the astronomy measurement are:

* **Soil-model systematic:** Because there is no ground plane, beam shape and efficiency depend critically on uncertain soil conductivity/permittivity and layering. Efficiency changes at the $\approx$0.01–0.08% level are comparable to the target 21-cm/foreground ratio, and directivity changes exceed 20–50%.
* **Preliminary status:** Presented PSDs and spectral indices are from preliminary 2022 tests with large nominal beam-efficiency corrections (11–56%), not a final calibrated global 21-cm detection.