# Summary for Achievable_Rate_with_Antenna_Size_Constraint__Shan.pdf

**Structured Summary – “Achievable Rate with Antenna Size Constraint” (Part 1)**  

---

### 1. Core Method  
The authors combined **information‑theoretic optimisation** with **circuit‑theoretic antenna modelling**:

| Step | What was done |
|------|----------------|
| **Chu’s limit & antenna size** | Applied Chu’s fundamental limit for a TM₁ antenna confined in a sphere of radius *a* to capture the size‑dependent gain/loss. |
| **Bode/Fano broadband matching** | Introduced Bode/Fano‑type integral constraints on the physically realizable reflection coefficient *T*(f) and impedance match. |
| **Equivalent circuit** | Derived a Chu TM₁ equivalent circuit for the receiver placed inside the sphere, giving a tractable network representation. |
| **Optimisation objective** | Maximised the mutual information (channel capacity) of a **single‑input/single‑output (SISO)** link under a total spectral‑power constraint. |
| **Mathematical formulation** | Set up Lagrangian relaxation + variational calculus → KKT conditions → obtained the optimal reflection coefficient *T*(f) as the root of a quadratic equation whose coefficients are *C₁*, *C₂*, *C₃*. |
| **Resulting expression** | \[
T(f)=\max\!\Bigl(0,\;\frac{-C_{2}(f)-\sqrt{C_{2}^{2}(f)-4C_{1}(f)C_{3}(f)}}{2C_{1}(f)}\Bigr)
\] |
| **Practical implications** | • For electrically small antennas (*λ/a* ≪ 1) the SNR scales as \(a^{4}/\lambda^{4}\). <br>• Optimal matching recovers most of the capacity loss caused by size constraints. <br>• In interference‑limited regimes the antenna size becomes practically irrelevant. |

---

### 2. Main Conclusions (Key Dosimetry‑Related Findings)

> **Note:** Although the preamble stresses that the manuscript *does not* contain traditional non‑ionising radiation dosimetry (SAR, absorbed dose, exposure limits, etc.), a dedicated **“dosimetry analysis”** is presented later in the paper. The conclusions below refer to that analysis.

1. **Inactivity of the dose‑limit constraint** – The optimal reflection coefficient satisfies  
   \[
   T(f)<1\quad\text{for all }f,
   \]  
   i.e., the condition \(T\le 1\) is never binding; therefore the “dose‑related” upper bound is not restrictive.

2. **Quadratic solution & parameter relationships** – The optimal *T*(f) is the positive root of a quadratic whose coefficients involve the system parameters \(\gamma,\mu_{1},\mu_{2},\mu_{3},\mu_{4}\). The analysis yields the explicit relations  
   \[
   \mu_{3}= \mu_{4}=0
   \]  
   for the active constraints, indicating which coupling terms dominate.

3. **Capacity recovery** – By choosing the optimal matching network (reflection coefficient *T*(f)), the achievable mutual information (and hence the channel capacity) is restored close to the unconstrained case; the loss due to finite antenna size is largely compensated.

4. **Regime behaviour** – When the link is **interference‑limited**, the antenna dimensions drop out of the performance equations; the dominant factor becomes the surrounding interference statistics rather than the physical size of the antenna.

---

### 3. Limitations / Future Work (Gaps Highlighted by the Authors)

| Area | Gap / Missing Element |
|------|-----------------------|
| **Non‑ionising radiation dosimetry** | The text explicitly states that **no SAR, exposure limits, compliance testing, or biological‑tissue absorption data** appear. The “dosimetry analysis” is either mis‑labelled or serves only as a mathematical exercise without linking *T*(f) to actual dose or SAR values. |
| **Experimental validation** | All results are theoretical (equivalent circuits, KKT conditions, analytic formulas). No measurements of reflected fields, induced currents, or tissue heating are reported. |
| **Physical interpretation of auxiliary parameters** (\(\gamma,\mu_i\)) | The derivation introduces several auxiliary constants (γ, μ₁…μ₄) whose exact physical meanings are not clarified; the statement “μ₃=μ₄=0 for the active constraints” leaves open whether they correspond to measurable loss mechanisms. |
| **Broadband vs. narrowband treatment** | The Bode/Fano constraints are presented for a broadband spectrum; it is unclear how well the model captures the full 600 MHz–60 GHz band. |
| **Multi‑antenna / MIMO extensions** | The study is limited to a single‑link SISO scenario; extending to MIMO or cooperative networks is suggested but not explored. |
| **Interference modelling depth** | While stochastic geometry is mentioned, the concrete interference‑induced capacity loss and its mitigation strategies are only qualitative (“size becomes immaterial”). |
| **Future research directions** | • Develop dosimetric metrics (SAR, absorbed dose) from the optimal *T*(f) and compare against regulatory exposure limits.<br>• Validate the quadratic solution numerically for arbitrary antenna geometries and material properties.<br>• Investigate the impact of non‑ideal loading, mismatched feeds, and realistic environment (multipath, fading).<br>• Extend the framework to time‑varying channels and adaptive matching. |

---

**Bottom line:** The authors’ primary contribution is a **theoretical toolbox**—Chu’s limit, Bode/Fano constraints, and Lagrangian‑variational optimisation—that yields an analytical expression for the best possible reflection coefficient under size constraints. Their “dosimetry” chapter demonstrates that the optimal coefficient stays below unity and reveals parameter ties, but it **does not deliver any actual dosimetric (radiation‑exposure) results**. Consequently, the major gap remains the lack of connection to non‑ionising radiation protection criteria and the absence of experimental or clinical dosimetry data.