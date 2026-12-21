# Summary for Linear_map-making_with_LuSEE-Night.pdf

### Structured Summary: Linear Map-Making with LuSEE-Night

**Note on Domain:** The provided text explicitly states this is an **astronomy/radio-interferometry appendix concerning gain-fluctuation noise and map-making**, not a study on non-ionizing radiation dosimetry. The summary below reflects the actual technical content (signal processing/map-making for the LuSEE-Night lunar radio telescope).

---

#### 1. Core Method: What did they do?
*   **Algorithm:** Implemented a **linear Wiener-filter map-maker** to reconstruct sky maps from simulated visibility data (5–50 MHz).
*   **Noise Modeling (Total Covariance Construction):** Constructed a comprehensive noise covariance matrix ($N_{\text{tot}}$) by augmenting standard radiometer noise with two dominant systematic error terms:
    *   **Structured Gain Fluctuations:** Modeled as a zero-mean Gaussian Process with temporal covariance $C_g(t,t') = \sigma_g^2 \exp[-(t-t')^2 / (2\sigma_t^2)]$, using $\sigma_g = 0.01$ (1%) and $\sigma_t = 10$ hours. This adds linear and quadratic terms to the pair-noise covariance (Eq. A9).
    *   **Beam Model Uncertainties:** Simulated via frequency shifts of 4 MHz and 0.4 MHz (corresponding to ~10% and ~1% RMS Difference), formalized as a beam-induced error covariance $N_{\rm beam} = \langle(\delta A)m(\delta A)^{T}\rangle$.
*   **Simulation Strategy:**
    *   Tested robustness by scaling noise covariance by factors of **10 and 100**.
    *   Explored observational strategies at 25 MHz: varying **turntable rotation scenarios** (1, 2, 3, or ¼ lunar cycles) and **gain stability** levels ($\sigma_g = 10^{-2}$ to $10^{-3}$).
    *   Assessed data volume impact by reducing data by a factor of 5.

---

#### 2. Main Conclusions: What were the key results?
*   **Systematic Error Impact:**
    *   **Gain Fluctuations & Noise Inflation:** Increasing noise levels or gain variation amplitude ($\sigma_g$) **significantly degrades reconstruction fidelity**, measured by lower cross-correlation ($\rho_\ell$) and signal-to-noise ratio ($\text{SNR}_\ell$).
    *   **Beam Errors:** Realistic beam uncertainties (1–10% RMS) cause only **minor blurring**; large-scale features remain recoverable.
*   **Resolution Limit:** The ultimate angular resolution is constrained by **beam width and shortest baselines**, not noise, limiting reliable recovery to **large-scale features (~5°–10° resolution, multipoles $\ell \approx 20–35$)**.
*   **Observation Strategy Optimization:**
    *   Extending observations to **three lunar cycles** with **distinct turntable orientations** boosts $\text{SNR}$ by a factor of **2–3 at intermediate multipoles ($\ell \gtrsim 10$)**.
    *   Reducing data volume by **5× degrades SNR by ~5×** and lowers effective resolution to **$\ell \approx 10$**.
*   **Feasibility:** Despite systematics, the linear Wiener filter allows **reliable recovery of large-scale cosmological features** (e.g., global 21-cm signal) down to the instrumental resolution floor.

---

#### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
*   **Resolution Hard Floor:** The analysis confirms a **fundamental resolution limit at $\ell \approx 20–35$ (~5°)** dictated by the physical beam width and minimum baseline length; map-making improvements cannot overcome this without hardware changes (longer baselines/wider bandwidth).
*   **Gain Stability Requirements:** High-fidelity reconstruction requires **tight control of gain fluctuations** ($\sigma_g \le 10^{-3}$ preferred); the $\sigma_g = 0.01$ case shows notable degradation, implying stringent calibration requirements for the flight instrument.
*   **Data Volume vs. SNR Trade-off:** Aggressive data compression (5× reduction) incurs a **linear SNR penalty (~5× loss)**, suggesting onboard processing/averaging strategies must be carefully balanced against science goals.
*   **Simulated Systematics Scope:** The beam error model uses simplified frequency shifts; **full polarized beam chromaticity and mutual coupling effects** are noted as areas for more detailed future simulation.
*   **Non-Gaussianity:** The model assumes Gaussian gain fluctuations; **non-Gaussian transients or RFI** are not incorporated in this covariance framework.