# Summary for Beyond_Feasibility__Efficient_and_Robust_On-Device.pdf

Based on the extracted technical details from the paper, here is the structured summary:

### 1. Core Method: What did they do?
* **Hardware & System Implementation:** Developed **CLOC**, an efficient and robust on-device Downlink Time Difference of Arrival (DL-TDoA) localization system using the Qorvo DWM3001CDK platform (featuring the DW3110 radio compliant with IEEE 802.15.4z).
* **Signal Processing Optimization:** Implemented optimized Channel Impulse Response (CIR) extraction using Direct Memory Access (DMA) over a 32 MHz SPI interface to handle 1016-sample buffers ($CIR_P$ and $CIR_S$) on resource-constrained microcontrollers. 
* **Ranging & Interference Mitigation:** Utilized high-resolution single-sided two-way ranging (SS-TWR) via clock detuning to mitigate timestamp quantization errors, parabolic peak interpolation for amplitude-invariant ranging, and a **key-switching mechanism** for Scrambled Timestamp Sequences (STS) to isolate concurrent signals into distinct accumulators and enhance multi-responder interference rejection.

### 2. Main Conclusions: What were the key dosimetry/exposure results?
* *Note on Dosimetry:* The paper focuses exclusively on Ultra-Wideband (UWB) wireless systems, indoor localization protocols, and physical layer metric processing rather than human electromagnetic exposure or non-ionizing radiation dosimetry (i.e., no Specific Absorption Rate [SAR] or exposure evaluations were conducted).
* **Localization & Robustness Results:** 
  * Under normal (interference-free) conditions, both preamble-based ($CLOC_P$) and STS-based ($CLOC_S$) variants achieved high localization accuracy with median errors ranging from 16.6 cm to 22 cm. However, $CLOC_S$ successfully shortened the error tail at higher percentiles ($p_{99}$).
  * Under UWB interference, $CLOC_P$ experienced a severe drop in reliability (rejection rates $>50\%$ and median errors increasing by up to $44\%$), whereas $CLOC_S$ demonstrated high robustness, suffering only marginal performance degradation.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
*(Based on the provided text, specific explicit limitations or future work directions regarding the algorithmic or hardware gaps were not detailed in the extracted snippets, other than noting the resource constraints of microcontrollers which the system successfully mitigates via DMA and optimized memory/data transfer strategies.)*