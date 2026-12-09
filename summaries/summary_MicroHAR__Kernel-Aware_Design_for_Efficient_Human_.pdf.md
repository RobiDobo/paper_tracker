# Summary for MicroHAR__Kernel-Aware_Design_for_Efficient_Human_.pdf

Based on the extracted details provided, this paper is **not about non-ionizing radiation dosimetry**. It contains no methods, data, or results on electromagnetic fields, SAR, power density, or exposure limits.

### 1. Core Method: What did they do?

They designed and evaluated **MicroHAR**, an int8 convolutional model for human activity recognition (HAR) on an nRF5340 Arm Cortex-M33 microcontroller.

- Implemented with CMSIS-NN kernels and int8 post-training quantization
- Evaluated across **16 HAR datasets** using macro-F1, latency, RAM, and flash
- Training/evaluation protocol included AdamW, class-weighted loss, and seeds 0–2
- Compared against folded-layout baselines
- Developed a CMSIS-NN kernel latency model fitted on **1088 layers** to predict unseen model latency
- Reported per-dataset macro-F1 in Tables 9–12, deployment costs in Table 13, and activity-group class mappings in Table 14

### 2. Main Conclusions: What were the key dosimetry results?

**None.** There are no dosimetry results in this paper — no field strengths, SAR values, power density measurements, or exposure assessments are presented.

The key results reported instead are for MicroHAR deployment:
- **80.6% mean macro-F1**
- **67.9 ms latency**
- **17.6 KB peak RAM**
- **153 KB flash** on nRF5340
- Latency model median prediction error: **4.5%** on unseen models

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No limitations or future work related to dosimetry are mentioned in the extracted details, because dosimetry is not addressed in the paper.

The provided extracts also do not state author-discussed limitations or future work for the MicroHAR work itself, so no such gaps can be reported from these details alone.