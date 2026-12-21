# Summary for XDOTP16__A_Packed-INT16_Dot-Product_Custom_Instruc.pdf

Based on the extracted details, this paper contains **no dosimetry-related methods, data, or results**. It is about a RISC-V custom instruction for packed INT16 dot products.

### 1. Core Method: What did they do?
- Implemented **XDOTP16**, a packed signed INT16 dot-product RISC-V instruction, in a five-stage FPGA pipeline.
- Implemented the design in Vivado targeting 100 MHz.
- Verified the implementation using riscv-arch-tests and injected-fault detection.
- Benchmarked XDOTP16 against a scalar MUL baseline on dot, fir, and matmul kernels.

### 2. Main Conclusions: What were the key dosimetry results?
**There are no dosimetry results.** No non-ionizing radiation dosimetry methods, data, or results are present.

The actual technical results reported are:
- **Performance:** 1.53–1.81× speedups over the scalar MUL baseline on dot, fir, and matmul kernels at 100 MHz.
- **Implementation / Timing closure at 100 MHz:** 4,650 LUTs, 3,691 registers, 5 DSP48E2 slices, WNS +1.979 ns.
- **Cost of XDOTP16:** Adds two DSP48E2 slices. LUT/register differences were below 1.5% and were treated by the authors as optimization noise, with XDOTP16 off the critical path.
- **Verification:** 51 of 64 riscv-arch-tests passing as supported, and 9 of 10 injected faults detected.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
No dosimetry limitations are mentioned. The gaps/issues reported in the extracted sections are board-implementation issues:
- Overwritten default IMEM contents.
- IMEM word 0 corruption, fixed by changing the Enable Port Type.
- PL clock actually running at 187.498 MHz rather than the intended 100 MHz.
- Incomplete fault detection coverage in testing (9 of 10 faults detected).