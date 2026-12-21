# Summary for Distributed_Inference_with_Minimal_Off-Chip_Traffi.pdf

Based solely on the extracted details provided:

**1. Core Method**: What did they do?
- Distributed Transformer inference on Siracusa MCUs for smart glasses using tensor-parallelism across multiple chips.
- The approach minimizes off-chip traffic by eliminating off-chip weight replication and transfers.
- Evaluated on TinyLlama and MobileBERT, reporting computational and electrical metrics such as energy per inference and latency.

**2. Main Conclusions**: What were the key dosimetry results?
- **No non-ionizing radiation dosimetry results are present.** The extracted sections contain no methods, data, or results for SAR, incident power density, field strength, or exposure.
- The key results reported are computational: superlinear speedups of 26.1× (autoregressive, 8 chips), 9.9× (prompt, 8 chips), and 4.7× (MobileBERT, 4 chips).

**3. Limitations / Future Work**: What are the gaps mentioned by the authors?
- No dosimetry limitations or future work are mentioned, because no dosimetry was performed.
- The extracted text only briefly discusses computational limitations: sub-linear GEMM runtime scaling and chip-to-chip transfer overhead, followed by acknowledgements and references on distributed transformer inference.