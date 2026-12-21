# Summary for RaPID__A_Zero-Shot_Radiation_Pattern_Surrogate_Mod.pdf

### 1. Core Method

RaPID is a zero-shot surrogate for predicting normalized far-field radiation patterns $P(\theta,\phi)$ (dB), formulated as:

$$P_{\text{Real}} = P_{\text{Ideal}} + \Delta_{\text{coupling}}$$

- **Physics-based composition:** Large arrays are decomposed into 2×2 sub-arrays extracted from 6×6 full-wave HFSS simulations. This captures corner/edge/interior nearest-neighbour mutual coupling. Sub-arrays are recombined with geometric/steering phase corrections to form the main lobe.

- **Learned correction:** The analytic pattern, physics-composed pattern, and mutual-coupling signature are fed as channels into a 4-level Residual U-Net (21.1M parameters, self-attention bottleneck, four correction heads) to correct sidelobe/null regions.

- **Training data:** Model trained only on 1,000 patterns from 6×6 arrays of 2.4 GHz FR4 copper patches at λ/2 spacing, sampled by Lloyd's CVT over $\theta=0\text{-}60^\circ$, $\phi=\pm180^\circ$.

- **Zero-shot testing:** Generalization tested on unseen 8×8 to 28×28 arrays, 175 tests per size, with no large-array training.

### 2. Main Conclusions

**Key dosimetry results: None.**

The paper reports no dosimetry measurements or results — no SAR, incident/absorbed power density, or E/H-field levels, and no comparison with exposure limits. Only peak-normalized far-field magnitude patterns are provided, which would be an input to, not a substitute for, a dose/power-density assessment.

The reported results are for radiation-pattern prediction accuracy:

- 1.2–3.8× more accurate than state-of-the-art baselines BO-CNN, CV-GNN, and IDMNN on a held-out 28×28 test set
- 3.65 dB full-pattern MAE, and 3.36–3.72 dB null-region (< −20 dB) MAE at 28×28
- 3.66 dB null-region MAE with physics composition vs. 8.81 dB without it
- ≥1,575 fewer large-array training samples required
- 1.2–55.3× less training-data acquisition time; training-data generation fixed at 3.24 h vs. 179.12 h for conventional large-array training

### 3. Limitations / Future Work

- No direct dosimetry quantities are reported: no SAR, near-field E/H, absolute gain/power density, or exposure-limit compliance.
- Only peak-normalized far-field magnitude patterns are provided, limiting direct use for exposure assessment without absolute power calibration.
- Scope in the extracts is limited to 2.4 GHz FR4 patches at λ/2 spacing, $\theta=0\text{-}60^\circ$, trained on 6×6 arrays.
- No future dosimetry validation work is specified in the extracted details.