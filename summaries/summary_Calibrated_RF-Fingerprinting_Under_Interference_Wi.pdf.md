# Summary for Calibrated_RF-Fingerprinting_Under_Interference_Wi.pdf

Based on the provided technical details from the paper, here is the structured summary:

### 1. Core Method: What did they do?
* **Data Collection:** Gathered real-world RF data using an indoor over-the-air testbed (POWDER) with NI/Ettus X310 and B210 USRP Software Defined Radios (SDRs). Transmitted and received 5G NR, 4G LTE, and 802.11a (Wi-Fi) waveforms at a 2.425 GHz center frequency and 33.33 MS/s sampling rate.
* **Signal Modeling:** Incorporated hardware-induced physical-layer impairments into the waveforms, including I/Q imbalance, carrier frequency offset, carrier leakage, spurious tones, and power amplifier nonlinearities (modeled using memory polynomials).
* **Machine Learning & Calibration:** Formulated the task as a multi-label classification problem using a lightweight 1D Convolutional Neural Network (CNN) to identify device hardware impairments. Applied **Conformal Risk Control** via a False Negative Rate (FNR) calibration function to bound uncertainty and manage spectrum policy violations under co-channel interference.

### 2. Main Conclusions: What were the key results?
* **Uncertainty Calibration:** The conformal risk-controlled framework successfully bounded uncertainty, with micro-recall scores closely tracking target levels of $1 - \alpha$ (tested at $\alpha = 0.05, 0.15, 0.25$) across varying device gains and channel occupancy levels.
* **Classification Robustness:** The classification models demonstrated robustness against out-of-distribution (OOD) interference.
* **Accuracy:** Achieved device classification accuracies ranging between 0.73 and 0.97, depending heavily on real-world channel conditions.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
*(Note: While the provided text highlights the successes of the framework under varying channel conditions, device gains, and OOD interference, specific future work or limitations beyond these tested conditions were not explicitly detailed in the provided excerpt.)*