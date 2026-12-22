# Summary for Benchmarking_Radio-Frequency_Rendering_with_Large-.pdf

### 1. Core Method: What did they do?

This is a **multi-band RF propagation / RF-rendering benchmark, not a dosimetry study**. No SAR, absorbed/incident power density, or E/H-field exposure evaluation against limits was performed.

* **Frequencies and scenes:** Measurements at **28.5, 60.5, and 83.5 GHz** in six indoor/outdoor scenes of 225–5,094 m²: Lobby, Hallway, Lecture Room, Industrial, Pathway, and Courtyard. RGB, LiDAR, and 3-D scene models were provided for rendering methods.
* **Channel sounding:** 
  - 28.5 GHz: NIST sounder with four dual-polarized 8×8 phased arrays, ~0.5 ns delay resolution, ~90° azimuth per array. 19,987 nonempty acquisitions.
  - 60.5 / 83.5 GHz: sounders with 16 switched horn antennas, ~0.5 / 1 ns resolution. Horn-detected multipath components within 40 dB of the strongest path were synthesized into virtual 8×8 covariances.
* **Signal processing:** MVDR beamforming of spatial covariances, $P_{MVDR}(\Omega)=[a^H(\Omega)R^{-1}a(\Omega)]^{-1}$, to produce 800×3200 directional power panoramas (~360° azimuth, ~90° elevation). Processing included per-delay-bin MVDR, fixed diagonal loads $\delta_{60.5}\approx2.12\times10^{-15}$, $\delta_{83.5}\approx8.73\times10^{-16}$, a common +35.4 dB offset, and linear background subtraction $c_b=n_b+\delta_b$, $c_\star=\min_b c_b$, clipped at zero before dB conversion.
* **Channel properties:** SAGE multipath-component estimates of delay, direction, and power, $P_\ell=10^{-L_\ell/10}$, were aggregated into total received power (RSSI), RMS delay spread, angular spread, and K-factor.
* **Methods benchmarked:** Nearest-neighbor (NN), NeRF2, RF-3DGS, GSRF, WRF-GS, and calibrated Sionna RT (1M rays, depth 3, median-residual dB offset) across sampling densities up to 5.38 m⁻² and array sizes 4×4 to 8×8.
* **Metrics:** Spatial-spectrum MAE/RMSE and PSNR (dB), peak-correspondence error (PCE, °), RSSI RMSE/MAE (dB), and delay-spread RMSE (ns).

### 2. Main Conclusions: What were the key dosimetry results?

**Dosimetry results: none reported.** There is no SAR, absorbed/epithelial power density, incident power density, tissue properties, human phantom, or ICNIRP/IEEE/FCC limit assessment.

The only exposure-relevant quantities are **far-field received-power proxies**: RSSI (≈ −90 to −60 dB as reported), RMS delay spread (1.8–54.9 ns), angular spread, and K-factor.

Key rendering-fidelity findings using those proxies:

* At 28.5 GHz, spatial-spectrum MAE ranged 0.26–10.45 dB, PSNR 15.03–44.47 dB, and PCE 0.36–9.08°, with large scene- and method-dependent variation.
* In the 28.5 GHz Lobby, RSSI RMSE was 2.018 dB for RF-3DGS to 3.180 dB for Sionna RT, decreasing to ~1.03 dB for NeRF2 at the highest RX sampling density. RGB-initialized RF-3DGS achieved 0.414 dB spectrum MAE, 0.399° PCE, and 2.018 dB RSSI RMSE.
* Simple NN often outperformed physics-based and learned methods. At 60.5 GHz, power RMSE was 1.231 dB for NN vs. 1.344 dB (NeRF2), 1.401 dB (RF-3DGS), and 2.794 dB (Sionna RT). Delay-spread RMSE for NN was 2.504 / 2.174 / 2.048 ns at 28.5 / 60.5 / 83.5 GHz vs. 2.709 / 3.438 / 3.072 ns for Sionna RT.
* Denser sampling improved RSSI prediction: at 5.38 m⁻² at 60.5 GHz, NN/RF-3DGS RSSI MAE fell to ~0.78 / 0.82 dB.
* Larger apertures narrowed angular peaks and generally lowered spectral MAE (e.g., RF-3DGS at 60.5 GHz: 1.928 → 1.137 dB), but PCE could worsen (NeRF2: 0.890° → 5.040°), showing power accuracy does not guarantee dominant-direction accuracy.
* Channel character differed by scene: median K-factor −3.38 dB in Hallway (132 MPCs, diffuse) and 1.86–2.43 dB in Lecture Room/Industrial (Lecture Room: RMS-DS 17.05 ns, AS 42.65°) vs. 14.06 dB in Pathway and 17.19 dB in Courtyard (36–39 MPCs, AS 7.42–12.92°, Pathway RMS-DS 13.20 ns), indicating dominant-path outdoor vs. diffuse indoor propagation. Spatial-spectrum error increased with RX separation, reaching ~0.342 dB (Pathway) to 0.737 dB (Industrial) median at 2 m.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

* **No dosimetric validation:** No conversion of received power to SAR, absorbed power density, or incident power density; no near-field, anatomical, or tissue-dielectric modeling; no comparison to exposure limits. Compliance conclusions cannot be drawn from this benchmark.
* **Far-field channel sounding only:** Results are relative spatial spectra and aggregate received power from arrays/horns, not personal exposure fields around a human body.
* **Strong sensitivity to conditions:** Performance depended strongly on scene, frequency, sampling density, array aperture, and RX separation, with limited spatial generalization — even NN failed to transfer perfectly as separation increased.
* **Direction vs. power trade-off:** Lower MAE with larger apertures did not guarantee lower PCE, a gap highlighted for applications requiring correct dominant-path direction.
* **Physics-based rendering still weak:** Calibrated Sionna RT remained worse than NN in power and delay-spread RMSE throughout, indicating unresolved gaps for physics-based prediction in these scenes.

Bridging to dosimetry would require additional work not present here: anatomical exposure modeling, tissue properties at mmWave frequencies, absorbed/incident power-density calculation, and evaluation against ICNIRP/IEEE limits.