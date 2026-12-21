# Summary for Comprehensive_Deployment-Oriented_Assessment_for_C.pdf

### 1. Core Method: What did they do?

The paper describes a mmWave radar-based people-counting system, not a dosimetry study:

* **Hardware:** 24.15 GHz FMCW MIMO radar with 2 Tx × 4 Rx configuration
* **Input representation:** 12×91 range-azimuth amplitude maps
* **Preprocessing techniques evaluated for cross-environment generalization:**
  - Standard-deviation thresholding / sigmoid-based amplitude weighting
  - Frequency filtering
  - 3D-autoencoder background subtraction
* **Adaptation method:** Transfer learning to a new environment using a limited sample set

### 2. Main Conclusions: What were the key dosimetry results?

**There are no dosimetry results.**

No transmit power, antenna gain, SAR, incident power-density, field-strength, or other exposure measurements are reported, and there is no assessment against exposure limits.

The key quantitative conclusions are model-performance results instead:

* Sigmoid-based amplitude weighting reduced cross-environment RMSE by **50.1%** and MAE by **55.2%** versus baseline in Environment B.
* Transfer learning improved RMSE by up to **82.1%** and MAE by up to **91.3%** in Environment C, using 540 samples.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

Based on the extracted sections:

* **Complete absence of non-ionizing radiation dosimetry:** No methods, data, or results for SAR, power density, field strength, transmit power, or antenna gain are provided in these sections.
* **No exposure-limit assessment:** Compliance/safety evaluation is not performed.
* **Cross-environment generalization gap:** Baseline performance degrades across environments, requiring mitigation via sigmoid weighting and transfer learning with additional samples from the target environment.