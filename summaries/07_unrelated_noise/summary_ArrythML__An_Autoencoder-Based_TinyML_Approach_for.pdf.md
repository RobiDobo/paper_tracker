# Summary for ArrythML__An_Autoencoder-Based_TinyML_Approach_for.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results** — no SAR, field strength, power density, or exposure assessment is reported.

### 1. **Core Method**: What did they do?
- Developed INT8-quantized DNN and CNN autoencoder TinyML models for ECG-based arrhythmia detection, deployed via TFLite Micro on an ESP32-S3.
- Used MIT-BIH ECG data with R-to-R segmentation, resampled to 300 samples per segment.
- Training data described as 6,075 normal / 3,477 abnormal segments; evaluation on >95,000 MIT-BIH segments.
- Models were trained on normal beats only, using quantization-aware training (FP32→INT8), and anomaly detection via reconstruction-error thresholding with µ+σ.
- Reconstruction-error thresholds were 0.08192 for the DNN autoencoder and 0.01808 for the CNN autoencoder.
- BLE/WiFi transmission was mentioned only for its energy consumption and privacy implications, not for dosimetry.

### 2. **Main Conclusions**: What were the key dosimetry results?
- **Dosimetry results: None.** No SAR, field strength, power density, or exposure values are reported in the paper.
- The reported conclusions concern TinyML ECG performance instead:
  - Best DNN autoencoder: 84% recall, 79% F1-score, ~180 KB model size, and 9 ms inference latency on ESP32-S3.
  - Accuracy of 69.68% (DNN) and 68.98% (CNN), improving to 82.37% and 75.48% after refined evaluation.
  - Recall drops after FP32→INT8 quantization.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
- Record-specific false positives/negatives arising from ectopic/bigeminy patterns.
- Morphology deviations affecting detection: P-wave, ST/T changes, QRS width, and bundle branch block in MLII.
- Signal artifacts such as baseline wander and distortion.
- RR-interval variability.
- Single-lead sensitivity limitations for MIT-BIH ECG analysis.