# Summary for Miniaturized_Circular-Waveguide_Probe_Antennas_Usi.pdf

### 1. Core Method

* **Metamaterial-lined waveguide:** A thin ENNZ liner is placed inside a PEC circular waveguide, between an inner vacuum region of radius $a = 14$ mm and an outer wall at $b = 15$ mm, i.e. 1 mm liner thickness.
* **Liner model:** Lossless Drude dispersion
  $$\epsilon_2(f)=\epsilon_0\left[1-f^2/f_{pe}^2\right], \quad f_{pe}=3.55\ \text{GHz}$$
  giving epsilon-near-zero / negative-permittivity response near the operating frequency. In a realizable version this is to be restored with discrete inductive loading and capacitive gaps.
* **Mode engineering:** Full-wave eigenmode analysis shows the liner allows the $HE_{11}$ mode to propagate with backward-wave characteristics well below the natural unlined circular-waveguide cutoff of $\sim 5.86$ GHz.
* **Selective excitation:** An embedded shielded-loop source excites $HE_{11}$ efficiently while suppressing higher-order modes in the open-ended probe.

### 2. Main Conclusions

* **Frequency reduction >40%:** Operation centred at $\approx 3.32$ GHz, compared to $\sim 5.86$ GHz natural cutoff.
* **Resonant matching:** Return loss reaches 27.7 dB at resonance, with multiple resonant peaks observed in simulation.
* **Radiation performance:** Peak radiation efficiency $\eta_{r,i}=P_{rad}/P_{inc}=28.8\%$, corresponding to $-1.94$ dB gain, versus $-76.1$ dB for an unlined waveguide of the same size.
* **Miniaturization:** Approximately four-fold higher gain than similarly sized below-cutoff references (including dipole reference) at roughly half the aperture size.
* **Polarization purity:** $>35$ dB linear polarization purity for the $HE_{11}$ mode.
* **Dosimetry implication:** Higher gain improves probe sensitivity, while the smaller aperture improves near-field spatial resolution and measurement accuracy for compact probe designs.

### 3. Limitations / Future Work

The extracted results are simulation-based under idealized assumptions, implying the following gaps:

* **Lossless, ideal materials:** Drude liner is lossless and walls are PEC. Real ENNZ implementation with inductive loading and capacitive gaps will introduce loss, dispersion error, and tolerance sensitivity, reducing the 28.8% efficiency.
* **No experimental validation in the extract:** No fabricated prototype, measured $S_{11}$, pattern, or tissue/phantom dosimetry measurement is reported.
* **Narrowband resonant operation:** Performance is centred at $\approx 3.32$ GHz with resonant peaks, not broadband below-cutoff operation.
* **Implementation to be demonstrated:** Practical realization of stable ENNZ response via discrete loading still needs fabrication, characterization, and optimization for robustness near $\epsilon \approx 0$.