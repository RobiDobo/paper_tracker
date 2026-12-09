# Summary for Optimization_and_Commissioning_of_the_EPIC_Commens.pdf

Based solely on the provided details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results**. The structured summary is:

### 1. Core Method: What did they do?
They optimized and commissioned EPIC, a commensal all-sky direct imager for the Long Wavelength Array - Station Del Rio (LWA-SV).

* **Imaging approach:** EPIC uses a MOFF/FFT-based direct imaging method, scaling as O(Ng log Ng) versus O(Na²) for FX correlators.
* **Deployment:** Deployed commensally at LWA-SV (256 dual-polarized antennas, 10–88 MHz) to produce real-time all-sky images for millisecond transient detection.
* **Pipeline implementation:** Used the EPIC Bifrost GPU imaging pipeline with an RTX 2080 Ti hardware upgrade.
* **Performance configuration:** Optimized VGrid and XGrid kernels achieving ~1.8 MHz processed bandwidth per GPU at a 40 ms gulp, 64×64 grid, and 90 channels.
* **Validation/calibration:** Validated with solar bursts, pulsars, and scintillation at ~43 MHz, using Perley & Butler (2017) flux-density models scaled by LWA dipole directive gain for *astronomical* calibration — not radiation exposure/SAR dosimetry.

### 2. Main Conclusions: What were the key dosimetry results?
**None.** No dosimetry-related methods, data, or results are reported in this paper.

The key *imaging* conclusions reported instead are:
* EPIC is successfully deployed as a real-time imager on LWA-SV.
* EPIC can match the telescope’s angular resolution up to 80 MHz.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
No dosimetry limitations are mentioned, as dosimetry is not the topic of the paper.

For the imaging system, the authors note planned future modules for:
* Real-time calibration
* RFI detection/flagging
* De-dispersion
* Transient detection/localization of sources such as FRBs