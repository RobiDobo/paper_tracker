# Summary for A_Bi-Stage_Framework_for_Automatic_Development_of_.pdf

Based strictly on the provided text, please note that this paper describes a framework for **automatic design of pixel-based antenna structures**, and **does not address non-ionizing radiation dosimetry**. Here is the structured summary:

**1. Core Method**  
The paper introduces a **bi-stage framework** for automatic design of pixel-based antennas:  
- **Stage 1 (Topology Search):** Exhaustive topology search on a **3×3 pixel lattice** with **12 auxiliary ports** on an **FR-4 substrate**, involving global optimization of pixel interconnections via an **Internal Multi-Port Method (IMPM)**.  
- **Stage 2 (Local Tuning):** Surrogate-assisted **trust-region local tuning** of geometric dimensions, using **reflection-coefficient** or **feature-based objectives**.

**2. Main Conclusions**  
The framework successfully achieves design requirements for specific antenna types:  
- **Broadband monopole:** operates in the **3.74–10 GHz** range with **< −10 dB** performance.  
- **Dual-band monopole:** operates in **≈2.66–4.06 GHz** and **≈4.44–6.67 GHz**.  
- **Resource efficiency:** Achieves these results using no more than **36 full-wave EM simulations** (total cost roughly **33–36 simulations**), requiring approximately **0.56–0.6 CPU hours** on dual AMD EPYC 7282 processors.

**3. Limitations / Future Work**  
The provided excerpt does not mention any specific limitations or future work gaps. It only presents the method and the achieved design results.