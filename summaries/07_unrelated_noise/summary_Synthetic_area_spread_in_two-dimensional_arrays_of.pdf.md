# Summary for Synthetic_area_spread_in_two-dimensional_arrays_of.pdf

### 1. Core Method: What did they do?

This paper studies **superconducting quantum interference filter (SQIF) magnetometry** in 2D SQUID arrays, not non-ionizing radiation dosimetry.

* **Mathematical model:** Modeled 2D SQUID/SQIF arrays with bare loops using Kirchhoff current-conservation matrices, inductance matrices, and flux-quantization conditions distinguishing SQUID loops from bare loops. Junctions were described by resistively-shunted junction (RSJ) equations for identical, overdamped Josephson junctions.
* **Simulation:** Used InductEx-derived inductances, the central-bias limit, and an added bare-loop term in Eq. 8. Simulated at parameters such as 9.6 Ω shunt resistance and 250–490 μA critical current.
* **Fabrication:** SEEQC Nb/AlOx/Nb devices on 150-mm high-resistivity Si wafers, Jc = 4.5 kA/cm², Ti/PdAu/Ti sheet resistance 4.0 Ω/sq. Junctions were 2 μm², 50–100 fF, with ~80% yield at 4.2–8 K.
* **Measurement:** Cryogenic, ultra-low-noise 4-point voltage-current and voltage-magnetic-flux measurements. Tested Batch A (9.6 Ω, 55 μA) and Batch B (7.2 Ω, 70 μA), including a 16×16 control (Ic = 835 μA, bias 838.5–870 μA) and a 46×16 bare-loop device (Ic ≈ 820 μA, bias 832–846 μA).

### 2. Main Conclusions: What were the key dosimetry results?

**There are no non-ionizing radiation dosimetry results.** No dosimetry methods, exposure quantities, SAR, absorbed dose, or exposure limits are reported.

The key technical results instead were:

* Derivation of the synthetic area relation **a′ = aJ + CaB**, showing bare loops induce an effective incommensurate area spread.
* Simulated voltage-magnetic flux responses for bare-loop and synthetic-area devices matched closely.
* Experimentally, the 16×16 control showed **no anti-peak**, whereas the 46×16 bare-loop device showed a **strong synthetic-area anti-peak**, supporting the model.
* Sensitivity was discussed only broadly as transfer function dV/dBExt or noise sensitivity in pT/√Hz.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No specific dosimetry future work is reported. The stated model limitations are:

* **Noise and capacitance omitted** from the RSJ equations, despite fabricated junctions having 50–100 fF capacitance.
* **Identical overdamped junction assumption** for all junctions in the array.
* Use of the **central-bias limit** and InductEx-derived inductances in simulations.
* Sensitivity is treated broadly, with no specific numeric dosimetry-equivalent performance reported in the extracted details.