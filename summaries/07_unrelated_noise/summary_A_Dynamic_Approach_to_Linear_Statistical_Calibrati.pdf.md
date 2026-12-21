# Summary for A_Dynamic_Approach_to_Linear_Statistical_Calibrati.pdf

**1. Core Method**  
- Introduced a **dynamic Bayesian Linear Model (DLM)** in which the regression coefficients evolve as random‑walk processes (β₀ᵗ = β₀(t‑1)+ω₀ᵗ, β₁ᵗ = β₁(t‑1)+ω₁ᵗ).  
- Applied the DLM to microwave‑radiometry time‑series (T‑paired measurements) with centered/scaled data, a normal prior on the transformed temperature, and Sampling Importance Resampling (≈1000 draws) to obtain posterior draws of the calibrated temperature x₀ᵗ = y₀ᵗ − β₀ᵗ.  

**2. Main Conclusions**  
- **Dynamic methods (MD1, MD2)** yielded 3–6 × narrower 95 % credible intervals than static Bayesian approaches (MF1–MB2).  
- Under **constant and stepped gain** patterns they achieved near‑nominal coverage (≈1.0) and low mean‑squared error, with performance unchanged by the number of reference points (2 vs. 5).  
- In **sinusoidal gain** scenarios coverage fell (≈0.6–0.9) and MSE rose, while the methods became unstable when |β₁t|→0 (division‑by‑zero).  
- No SAR or power‑density dosimetry values were reported in this study.  

**3. Limitations / Future Work**  
- **Instability at low β₁t**: division‑by‑zero occurs when the slope approaches zero; robust alternatives (e.g., regularisation, hierarchical priors) are needed.  
- **Scope limited to radiometric (non‑ionizing) instruments**; extending the framework to other calibration contexts (e.g., SAR, power‑density) and incorporating explicit dosimetry metrics is advisable.  
- **Coverage under sinusoidal drift** remains sub‑nominal; future work should explore more flexible drift models or adaptive priors to maintain proper coverage.  
- **Generalisation to higher‑dimensional reference sets** (more than 5 points) and to non‑Gaussian noise structures warrants further investigation.