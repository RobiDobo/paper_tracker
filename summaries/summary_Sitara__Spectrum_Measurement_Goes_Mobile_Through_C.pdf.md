# Summary for Sitara__Spectrum_Measurement_Goes_Mobile_Through_C.pdf

Based on the technical details provided, here is the structured summary for the "Sitara" paper:

### 1. Core Method
The authors developed "Sitara," a low-power, mobile, software-defined radio (SDR) platform designed for crowdsourced spectrum monitoring. The system architecture integrates a Texas Instruments CC1200 transceiver with an nRF52840 SoC to capture raw IQ samples, RSSI, and phase data in the 910 MHz ISM band. The methodology involves:
*   **Data Acquisition:** Capturing spectrum data at a maximum sampling rate of 104 kS/s using SPI DMA transfers.
*   **Localization:** Mapping path loss and interpolating signal strength by associating GPS-coordinated timestamps with distributed RSSI measurements.
*   **Processing:** Offloading captured data to a cloud server to perform multi-node correlation and signal demodulation using GNU Radio, enabling large-scale RF environmental modeling without static infrastructure.

### 2. Main Conclusions
The study focuses on wireless communication hardware design and mobile data throughput efficiency rather than dosimetry or health-related outcomes. Key performance findings include:
*   **Power Efficiency:** The hardware operates within a power consumption envelope of 18 mW to 180 mW.
*   **Data Performance:** The system achieves a peak Bluetooth 5 data throughput of approximately 1.3 Mbps.
*   **Utility:** The platform successfully demonstrates the feasibility of using mobile, distributed sensor nodes to perform transmitter localization and large-scale RF characterization, proving that crowd-sourced data can effectively replace static sensor infrastructure.

### 3. Limitations / Future Work
*   **Dosimetry/Safety Gap:** The document explicitly notes that the research is restricted to radio frequency (RF) signal acquisition and propagation modeling. It contains **no technical methods, dosimetry measurements, or health-related safety assessments** regarding non-ionizing radiation.
*   **Scope:** The current scope is limited to the engineering and deployment of the hardware for signal environment modeling. Future work is implied to focus on the expansion of the distributed network and the optimization of the RF characterization algorithms rather than biological or safety-based evaluation.