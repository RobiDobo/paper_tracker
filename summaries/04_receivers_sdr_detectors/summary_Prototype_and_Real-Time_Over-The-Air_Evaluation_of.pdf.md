# Summary for Prototype_and_Real-Time_Over-The-Air_Evaluation_of.pdf

Based on the provided technical details, here is the structured summary:

### 1. Core Method
The authors designed and experimentally validated a real-time **28 GHz Integrated Sensing and Communication (ISAC) testbed**. The hardware architecture utilizes a **Xilinx RFSoC 4x2 platform** paired with Sivers Semiconductors (EVK02004/02001) front-ends. The system employs a 4×4 uniform rectangular array (URA) capable of analog beamsteering (±40° azimuth, ±30° elevation) to achieve an EIRP of 35 dBm. Key technical methods include:
* **Signal Processing:** Implementation of time-domain and frequency-domain matched filtering, packet detection, frequency offset correction, and channel estimation.
* **Beam Alignment:** Utilizing radar-assisted synchronization to improve beam alignment for vehicular networks.
* **System Calibration:** Verification of antenna gain patterns (25 dBi) using the Friis transmission equation and performance characterization of noise floors, saturation levels, and processing latency.

### 2. Main Conclusions
The research focused strictly on communication and radar performance metrics; consequently, **there are no dosimetry results.** The key conclusions reported by the authors relate exclusively to:
* **System Throughput:** Achieving a peak communication throughput of 0.20 Gbps.
* **Estimation Accuracy:** Optimization of radar range and azimuth estimation through internal timing synchronization and FPGA resource utilization.
* **Hardware Efficiency:** Successful characterization of latency, power consumption, and FPGA resource usage (BRAM, DSP, FF, LUT) for real-time ISAC operations.

### 3. Limitations / Future Work
While the provided text details the hardware and signal processing focus of the authors, it does not explicitly outline future work related to safety or dosimetry. Based on the documentation provided:
* **Absence of Dosimetry:** The authors do not address non-ionizing radiation safety, Specific Absorption Rate (SAR), or Power Density (PD) assessments.
* **Scope Gap:** The paper is scoped entirely toward RF system performance, hardware integration, and signal processing efficiency rather than biological exposure analysis or compliance with human safety standards.
* **Standards Context:** The citation of 3GPP standards (TS 38.101-2) is limited to radio transmission and reception parameters for system implementation, not for human safety exposure analysis.