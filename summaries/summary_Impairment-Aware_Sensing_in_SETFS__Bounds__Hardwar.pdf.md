# Summary for Impairment-Aware_Sensing_in_SETFS__Bounds__Hardwar.pdf

Based solely on the extracted details provided, this paper contains **no dosimetry methods, data, or results**. The summary below reflects the actual content described:

### 1. **Core Method**: What did they do?
They developed impairment-aware sensing for SETFS delay-Doppler estimation:

- Derived a hardware-informed signal model incorporating power-amplifier (PA) nonlinearity, IQ imbalance, phase noise, and carrier frequency offset (CFO).
- Derived hardware-informed Cramér-Rao Bound (CRB) and misspecified CRB (MCRB), including a phase-noise-aware generalization for improper noise, with noise-correlation and phase-noise covariance models.
- Proposed a variable-projection / Gauss-Newton estimator for delay ($\tau$) and Doppler ($\nu$) that accounts for IQ imbalance, phase noise, and PA distortion, including hardware reuse via a DPD observation receiver and direct-path referencing in bistatic links.
- Designed a SETFS pilot by alternating projections to minimize envelope ripple in the sensing and transmitted domains, with the goal of reducing PAPR and PA distortion.

### 2. **Main Conclusions**: What were the key dosimetry results?
**There are no dosimetry results in this excerpt** — no SAR, electric-field strength, power-density, absorbed power density, or exposure-limit assessments are reported.

The key *non-dosimetry* findings reported were:
- Unmodeled hardware impairments produce SNR-independent error floors in RMSE$_{\tau/\nu}$, predicted by the CRB/MCRB analysis.
- PA distortion is linked to PAPR, with SDR degradation as compression $\beta$ decreases.
- IQ imbalance and phase noise independently contribute to those error floors.
- The proposed pilot design reduces PAPR from **12.4 dB to 3.9 dB**.
- The first-order phase-noise model validates with RMSE predictions accurate to within **12%**.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No explicit limitations or future-work section is described in the provided excerpts.

The gaps/issues identified in the text are the impairment effects themselves — PA nonlinearity, IQ imbalance, and phase noise causing model mismatch and estimation floors if not hardware-informed — rather than stated author-proposed future work.