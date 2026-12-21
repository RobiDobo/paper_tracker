# Summary for ECG-LDC__A_Hardware-Efficient_Low-Dimensional_Comp.pdf

Based solely on the extracted details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results**. It is about ECG arrhythmia classification.

### 1. **Core Method**: What did they do?
They developed **ECG-LDC**, a hardware-efficient FPGA-based ECG arrhythmia classifier:

- Uses dual encoders: one for **morphological features** and one for **RR-interval features**
- Uses binary **XOR/XNOR operations** with low-dimensional hypervector encoding
- Uses separate morphological and RR-interval hypervector codebooks stored in **BRAM** and fed via **AXI-Stream**
- Dedicated per-feature codebooks were used for each feature type
- Selected configuration is 1-bit
- Implemented and evaluated on **Pynq-Z2** and the **MIT-BIH** dataset

### 2. **Main Conclusions**: What were the key dosimetry results?
**There are no dosimetry results.** No SAR, incident power density, E/H-field strength, or exposure-limit assessment is reported.

The key reported results are for ECG classification instead:

- **97.18% accuracy** with **3.86 kB memory footprint**
- Morphological features outperform RR-interval features: **F1 79.68% vs 45.29%**
- Dedicated per-feature codebooks improve sensitivity by **4.47%** and F1 by **3.44%**
- Hardware utilization: **5652 LUTs, 0 DSPs**
- Performance: **23.9 µs core latency, 24,430 beat/s throughput**

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No limitations or future work are stated in the provided extracts. The final section provided contains only bibliography entries [14]-[24] citing ECG arrhythmia classification work with CNNs, transformers, and FPGA accelerators.