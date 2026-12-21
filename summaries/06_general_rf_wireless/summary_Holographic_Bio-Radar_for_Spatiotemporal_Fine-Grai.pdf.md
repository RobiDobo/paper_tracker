# Summary for Holographic_Bio-Radar_for_Spatiotemporal_Fine-Grai.pdf

Based on the extracted details, the paper is a sensing-method paper, not a dosimetry study.

### 1. Core Method: What did they do?

They describe mmWave/MIMO bio-radar for spatiotemporal, fine-grained mapping of thoracic motion into delay, phase, and Doppler measurements.

- **Sensing model:** A physiological mapping $\mathcal{G}_{phy}$ and electromagnetic mapping $\mathcal{G}_{em}$, where $\alpha_{mnp}$ nominally includes path loss and reflectivity, and motion $u_p[l]$ enters via $\tau_{mnp}[l] \simeq (d^0_{mnp}+2u_p[l])/c$.
- **Spatial resolution for thoracoabdominal grid sensing:** Range resolution $\Delta R = c/(2B)$ (projected $\Delta r \approx \Delta R/\cos \alpha$) and angular resolution $\Delta r \approx d\Delta\theta/\cos \beta$, with MIMO angular resolution $\Delta\theta \propto \lambda/D \approx 2/N$ radians.
- **Motion recovery:** Chest displacement recovered from phase $\phi(t) = 4\pi d(t)/\lambda$ using arctangent/DACM demodulation, with respiration band 0.27–0.33 Hz and heartbeat band 1–1.67 Hz.
- **Operating examples cited:** 1 GHz on-body CW radar, 24 GHz Doppler radar, generally 30–300 GHz millimeter-wave systems with metasurface/RIS beam steering and near-field focusing, 60–77 GHz FMCW with 3.2–3.9 GHz bandwidth giving ~4 cm range resolution, 60 GHz FMCW at 2–3 GHz bandwidths, 7.29 GHz IR-UWB, and synchronized 120 GHz narrow-beam FMCW. Recording durations up to 937 min are mentioned.
- **Simulated localization result cited:** 97.4% hit rate and 2.34 cm mean error (100 trials) for site-localization.

### 2. Main Conclusions: What were the key dosimetry results?

**None reported.**

Across all parts reviewed, there is no dosimetry-related methods, data, or results:

- No transmit power, EIRP, or antenna gain
- No SAR, absorbed power density, or incident power density
- No E-field, exposure distance, or measurements needed to reconstruct dose
- No ICNIRP/IEEE exposure-limit compliance assessment

Frequencies and bandwidths are given for sensing resolution only, without exposure levels. Electromagnetic computation mentioned is prospective physics-based simulation of radar echoes using FDTD, physical optics, or scattering-center models from vision-derived chest-wall meshes for waveform recovery and synthetic data generation — not for exposure assessment.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

- **Near-field operation:** Close-range operation violates the far-field criterion $R > 2D^2/\lambda$, causing phase errors that require near-field calibrated DOA/beamforming.
- **No quantitative exposure parameters provided:** Transmitter power, antenna gain, and exposure distance needed for any dosimetric assessment are not provided in the paper.
- **Prospective simulation:** FDTD / physical-optics / scattering-center modeling is presented as future/prospective work to support signal recovery, not as completed dosimetry.