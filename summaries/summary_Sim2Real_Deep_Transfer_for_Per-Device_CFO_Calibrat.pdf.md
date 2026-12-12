# Summary for Sim2Real_Deep_Transfer_for_Per-Device_CFO_Calibrat.pdf

Based solely on the extracted details provided:

### 1. **Core Method**: What did they do?
The paper describes a **Sim2Real deep transfer DNN for per-device Carrier Frequency Offset (CFO) calibration in OFDM SDR receivers**.

- **Pre-training:** DNN pre-trained on synthetic hardware impairments (simulation).
- **Fine-tuning:** Fine-tuned on **1,000 real frames per device**.
- **Test setup:** USRP B210, USRP N210, and HackRF One platforms under indoor multipath, using real DQPSK frames at 1.92 MHz, 128-symbol length, 32 cyclic prefix (CP).

This is a communications signal-processing method, not a dosimetry method.

### 2. **Main Conclusions**: What were the key dosimetry results?
**There are no dosimetry results.**

The extracted details contain no non-ionizing radiation dosimetry methods, data, or results — no SAR, power density, field strength, exposure assessment, or compliance evaluation against ICNIRP/IEEE limits.

The key results reported instead are communications performance improvements versus CP-based CFO estimation:
- Up to ~48% BER improvement after per-device fine-tuning
- 30× BER reduction versus CP-based methods across the tested platforms

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No dosimetry-related limitations or future work are mentioned in the extracted details, because dosimetry is not addressed.

For the method itself, the extracted details imply a per-device requirement: the DNN must be fine-tuned with 1,000 real frames for each specific SDR platform (USRP B210, USRP N210, HackRF One) to achieve the reported performance.