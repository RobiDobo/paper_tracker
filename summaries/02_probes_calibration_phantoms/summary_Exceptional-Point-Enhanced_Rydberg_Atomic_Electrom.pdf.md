# Summary for Exceptional-Point-Enhanced_Rydberg_Atomic_Electrom.pdf

### 1. Core Method

A four-level $^{133}$Cs Rydberg EIT electrometer was used for SI-traceable microwave E-field readout via Autler-Townes splitting:

* 852 nm probe, 509 nm coupling, 2 mm beam diameters
* Microwave coupling $|57D_{5/2}\rangle \leftrightarrow |58P_{3/2}\rangle$ at 3.78 GHz

The vapor cell was placed inside a resonant microwave cavity. The cavity:

* Enhances the local field: $E_{\mathrm{cav}}/E_{\mathrm{free}} = \sqrt{FQ}$, $P_{\mathrm{cav}} = P_{\mathrm{free}}/(FQ)$
* Modifies the local density of states to introduce a controllable dissipation difference $\Delta\gamma$
* Shifts the second-order exceptional point from $\Omega_{\mathrm{EP}} = \gamma_c/2$ to $|\gamma_c-\Delta\gamma|/2$

Near the EP the splitting follows $\Delta f \propto \sqrt{\Omega_s}$, rather than the usual linear Autler-Townes response.

Dosimetry was performed by heterodyne Rydberg EIT-Autler-Townes peak-splitting versus local-oscillator field $E_{LO}$ and coupling Rabi frequency $\Omega_c$. Cavity dissipation $\Delta\gamma$ was tuned by SMA probe length, monitored via $S_{11}$ Q-factor.

Electric-field calibration used, in the linear regime far from the EP:

$$E = \beta \sqrt{P_{MW}}$$

where $\beta$ was obtained from linear fits of Autler-Townes splitting vs. $\sqrt{P_{MW}}$. Minimum detectable field was derived from SNR and $\beta$, with line-loss correction.

### 2. Main Conclusions

* **Calibration coefficients:** 
  $\beta_{\mathrm{cav}} = 177.0\ \mathrm{mV/cm}/\sqrt{\mathrm{mW}}$ vs. $\beta_{\mathrm{conv}} = 22.2\ \mathrm{mV/cm}/\sqrt{\mathrm{mW}}$ for the horn-antenna reference, in far-field and 4 cm near-field.
  
  This corresponds to $\sim 8\times$ local-field enhancement and $\sim 64\times$ power enhancement in the cavity.

* **EP shifting and threshold:** The EP is shifted to $|\gamma_c-\Delta\gamma|/2$ at lower input power. The EIT-AT threshold is reduced from $\sim 2.8$ MHz in free space to $\sim 2.0$ MHz with the cavity.

* **Sensitivity:** Optimized cavity system achieved $17.49\ \mathrm{nV/cm}/\sqrt{\mathrm{Hz}}$ vs. $35.9\ \mathrm{nV/cm}/\sqrt{\mathrm{Hz}}$ free-space.

  Example dosimetry calculation: $P_{\mathrm{SIG}} = -80$ dBm, $L_{\mathrm{line}} = 5.8$ dB, SNR $= 42.1$ dB at 10 Hz RBW in Eq. (31) gives $E_{\mathrm{sen}} = 17.49\ \mathrm{nV/cm}/\sqrt{\mathrm{Hz}}$ using $\beta_{\mathrm{cav}} = 177.0\ \mathrm{mV/cm}/\sqrt{\mathrm{mW}}$.

* **SNR at reduced power:** 42.1 dB SNR at -80 dBm input (10 Hz RBW) with cavity vs. 40.0 dB at -60 dBm conventional — i.e., detection of weak fields at substantially reduced driving power.

* **Optimum operating point:** Sensitivity peaks at 90 mW coupling, slightly detuned from the EP, to exploit $\sqrt{}$-splitting enhancement while avoiding EP noise amplification.

### 3. Limitations / Future Work

No separate formal future-work list is given in the extracted details. The authors note the following operational gaps and trade-offs:

* **EP noise amplification:** Operation exactly at the EP does not give best sensitivity. The optimum is slightly detuned from the EP at a specific coupling power, 90 mW.
* **Calibration validity:** $\beta$ is obtained in the linear regime far from the EP and must be applied under identical, fixed experimental conditions to infer $E$ from $P_{MW}$. Transfer between regimes/geometries is not automatic.
* **Cavity tuning required:** The EP shift depends on controllable $\Delta\gamma$, tuned via SMA probe length and monitored via $S_{11}$ Q-factor.
* **Finite threshold remains:** Even with enhancement, the EIT-AT threshold is only reduced to $\sim 2.0$ MHz, and sensitivity improves $\sim 2\times$ despite $\sim 8\times$ field enhancement.