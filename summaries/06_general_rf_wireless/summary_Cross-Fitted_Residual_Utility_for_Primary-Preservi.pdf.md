# Summary for Cross-Fitted_Residual_Utility_for_Primary-Preservi.pdf

Based on the provided technical details, here is the structured summary:

### 1. Core Method
The authors developed a **"primary-preserving" cognitive receiver architecture** for Automatic Modulation Classification (AMC). The central innovation is **Cross-Fitted Out-of-Fold (OOF) Residual Utility (ERU) learning**. 
*   **Mechanism:** The system uses a "KAN-Fourier" model as a default baseline. It employs a set of candidate classifiers (e.g., IQCC-Former) to generate residual evidence.
*   **Decision Strategy:** A "validation-frozen policy" is applied, where the system only overrides the default model's prediction if the candidate classifier demonstrates positive conditional utility. 
*   **Validation:** The framework avoids global retraining and utilizes 10,000 paired bootstrap replicates to ensure the statistical significance of these interventions.

### 2. Main Conclusions
*   **Performance Gains:** The "Full ERU-RC" system consistently outperformed base models across the RML2016.10A, RML2016.10B, and HisarMod2019.1 datasets. For example, the Hisar configuration achieved a 2.098 percentage point (pp) improvement in accuracy.
*   **Robustness:** The architecture proved resilient against 11 synthetic channel and receiver perturbations, including Carrier Frequency Offset (CFO), I/Q imbalance, and signal fading.
*   **Stability:** The system successfully maintained positive paired utility gains under varied test conditions, confirming that the "retain-or-correct" decision strategy effectively addresses residual error without compromising the integrity of the primary model.

### 3. Limitations / Future Work
*   **Field Irrelevance:** The provided text explicitly states that the paper contains **no information, data, or results pertaining to non-ionizing radiation dosimetry**. Consequently, there are no dosimetry-related gaps or conclusions to report.
*   **Implicit Limitations:** While not explicitly detailed as "future work" in the provided text, the reliance on a "validation-frozen policy" implies that the system's performance is inherently tied to the quality and representativeness of the validation sets used for the policy. Future research would likely need to explore how this framework adapts to non-stationary or "zero-shot" environments where validation data may not fully capture emerging signal interference patterns.