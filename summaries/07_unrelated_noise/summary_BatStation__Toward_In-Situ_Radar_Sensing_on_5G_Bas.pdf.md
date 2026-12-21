# Summary for BatStation__Toward_In-Situ_Radar_Sensing_on_5G_Bas.pdf

Based on the technical details provided, here is the structured summary of the **BatStation** framework:

### 1. Core Method
BatStation is an in-situ, real-time radar sensing framework designed to operate directly on 5G base station uplink resource grids. Its primary methodology includes:
*   **Signal Separation:** It utilizes a **Hampel filter** on DMRS symbols to mitigate outliers and estimate clean Channel State Information (CSI), allowing for the reconstruction and subtraction of 5G interference from the resource grid.
*   **Signal Enhancement:** The system employs **time-resolution enhancement** (via re-FFT) and **subcarrier maximum pooling** to isolate radar pulse signatures from the residual grid.
*   **Detection & Classification:** It uses a **zero-shot template correlation model**—a lightweight 2D convolutional layer—to perform radar existence detection, type classification, and time/frequency localization. This model is initialized via pattern averaging and requires minimal computational overhead (40M MACs per inference).

### 2. Main Conclusions
*   **High Performance:** The system achieves robust detection probabilities (up to 97.02% for PUCCH and 79.23% for PUSCH) and high classification accuracy (up to 97.00%).
*   **Real-Time Efficiency:** The framework operates with low latency (0.11–0.94 ms) and is highly hardware-efficient, requiring only 4,560 parameters.
*   **Robustness:** It effectively functions in the 3.60 GHz CBRS band with an Interference-to-Noise Ratio (INR) of 24.33–38.38 dB without requiring site-specific training data.
*   **Dosimetry:** While the system monitors and localizes RF signals (radar pulses) amidst 5G traffic, the provided documentation explicitly states that it does not contain original methods or results regarding **non-ionizing radiation exposure assessments** (dosimetry).

### 3. Limitations / Future Work
*   **Dosimetry Gap:** The provided text indicates that the paper does not offer insights into dosimetry or long-term non-ionizing radiation exposure assessment.
*   **Scope:** While the framework is highly effective for radar signal sensing, it is specifically optimized for signal separation and classification in the CBRS band; further research would be required to adapt this for general RF exposure monitoring or to integrate it into standard safety compliance dosimetry workflows.