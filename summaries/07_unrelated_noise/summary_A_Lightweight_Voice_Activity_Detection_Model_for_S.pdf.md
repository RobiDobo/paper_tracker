# Summary for A_Lightweight_Voice_Activity_Detection_Model_for_S.pdf

Based on the extracted details:

### 1. Core Method: What did they do?
They developed a lightweight voice activity detector (VAD) for cochlear implants:
- A **1,309-parameter causal** model consuming **22-channel cochlear-implant envelopes** (22-channel ACE envelopes)
- **Distilled from a larger teacher** model
- Trained/tested on **TIMIT speech mixed with DEMAND/NOISEX-92 noise** at **-5 / 0 / +5 dB SNR**
- A transcutaneous radio-frequency link is mentioned only in passing, with no exposure quantification

### 2. Main Conclusions: What were the key dosimetry results?
**There are no non-ionizing radiation dosimetry results.** No methods, data, or results related to RF/EMF exposure, SAR, or absorbed dose are reported.

Instead, the reported results are for the VAD:
- **F1 = 0.9615 (FP32)** and **F1 = 0.9569 (INT8)**
- **1,309 parameters / 1.28 KB INT8 footprint**
- **0.12 MMACs/s** compute cost

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
- Evaluation was **offline-only**
- **No on-hardware power measurements**
- **No clinical listening tests**