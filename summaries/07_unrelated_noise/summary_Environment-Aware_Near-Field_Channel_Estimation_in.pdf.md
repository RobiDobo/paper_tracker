# Summary for Environment-Aware_Near-Field_Channel_Estimation_in.pdf

**1. Core Method**  
The authors propose a virtual‑object‑map (VOM)–based environment‑aware framework for near‑field channel estimation in integrated sensing and communication (ISAC). The approach:  
- Uses monostatic sensing echoes and applies background projection (**QH**) to suppress static clutter.  
- Performs economy‑size SVD on the projected sensing echo to extract dominant extended‑target/scatterer spatial directions, with MUSIC used for target localization.  
- Fuses dynamic‑target spatial information with VOM‑derived quasi‑static path data to form a reduced‑dimensional channel representation.  
- Estimates channel coefficients via diagonal scaling (**Ψ**) and weighted regularized least squares from quantized pilot feedback.  
- Simulations use Sionna RT ray tracing (7 GHz street‑canyon scenario, 32×32 arrays, 64 pilots, 20 dB SNR, 6‑bit quantization). The same VOM can be reused as the target moves.

**2. Main Conclusions: Key Dosimetry Results**  
No dosimetry results are reported. The excerpt explicitly states that it contains no non‑ionizing radiation dosimetry methods, data, or results (e.g., SAR, absorbed power density, exposure limits, compliance testing, or biological effects).  

The performance conclusions presented relate solely to wireless channel estimation: the proposed method achieves the lowest normalized mean‑square error (NMSE) compared with VOM‑only, sensing‑only, and OMP‑polar baselines, and approaches full‑dimensional least‑squares (LS‑full) accuracy while requiring substantially reduced pilot and feedback overhead. VOM‑only and sensing‑only methods exhibit error floors.

**3. Limitations / Future Work**  
No specific limitations or future‑work gaps are mentioned in the provided excerpt. Because the text contains no dosimetry content, no gaps related to radiation dosimetry, exposure assessment, or compliance can be identified from this section.