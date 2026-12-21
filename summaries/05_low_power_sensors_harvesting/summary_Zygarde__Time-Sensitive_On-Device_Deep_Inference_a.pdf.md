# Summary for Zygarde__Time-Sensitive_On-Device_Deep_Inference_a.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results** — no SAR, power density, field strength, or exposure measurements are reported at any point.

### 1. Core Method: What did they do?

The paper describes **Zygarde**, an energy- and accuracy-aware imprecise-computing scheduler for DNN inference on intermittently powered microcontrollers (MSP430).

Key components:
- Training agile DNNs with a layer-aware contrastive loss using Siamese networks
- Constructing per-layer semi-supervised k-means classifiers with utility thresholds for early-exit prediction
- An EDF-based real-time scheduler adapted for intermittent operation, using $E_{man}/E_{opt}$ thresholds
- $\eta$-factor modeling of intermittent energy events from solar, RF, and footstep/kinetic harvesting to predict energy availability
- Evaluation of scheduler performance, early termination, capacitor sizing, and CHRT clock accuracy

RF energy harvesting was tested with a Powercast transmitter-receiver pair varied over 1–5 feet to achieve different $\eta$-factors for harvesting efficiency and scheduling throughput only — not for exposure assessment.

Evaluated on MNIST, ESC-10, CIFAR-100, and Visual Wake Words.

### 2. Main Conclusions: What were the key dosimetry results?

**None. No dosimetry results are presented.**

The reported conclusions are about scheduling performance:
- Up to **26% lower execution time** (stated as 5–26% overall) compared to EDF
- **9%–34% more tasks scheduled** than EDF
- Visual-sensing evaluation: **93% of jobs scheduled** with 61% sign-recognition and 85% shape-recognition accuracy versus SONIC baselines

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

The excerpts mention:
- Limitations of the $\eta$-factor approach for energy-harvesting prediction and convergence, e.g., kinetic harvester $\eta = 0.65 \approx 65\%$ accuracy
- Discussion of Zygarde scheduler limitations in the concluding section