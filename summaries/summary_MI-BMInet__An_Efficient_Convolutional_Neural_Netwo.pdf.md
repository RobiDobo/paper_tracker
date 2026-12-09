# Summary for MI-BMInet__An_Efficient_Convolutional_Neural_Netwo.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry** content.

### 1. Core Method: What did they do?

They developed **MI-BMInet**, a tiny EEG-based motor-imagery CNN for brain-machine interface classification, focused on efficiency rather than dosimetry:

* **Automatic channel selection** for EEG motor-imagery classification, including reduction from 64 channels to 10 channels in one configuration.
* **32-to-8-bit quantization-aware training**, using STE then RPR.
* **Manual deployment on RISC-V PULP platforms** — Mr. Wolf and Vega MCUs — using SIMD instructions and parallel cores.
* **Evaluation datasets:**
  * BCI IV-2a: 9 subjects, 22 channels, 250 Hz
  * Physionet MM/MI: 105 subjects, 64 channels, 160 Hz
* Discussion of EEG spatial-filter activations, including around F7/F8, and appendix tables on electrode configurations (Table VI) and classification accuracy/kappa (Table VII).

### 2. Main Conclusions: What were the key dosimetry results?

**There are no dosimetry results.** No SAR, incident power density, electric/magnetic field strength, absorbed dose, or EMF exposure assessment methods, data, or results are reported.

The reported conclusions are about classification accuracy and computational energy only:

* **BCI IV-2a accuracy:** 86.32% / 80.37% / 76.03% for 2-/3-/4-class tasks
* **Physionet MM/MI accuracy:** 82.79% / 74.92% / 65.62% for 2-/3-/4-class tasks
* A two-class result of **82.51% accuracy** is also reported with channel reduction to 10 of 64 channels.
* **Model size:** 6.08k / 4.23k parameters and 2.21M / 1.51M MACCs
* **Computational energy/latency on PULP MCU:** ~10 mW consumption, 30–115 µJ per inference on Mr. Wolf/Vega; headline result of 30 µJ and 2.95 ms per inference.

These energy/power figures refer to MCU computation, not radiation exposure.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No dosimetry-related limitations or future work are mentioned in the extracted sections, because radiation dosimetry is out of scope for the paper.

The extracted text contains continued references, author biographies, and appendix EEG tables in Part 6, with no EMF exposure, SAR, or safety-limit gaps discussed.