# Summary for Hardware_Accelerated_SDR_Platform_for_Adaptive_Air.pdf

Based on the extracted details, this paper contains **no dosimetry-related content** — no methods, data, or results on electromagnetic exposure, SAR, or field-strength measurements.

### 1. **Core Method**: What did they do?
The paper describes a hybrid FPGA-based hardware-accelerated SDR platform for flexible, low-power adaptive 5G air interfaces:
- Implementation on a Xilinx Zynq-7045 with RFNoC and partial reconfiguration
- 300 MHz FPGA timing, up to 80 Msps I-Q streams
- AXI/DMA-based parametric and partial reconfiguration
- RFNoC-based architecture using CHDR/VITA-49 over 10 GbE
- Discussed use case: fine-grained C-RAN decomposition, e.g., requiring 7.36 Gbps CPRI for an 8-antenna, 20 MHz LTE remote radio head

### 2. **Main Conclusions**: What were the key dosimetry results?
**None.** There were no dosimetry results presented.

The paper contains no discussion or reporting of:
- SAR
- Electric or magnetic field strength
- Incident power density
- EMF exposure
- Exposure limits
- E/H-field measurement procedures

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No dosimetry-related limitations or future work are mentioned, as dosimetry is not addressed in the paper.

For its actual topic, the extracted details note **FPGA partial reconfiguration challenges** as a key issue in the RFNoC-based SDR architecture, along with the high-throughput requirements exemplified by the C-RAN/CPRI use case.