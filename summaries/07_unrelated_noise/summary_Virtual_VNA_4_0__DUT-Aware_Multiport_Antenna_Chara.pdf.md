# Summary for Virtual_VNA_4_0__DUT-Aware_Multiport_Antenna_Chara.pdf

Based solely on the extracted details:

### 1. Core Method

Virtual VNA 4.0 was introduced to estimate the scattering matrices of 16-port and 20-port S-band DUT antennas using a 4-port VNA and a tunable-load network.

Key elements described:

* Fisher-information-based design of DUT–VNA connection patterns
* Drift compensation
* Error-variance weighting
* Gauss-Newton refinement with informed initialization
* Power-wave definition with a common real reference impedance, where squared magnitudes equal power, combined with passivity and reciprocity constraints
* Measurements in an anechoic chamber at 2.145–2.345 GHz, 13 dBm VNA power, reported at 2.245 GHz
* HiGHS optimization of VNA cable reconnections, with global minima of R = 19 for Prototype 1 and R = 32 for Prototype 2, and an analytical Jacobian for DUT scattering coefficients derived in Appendix B

Validation compared FI-optimized, identity, and five random connection patterns under matched synthetic noise (30 realizations), and ablated drift compensation, variance weighting, and informed initialization during reprocessing of measured acquisitions.

### 2. Main Conclusions

**Key dosimetry results: None.**

No dosimetry-related methods, data, or results are presented, including no measurements of electric/magnetic fields, SAR, absorbed power density, exposure, exposure limits, or anatomical models.

The reported results are instead for scattering-matrix reconstruction and port-level Total Active Reflection Coefficient (TARC) prediction:

* <0.10 dB RMSE for TARC at 2.245 GHz
* TARC RMS errors <0.1 dB, maximum 0.13 dB for Prototype 1 and 0.17 dB for Prototype 2 over 181 steering angles, with ζ_est_S = 25.21 dB and 23.91 dB, respectively
* FI pattern gave the highest worst-case ζS across patterns: 24.07 dB for Prototype 1 and 22.01 dB for Prototype 2
  * Disabling drift compensation reduced ζS to 11.13 dB and 12.33 dB
  * Removing weighting reduced ζS to 21.44 dB and 20.64 dB
  * Removing informed initialization reduced ζS to −2.34 dB and −0.25 dB
* At 2.245 GHz, the full method achieved TARC RMS errors of 0.05–0.08 dB, with all reference TARC values below −11 dB versus a −6 dB matching limit
* Across 21 S-band frequency points, ζS remained 22.37–27.64 dB, with Virtual VNA TARC RMS errors no larger than 0.28 dB versus the second conventional pass

The only power-related content is the power-wave formalism and port-level TARC prediction.

### 3. Limitations / Future Work

No limitations or future work related to dosimetry are mentioned in the extracted details.

No dosimetry gaps are stated by the authors in these extracts, because the paper sections cover virtual VNA calibration/estimation, multiport scattering theory, and references [58]–[88] on multiport measurements, programmable metasurfaces/information theory, and numerical optimization, with no mention of SAR, absorbed power, exposure assessment, or anatomical models.