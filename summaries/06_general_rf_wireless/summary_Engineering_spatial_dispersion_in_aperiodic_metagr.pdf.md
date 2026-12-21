# Summary for Engineering_spatial_dispersion_in_aperiodic_metagr.pdf

### 1. Core Method

- **Design optimization:** A genetic algorithm was used to maximize summed TE and TM absorptance over sampled incidence angles. The design was for **N = 50** elements at **10 GHz**.
- **Analytical model:** Absorptance was calculated with a coupled-dipole model as  
  $$\sum_n (P_{ext,n\tau} - P_{rad,n\tau}) / P_{inc}$$  
  using power dissipated in lossy particles only — neglecting substrate/ground loss — with $P_{inc} = |E_0|^2 N\Lambda_y \cos\theta_i / (2\eta_0)$ over the projected aperture.
- **Full-wave simulations:**
  - **CST Microwave Studio:** Explicitly modeled metallic scattering particles, lumped loading resistors, and grounded dielectric substrate. Absorptance was obtained from power dissipated solely in the loading resistors, assuming lossless $\varepsilon_r = 2.55$ substrate and PEC metals, at $E_0 = 1$ V/m.
  - **COMSOL:** Absorptance was obtained from net inward time-averaged Poynting flux through a closed contour enclosing the metagrating, normalized to the nominal array aperture.
- **Experimental validation:** A VNA connected to broadband horns on a microwave arch at distance $d \gg 2D^2/\lambda_0$ measured scattered power at fixed incidence $\theta_i$, scanning the receiver from $6^\circ$ to $78^\circ$ (negative incidence) or $-78^\circ$ to $-6^\circ$ (positive incidence) in $2^\circ$ steps. Absorptance was estimated as:
  $$1 - \frac{\text{summed sample scattered power}}{\text{summed same-size metallic reference-plate scattered power}}$$
  accounting for specular and nonspecular scattering in the plane of incidence within the accessible range.

### 2. Main Conclusions

**Key dosimetry results: None reported.**

No human-exposure dosimetry is reported — no SAR, temperature rise, or exposure-limit assessment. The paper quantifies **material absorptance only**, i.e., the fraction of incident power absorbed/dissipated in the metagrating itself.

Material absorptance results:
- The $\lambda_0/10$-thick (3 mm) experimental metagrating maintains **~90% absorptance for both TE and TM polarizations over 0–70° incidence experimentally**, consistent with >0.9 full-wave predictions.
- Analytically, absorptance is near/above unity to $\pm80^\circ$, termed "superabsorption."
- By comparison, a Salisbury screen falls to **~44% (TE) and ~39% (TM) at 70°**.

### 3. Limitations / Future Work

Based on the extracted details, the stated methodological limitations are:

- **Model simplification:** The coupled-dipole calculation neglects substrate/ground loss; CST absorptance counts power dissipated solely in loading resistors under lossless-substrate/PEC assumptions.
- **Measurement scope:** Experimental absorptance is inferred relative to a metallic reference plate, only in the plane of incidence, and only over the $6^\circ$–$78^\circ$ scan range — not a direct calorimetric measurement over the full hemisphere.
- **No exposure translation:** No tissue model, SAR calculation, thermal simulation, or comparison to exposure limits is performed. Any future dosimetry application would require additional human-exposure modeling and validation not presented here.