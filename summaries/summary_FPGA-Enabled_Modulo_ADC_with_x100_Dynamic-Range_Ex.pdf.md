# Summary for FPGA-Enabled_Modulo_ADC_with_x100_Dynamic-Range_Ex.pdf

Based solely on the provided excerpts:

**1. Core Method**: What did they do?
- Developed an FPGA-based mixed-signal modulo ADC that folds signals into $[-λ, λ)$, with $λ = 0.1$ V in tests.
- Uses digital calibration and counting to unwrap the folded samples.
- Achieves dynamic-range expansion factor $ρ > 100$ over $>400$ kHz bandwidth.
- Evaluated reconstruction approaches including direct reconstruction and the RSoD algorithm, in the context of unlimited sampling theory, modulo ADC hardware prototypes, and reconstruction algorithms (references 8–36).

**2. Main Conclusions**: What were the key dosimetry results?
- **None.** The excerpts contain no non-ionizing radiation dosimetry methods, data, or results, and no exposure measurements or limits are reported.
- The reported technical results are instead:
  - Direct reconstruction yields 44 dB SINAD.
  - The RSoD algorithm maintains ~23 dB reconstruction SNR at large $ρ$ where other methods degrade.

**3. Limitations / Future Work**: What are the gaps mentioned by the authors?
- No dosimetry-related limitations or future work are described in the provided excerpts; the second excerpt is only a scrambled bibliography (references 8–36).
- The only performance gap noted is that other reconstruction methods degrade at large $ρ$, whereas RSoD maintains ~23 dB reconstruction SNR.