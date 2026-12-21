# Summary for Hemispherical_Angular_Power_Mapping_of_Installed_m.pdf

Based on the provided technical details from the paper, here is the structured summary:

### 1. Core Method: What did they do?
* **Automated Robotic Sampling:** Utilized a geometry-consistent, 7-degree-of-freedom (7DoF) robotic manipulator with collision-free trajectory planning to sample the accessible half-space around a stationary device-under-test (DUT) in spherical coordinates $(\phi, \theta, r)$.
* **Quasi-Static Power Mapping:** Performed amplitude-only received-power mapping at 58–63 GHz using a WR-15 horn probe and spectrum analyzer within a semi-anechoic workspace (avoiding traditional turntable-based anechoic chambers).
* **Data Collection:** Recorded power values across prescribed radii ($r = 3\text{ cm}$ to $15\text{ cm}$) and angular steps ($10^\circ$ to $20^\circ$) to map installation-dependent loading, masking, and scattering effects.
* **Validation:** Compared the empirical hemispherical angular power maps against full-wave electromagnetic simulations and manual positioning baselines.

### 2. Main Conclusions: What were the key dosimetry results?
* **High Repeatability and Success:** Proof-of-concept measurements on a 60-GHz radar module demonstrated high intra-day repeatability ($< 0.20\text{ dB}$) and a 100% scan coverage success rate.
* **Agreement with Simulations:** Showed good qualitative agreement with full-wave simulations, achieving a lower mean absolute error (MAE of $\approx 1.2\text{–}1.6\text{ dB}$) compared to manual positioning baselines ($\approx 1.8\text{–}2.2\text{ dB}$) at an 8 cm radius.
* **Practical Utility:** Successfully captured deployment-dependent directionality, loading, and scattering effects, proving the methodology to be a viable engineering tool for field-of-view and installation troubleshooting.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
* **Range-Dependent Sensitivity:** Measurements at closer ranges (e.g., $5\text{ cm}$) exhibited increased local fluctuations and higher sensitivity to exact geometric positioning.
* **Application Scope:** The approach is tailored as a practical engineering tool for field-of-view and installation troubleshooting rather than for metrology-grade far-field characterization.