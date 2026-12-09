# Summary for Once-for-All_Channel_Mixers__HYPERTINYPW___Generat.pdf

Based on the extracted details, this paper is **not about non-ionizing radiation dosimetry**. It contains no exposure, SAR, dose metrics, or measurement techniques. It is about TinyML ECG classification.

### 1. **Core Method**: What did they do?
- Developed **HYPERTINYPW**, a generative / hypernetwork compression method for pointwise (1x1) channel mixers for MCU-based, single-lead ECG inference.
- Pointwise INT8 weights are not stored directly. They are **synthesized at load-time and cached** by the hypernetwork, saving flash memory.
- Training used a composite loss: **cross-entropy + focal + knowledge distillation (KD) + soft-F1 + spectral + L1**.
- Evaluated on three ECG datasets: **Apnea-ECG, PTB-XL, and MIT-BIH**.

### 2. **Main Conclusions**: What were the key dosimetry results?
**Dosimetry results: None.** No methods, data, or results related to non-ionizing radiation dosimetry are presented in this paper.

The actual main conclusions reported for the ECG model are:
- Model size: **~225 kB** vs. **~1,422 kB (~1.4 MB)** for a RegularCNN baseline — a **~6.3× reduction**.
- Macro-F1 achieved by the ~225 kB model:
  - Apnea-ECG: **0.7172**
  - PTB-XL: **0.6291**
  - MIT-BIH: **0.5673**
- Latency and energy results are also reported for compression/accuracy trade-offs, with no exposure or SAR measurements mentioned.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
- **Latency/energy are from a virtual proxy model**, not from measurements on real MCU hardware.
- Future work is planned on **mixed-precision HYPERTINYPW** and deployment for INT8 MCU inference within **32–64 kB flash budgets** — well below the current ~225 kB size.