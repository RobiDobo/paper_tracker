# Summary for Noise-Driven_AI_Sensors__Secure_Healthcare_Monitor.pdf

Based on the extracted details:

### 1. Core Method
The paper describes a noise-driven AI sensor for a secure healthcare monitor. The "noise" is simulated electrical Gaussian noise, not radiation:

* Simulated ECG at 250 Hz with 0.1–1 mV Gaussian noise, SNR >20 dB
* Noise harnessed for ML robustness for ECG anomaly detection (PVC/AF)
* Noise also harnessed for PUF key generation
* Design target: 50 µW power budget, with future implementation in 65 nm CMOS discussed

No radiation source, field measurement, or exposure system is described.

### 2. Main Conclusions
**Key dosimetry results: None reported.**

There are no non-ionizing radiation dosimetry methods, data, or results in this paper — no SAR, incident power density, electric/magnetic field measurements, or dose quantities, and no exposure assessment.

The reported performance results are instead:
* 92% accuracy for PVC/AF detection at 50 µW, compared to CNN baseline
* 98% PUF uniqueness with 1 ms key generation, compared to AES-128 baseline

### 3. Limitations / Future Work
The authors mention future implementation in 65 nm CMOS. No dosimetry limitations are discussed, as dosimetry is not part of the study.