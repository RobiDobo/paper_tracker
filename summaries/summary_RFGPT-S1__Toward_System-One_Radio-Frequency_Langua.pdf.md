# Summary for RFGPT-S1__Toward_System-One_Radio-Frequency_Langua.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry content in any part**. It is about an RF language model for 6G perception, not exposure assessment.

### 1. Core Method: What did they do?
- Introduced **RFGPT-S1**, a "system-one" RF language model for fast, calibrated RF perception decisions for 6G networks.
- Input processing uses **IQ-to-STFT spectrograms**.
- Architecture uses a **shared softmax / shared linear head on the language model's last hidden state** to output typed probabilities, instead of autoregressive generation.
- Training is described as **two-stage AR-to-S1 training**.
- Target RF tasks include **modulation classification and overlap detection** from spectrogram inputs.
- Evaluation covers latency modelling, confidence calibration, inference-speed / throughput benchmarks on **synthetic RF captures**, decision accuracy and probability calibration versus autoregressive generation, and sim-to-real spectrum classification performance.

### 2. Main Conclusions: What were the key dosimetry results?
**None reported.**

Across Parts 1-5, there are:
- No SAR methods, data, or results
- No incident / absorbed power density measurements
- No E/H-field, field strength, or absorbed-dose measurements
- No exposure-limit or compliance assessments

Part 5 consists entirely of bibliographic references [10]–[56] on RF foundation models, LLMs, and related wireless topics.

The paper's actual (non-dosimetry) focus is on fast, calibrated system-one RF decisions via the shared head versus autoregressive generation.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
**No dosimetry limitations or future work are reported**, because no dosimetry study was performed.

Based solely on the extracted scope, the work is limited to:
- Synthetic RF captures for latency/throughput and inference-speed benchmarks
- Sim-to-real spectrum classification performance

No real-world exposure measurements, SAR validation, or compliance testing against limits are presented or discussed.