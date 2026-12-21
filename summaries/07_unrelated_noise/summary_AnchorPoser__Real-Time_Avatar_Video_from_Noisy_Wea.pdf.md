# Summary for AnchorPoser__Real-Time_Avatar_Video_from_Noisy_Wea.pdf

Based solely on the extracted details:

### 1. **Core Method**: What did they do?

AnchorPoser uses UWB **only as a ranging modality for localization**, not as an RF source to be characterized.

* **Hardware setup:** Six body-worn IMU/UWB tags measure distances to four fixed room anchors (A0–A3, at heights of 2.13, 1.70, 1.77, and 1.70 m) for drift-free root localization.
* **Tracking:** UWB ranges are weighted in an extended Kalman filter by per-tag range variance and motion noise to achieve pose and root-position tracking. A denoiser is applied to the ranges.
* **UWB error model:** Calibrated tag and anchor offsets are removed. The simulated model includes per-link bias (σ 0.11–0.19 m), correlated jitter (σ 0.11–0.17 m), and body-blockage excess averaging +0.11–0.30 m.
* **Evaluation:** Pose/placement accuracy on W2V, floor-contact and root-path evaluation, video/VBench metrics, ablations, and qualitative comparisons vs. MobilePoser, UMotion, UDP, and UWB2Video for lateral and forward limb raises and a figure-8 walk.

No RF emission characterization is performed.

### 2. **Main Conclusions**: What were the key dosimetry results?

**There are no dosimetry results.**

Across all extracted sections, the paper reports **no** transmit power, frequency, field strength, SAR, incident power density, E/H fields, duty cycle, or exposure-limit assessment for the UWB anchors or tags.

The quantitative conclusions are instead about pose accuracy and real-time performance:

* **Root/placement error:** 7.6 cm mean error on W2V vs. 11.6 cm for the best baseline
* **Full model:** 6.1 cm MPJPE, 7.6 cm root error, 2.6 cm Phys-Err
* **Real-time processing:** 27.5 ms per 30 Hz tick
* **Denoiser effect:** Reduces line-of-sight range spread from 0.18 m to 0.10 m
* **Ablations:** Removing UWB raises root error to 16.8 cm; without anchors, root error is 19.5 cm vs. 7.6 cm for the full model

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?

No dosimetry limitations or future dosimetry work are reported in the extracted sections.

The gap evidenced by the extraction is a complete absence of RF dosimetry:

* No characterization of RF emissions from the tags or anchors
* No measurement methods for SAR, power density, or field strength
* No data that would allow an exposure or compliance assessment

The paper's scope, as extracted, is limited to using UWB ranges for localization to improve pose and placement accuracy.