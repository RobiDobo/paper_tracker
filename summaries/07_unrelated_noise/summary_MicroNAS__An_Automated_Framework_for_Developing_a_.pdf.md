# Summary for MicroNAS__An_Automated_Framework_for_Developing_a_.pdf

Based solely on the extracted details provided:

### 1. **Core Method**: What did they do?
This paper does **not** present a dosimetry method. It describes **MicroNAS**, a memory-guided neural architecture search framework for developing an IMU-based fall detection system for lower-limb amputees on a **320 KB ESP32 microcontroller**.

Key design elements reported:
- Participants: **30 controls and 5 lower-limb amputees**
- Sensors: **100 Hz shank-mounted IMU sensors**
- Preprocessing: Sliding windows with **90%-overlap**, and **120-sample IMU windows**
- Models: MicroNAS-optimized **1D CNN and GRU** models, constrained to 320 KB ESP32 runtime memory
- Comparison: Against ensemble models and H2O-AutoML models
- Evaluation: **F1-score** and **Wilcoxon Signed-Rank tests**

### 2. **Main Conclusions**: What were the key dosimetry results?
**There are no dosimetry results.**

The extracts explicitly state there are no non-ionizing radiation dosimetry methods, data, or results, and no exposure, SAR, or field-intensity measurements.

The actual conclusions of the paper were about fall detection performance:
- MicroNAS 1D CNN achieved **F1 0.64 ± 0.17** with a model size of **198.22 ± 88.80 KB**
- MicroNAS 1D CNN and GRU outperformed ensemble and H2O-AutoML models while fitting the ESP32 memory constraint

Appendix Tables A1–A5 report participant demographics and memory/performance metrics for the IMU-based activity-recognition models, not dosimetry data.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No dosimetry-specific limitations are mentioned because no dosimetry study was performed.

The limitations reported for the fall-detection work were related to:
- **Class imbalance**
- **Laboratory simulation** rather than real-world fall conditions