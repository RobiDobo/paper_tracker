# Summary for ZTA-Q__an_Open-source_RISC-V_Platform_for_Accurate.pdf

Based on the technical details provided, here is the structured summary for **ZTA-Q**:

1. **Core Method**:
   The authors developed ZTA-Q, an open-source RISC-V platform optimized for quantized CNN inference on edge FPGAs. The core innovation is a hardware-based, two-stage rounding post-MAC (Multiply-Accumulate) datapath that natively supports both per-tensor and per-channel INT8 quantization. By offloading these rounding computations from the CPU to the acceleration engine, the architecture minimizes data-movement overhead and improves processing efficiency.

2. **Main Conclusions**:
   The primary performance outcome of the study is the preservation of model fidelity. The implementation successfully reduces the quantization-induced accuracy drop to within 0.25 percentage points compared to the original model, demonstrating that hardware-accelerated quantization is a viable strategy for maintaining high-performance deep learning on resource-constrained edge hardware.
   *(Note: As specified in the source text, there are no findings related to dosimetry, as this is a computer architecture research paper and does not involve radiation measurement.)*

3. **Limitations / Future Work**:
   The provided text does not explicitly detail the specific limitations or future research directions proposed by the authors. However, based on the scope of the project, potential gaps typically addressed in this field include the scalability of the two-stage rounding logic to different precision formats (e.g., INT4 or FP8), the adaptation of the datapath to non-CNN transformer-based architectures, or the further optimization of FPGA resource utilization for even smaller edge-device footprints.