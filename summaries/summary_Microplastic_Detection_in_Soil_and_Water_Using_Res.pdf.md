# Summary for Microplastic_Detection_in_Soil_and_Water_Using_Res.pdf

### 1. Core Method

The paper does **not** perform human-exposure dosimetry. It characterizes a resonance sensor for microplastic detection in soil and water via S11 reflectometry:

* **Electromagnetic simulation:** FEKO simulation of a capacitively-loaded PCB ring sensor. Gap spacing 0.5–3.0 mm tunes resonance to 5.40–6.10 GHz, with simulated Q-factor 87–223 and gain 3.03–3.18 dBi. Near-field |E| is ~0.67–1.00 V/m at 1 mm standoff, falling to ~89–105 mV/m at 10 mm. These fields are used to quantify coupling to samples, not safety exposure.
* **Material and sensor characterization:** Free-space permittivity measured at 5.0–6.0 GHz, tabulated at 5.5 GHz. |S11| measured with a Keysight E8361C.
  * Q = 119.4 in air, 259.8 in sandy soil, 92.4 in topsoil, 157.4 in Nylon 11
  * For partially loaded water sensing: Q = 218.7 empty cavity, 110.0 tap water, 101.5 salty water
* **Theory (Appendix B):** $|S_{11}| = |(Z_L-Z_0)/(Z_L+Z_0)|$, with $Z_L = R + j(\omega L - 1/\omega C)$ approximated near $f_0 \pm \Delta f$.
* **Sensitivity analysis:** Receiver sensitivity estimated from $|\Delta S_{11}| = kTBSN/8$, converted to watts for a 50 Ω load. This is the only power-domain quantity reported.

### 2. Main Conclusions: Dosimetry Results

**None reported.**

No SAR, incident power density, E/H-field levels against safety limits, or compliance assessment are presented in the extracted sections.

The key quantitative conclusions are sensor-performance related, not dosimetry related:
* A −100 dBm receiver limits concentration resolution to ~100 ppm even at Q = 2500, despite $10^{-5}$–$10^{-8}$ PLL tuning resolution theoretically allowing tens of ppm.
* Full water immersion degrades Q by ≥5×.

### 3. Limitations / Future Work

Based on the extracted details, the authors note:

* **Receiver sensitivity is the bottleneck**, not PLL tuning resolution, limiting achievable resolution to ~100 ppm at −100 dBm.
* **Water loading degrades Q substantially**, requiring partial loading for water sensing; full immersion is not viable without Q penalty.
* **No dosimetry methods, data, or results** are present, including in the concluding/appendix section, which contains only the resonance-sensor equations, references, and author biography.