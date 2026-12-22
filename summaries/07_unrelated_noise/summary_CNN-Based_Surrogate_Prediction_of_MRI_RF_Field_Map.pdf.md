# Summary for CNN-Based_Surrogate_Prediction_of_MRI_RF_Field_Map.pdf

### 1. Core Method: What did they do?

* **CST reference simulations:** Time-domain full-wave simulations on a 2-mm grid of an 80-mm circular loop coil placed 1–5 cm tangentially around a **Hugo head phantom**. Coil pose was sampled by Latin Hypercube sampling, and operating frequency was tuned via capacitance to S11 resonance.
* **Dataset:** 5,000 cases split 4,000 train / 500 validation / 500 test, of accepted-power-normalized magnitude maps:
  * $B_1^+ \propto |H_x + iH_y|/2$
  * $B_1^- \propto |H_x - iH_y|/2$
  in µT/√W, output volume $(2,101,106,91)$.
* **Model:** A 3D FiLM-conditioned residual U-Net (1,585,442 parameters) to predict $B_1^+/B_1^-$ from:
  * 3 coordinate channels
  * 3 phantom channels: body mask, relative permittivity, conductivity
  * 4 FiLM-conditioned scalars: axial/angular coil position, coil–head distance, operating frequency
* **Training loss:** Full-volume MSE plus 3× brain-ROI MSE (147,536 voxels) to prioritize the brain region.

### 2. Main Conclusions: What were the key dosimetry results?

* **Accuracy as a B1 surrogate for RF exposure/SAR assessment:**
  * Validation RMSE: 0.0975 µT/√W full-volume, 0.0281 µT/√W brain ROI
  * Test RMSE (mean): **0.0955 µT/√W full-volume, 0.0255 µT/√W brain ROI**; MAE 0.0263 / 0.0194 µT/√W
  * **33.4% and 45.4% lower** than a pointwise MLP baseline for full-volume and brain ROI, respectively.
* **Speedup:** Prediction in **3.17 ± 0.16 s** versus ~20–30 min for CST, i.e. **~380–570× faster**.
* **Two-coil generalization test:** For a decoupled two-coil magnitude-sum test, spatial patterns were preserved (r = 0.955 full-volume, 0.980 brain ROI), but near-coil high fields were underestimated (RMSE 0.4800 / 0.0874 µT/√W).

No direct E-field or SAR was predicted; $B_1^+/B_1^-$ magnitude is used only as a surrogate.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

* **Underestimation of high fields** near coil elements, especially in the two-coil test.
* **Magnitude-only prediction:** No phase information, which prevents rigorous field superposition and SAR calculation.
* **No coupling model:** Training and testing were limited to a single coil; the two-coil test assumed decoupling with magnitude summation.
* **No direct dosimetry outputs:** E-field and SAR were not predicted.
* **Limited generalization:** Single phantom (Hugo head) and single coil geometry/type; magnitude-only, single-phantom/single-coil training without phase, coupling, or direct SAR/E-field outputs limits rigorous dosimetric use.

Future work would need multi-phantom/multi-coil training, phase prediction, coupling handling, and direct E-field/SAR outputs for dosimetric assessment.