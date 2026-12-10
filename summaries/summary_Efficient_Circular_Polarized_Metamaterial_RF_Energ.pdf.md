# Summary for Efficient_Circular_Polarized_Metamaterial_RF_Energ.pdf

### 1. Core Method

* **Simulation approach:** Full-wave CST Microwave Studio simulations of a grounded multilayer spiral split-ring metamaterial RF energy harvester.
* **Structure:**
  - 254 µm LCP substrate, $\varepsilon_r = 3$, $\tan\delta = 0.003$
  - 10.7 mm foam spacer, $\varepsilon_r = 1.01$, $\tan\delta = 0.001$
  - 35 µm copper spiral resonators: $a = 33.31$ mm, $r_1 = 14.72$ mm, $r_2 = 10.91$ mm, $r_3 = 6.51$ mm, $g = 2.02$ mm
  - 50 $\Omega$ load connected via a 0.8 mm via, with grounded backing
* **Excitation:** Normal and oblique plane-wave incidence in the z-x and z-y planes at Wi-Fi frequencies, for both left-circular polarization (LCP) and right-circular polarization (RCP).
* **Metrics computed:**
  - Absorbance: $A = 1 - |R_{++}|^2 - |R_{-+}|^2$
  - Load power efficiency: $\eta = P_L / P_{in}$
  - Power-density distribution to separate power delivered to the load from dielectric and metallic losses
  
  No biological SAR or human-exposure dosimetry was performed; "dosimetric" here refers only to electromagnetic power absorption and harvesting efficiency.

### 2. Main Conclusions

* **Polarization selectivity at 2.45 GHz:** Only the LCP resonator resonates. LCP absorption and efficiency are high, whereas RCP absorption and efficiency are very low.
* **Efficiency and bandwidth:** At 2.45 GHz, $\eta = 91\%$ for LCP. Efficiency remains $>80\%$ over 2.32–2.65 GHz, a 13.3% FWHM bandwidth.
* **Reflection and loss:** Co- and cross-polarized reflectances are $<0.3$. Power-density results show power is concentrated in the load resistor rather than lost to dielectric or metallic dissipation.
* **Angular stability:** $\eta$ remains $>80\%$ up to $\theta = 22^{\circ}$ in the z-x plane and $\theta = 18^{\circ}$ in the z-y plane, corresponding to beamwidths of $44^{\circ}$ and $36^{\circ}$, respectively.

### 3. Limitations / Future Work

* **Simulation-only in the extracted details:** No fabrication, measurement, or experimental validation is reported.
* **No biological dosimetry:** No SAR, tissue phantom, on-body, or human-exposure assessment was performed, so safety and tissue interaction are not evaluated.
* **Functional limitations inherent to the results:** The harvester is effective for LCP but not RCP, and high efficiency is maintained only within a limited oblique incidence range of $18^{\circ}$–$22^{\circ}$ from normal.

No additional future-work items are stated in the extracted details.