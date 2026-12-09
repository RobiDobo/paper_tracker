# Summary for Sub-100uW_Multispectral_Riemannian_Classification_.pdf

Based on the extracted details from "Sub-100uW_Multispectral_Riemannian_Classification_.pdf":

**1. Core Method**: What did they do?
- Implemented an EEG motor-imagery Riemannian classifier on a Vega RISC-V MCU/SoC.
- Used a multispectral approach with 18 IIR Butterworth filters covering 4–40 Hz.
- Applied regularized covariance estimation, followed by whitening and matrix-logarithm tangent-space mapping.
- Implemented mixed-precision quantization for embedded inference: 12-bit IIR filter coefficients, 16-bit SOS intermediates, 16/11-bit whitening, and floating-point matrix logarithm.
- Characterized electrical operation at 50–350 MHz / 0.6–0.8 V for classifying a 3.5 s EEG window.

**2. Main Conclusions**: What were the key dosimetry results?
- **None.** The paper contains no non-ionizing radiation dosimetry methods, exposure data, or results.
- No SAR, EMF field strength, power density, exposure limits, or human-exposure measurement methods are reported.
- The reported results are electrical/computational only: 75.1% 4-class accuracy at 198 µJ and 16.9 ms per inference, approximately 57 µW continuous.

**3. Limitations / Future Work**: What are the gaps mentioned by the authors?
- No dosimetry limitations or future work are mentioned in the extracted sections, because dosimetry is not addressed.
- The final extracted section consists only of references [1]–[59] on EEG-based brain-computer interfaces, Riemannian classification, and low-power embedded inference, followed by author biographies.