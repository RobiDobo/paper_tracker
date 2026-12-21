# Summary for VORTEX__VLSI_Architectures_for_Efficient_FPGA_Real.pdf

Based on the extracted details, this paper is **not** a non-ionizing radiation dosimetry paper. It contains no dosimetry methods, data, or results in any part.

### 1. Core Method: What did they do?
They developed VORTEX fixed-point VLSI/FPGA architectures for digital predistortion (DPD) recurrent units — MRU, CRU, and CRU-R — evaluated on a 2.4 GHz Doherty power amplifier dataset with 200 MHz bandwidth.

Key elements:
- Phase-normalized / phase-renormalized, envelope-augmented inputs
- Fixed-point preprocessing with a shared CORDIC for envelope calculation and phase normalization, plus FIR filtering
- Co-rotated complex hidden states and unrotated envelope states, with MRU/CRU gating
- Analysis of hardware loop latencies and computational costs
- Training in float, fixed-point PWL-32 at W=8/12/14, and HW-exact fine-tuning
- Implementation on AMD RFSoC 4x2 at 320 MHz, achieving 611.9 MSa/s

### 2. Main Conclusions: What were the key dosimetry results?
**None.** No non-ionizing radiation dosimetry results are presented.

The actual reported DPD results are:
- NMSE, ACPR (improving from -31.5 dBc without DPD), and EVM
- FPGA resource utilization: LUT/FF/DSP/BRAM, throughput (611.9 MSa/s at 320 MHz), power and efficiency
- Logic efficiency in GOP/s/kLUT and energy efficiency in MSa/s/W: CRU is approximately 14% above MRU in logic efficiency and approximately 2.4x higher in energy efficiency — 41.09 vs. 16.82 MSa/s/W — attributed to reduced multiplier-dominated power

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
No dosimetry limitations or future work are mentioned, because the topic is unrelated to dosimetry.

The extracted details also do not list specific DPD limitations or future work. The final part contains only author biographies, with research interests in power-amplifier linearization, signal processing, and microwave antenna components.