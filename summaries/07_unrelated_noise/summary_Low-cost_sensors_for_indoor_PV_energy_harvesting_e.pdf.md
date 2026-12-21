# Summary for Low-cost_sensors_for_indoor_PV_energy_harvesting_e.pdf

### 1. Core Method

**Goal:** Estimate harvestable indoor PV energy with a low-cost optical sensor, without a spectrometer in deployment.

- **Low-cost sensor prototype:** TSL2561 (broadband 300–1100 nm, IR 500–1100 nm, derived lux) + ISL29125 RGB photodiodes, read by an ESP32. This provides a 5-channel pseudo-spectrum.
- **Supervised classification:** MATLAB classifiers — 24 algorithms, 11 feature configurations, 5-fold CV — trained on 126 lab measurements across 7 classes: LED 3000K / 4000K, CFL 2700K / 6500K, clear / cloudy natural light through a window, and darkness.
  - Key feature engineering: NDVI-like difference normalization, $(a-b)/(a+b)$, e.g. Blue/Green normalization, to remove absolute intensity and isolate spectral shape.
- **Spectrum reconstruction:** The predicted class + lux reconstructs a high-resolution spectrum by scaling a reference spectrum from a StellarNet StellarRAD database (350–1100 nm, CR2 cosine receptor) to class-corrected lux.
  - Uncorrected TSL2561 lux required correction: constant per-class factors for artificial light, and nonlinear regression corrections for daylight, subdivided into four classes: sunrise, sunset, daylight, and strong daylight.
- **Energy calculation:** Reconstructed spectrum fed to a one-diode superposition model using measured EQE and J-Vdark of GaAs cells.
- **Validation:**
  - Reference: compact spectrometer for total irradiance and photopic-weighted illuminance, against which low-cost lux and reconstructed spectra were compared.
  - Ground-truth harvesting system: 2 GaAs cells with ePEAS AEM10941 PMIC, 4.4 Wh Li-Po battery, and INA219 power monitors logged via ESP32.
  - Mixed-source test: LED 3000K mixed with window daylight, scored by how closely the classifier switching point approached the ideal 50% irradiance fraction.
  - Field test: >2 weeks / 16 days indoors.

### 2. Main Conclusions

- **Raw ML is intensity-sensitive and insufficient:** Best classifier on raw data reached only 96.8% accuracy (Cubic SVM, all features).
- **Normalization solves single-source classification:** With NDVI-like normalization, 267/1,752 models reached 100% training accuracy, mostly Fine/Weighted KNN. 42 generalized at 100% to new controlled measurements.
- **Lux alone is not accurate:** Uncorrected lux errors were ~30% for artificial sources and up to 100% for natural light. Per-class corrections were essential before reconstruction.
- **Mixed light is harder:** Only 23 of the 42 fully generalizing classifiers correctly resolved the mixed LED + daylight environment. The best model — Fine KNN with Blue normalization and R configuration — switched consistently at ~45% LED irradiance fraction, close to the ideal 50%.
- **End-to-end energy accuracy is high after correction:** Over 16 days, harvestable-energy estimates from reconstructed spectra showed 3.4% mean absolute error versus spectrometer-based calculations and <6% versus actual experimental harvesting measurements, summarized as <5% agreement over >2 weeks.

### 3. Limitations / Future Work

No explicit future-work list is given in the extracted details; the gaps evident from the reported results are:

- **Dependence on a fixed reference database and class set:** Reconstruction assumes the environment matches a trained class spectrum (specific LEDs, CFLs, and window daylight). Generalization to unseen sources is not demonstrated.
- **Small training set:** Only 126 lab spectra underpin the classifier search.
- **Intensity confounding:** Classifiers fail on raw values and require spectral normalization.
- **Lux calibration burden:** The low-cost lux channel needs artificial-light constants and separate nonlinear daylight corrections, with daylight needing subdivision into 4 subclasses due to variability.
- **Mixed-source ambiguity:** Binary classification struggles with blended illumination — most top classifiers failed the mixed test, and the best switched at ~45% rather than 50%.