# Summary for Embedded_Bare-Metal_Radar-Inertial_Odometry.pdf

Based on the extracted details, the paper contains **no non-ionizing radiation dosimetry methods, data, or results**.

### 1. Core Method: What did they do?
They implemented a bare-metal radar-inertial odometry system on a 600 MHz Cortex-M7 Teensy 4.0.

* **Sensors:** IMU at 200 Hz, barometer at 50 Hz, and a 60 GHz FMCW radar at 25 Hz with ±60° field of view, 13.7 m maximum range, 0.21 m range resolution, and 0.15 m/s radial-speed resolution.
* **Estimator:** Error-State Kalman Filter (ESKF) using radar–IMU radial-speed Jacobians, an anchored differential barometric update ($\sigma_{\Delta z}=0.20$ m), chi-squared gating, and second-order underweighting.
* **Evaluation:** Experiments on indoor/outdoor datasets, reporting embedded execution time and memory footprint.

No transmit power, EIRP, SAR, incident power density, or E-field measurements are reported.

### 2. Main Conclusions: What were the key dosimetry results?
**None.** There is no SAR, power-density, E-field, or exposure-limit compliance assessment of the radar in any section.

The actual reported conclusions are odometry performance only:
* Indoor Absolute Pose Error (APE): 0.51–0.82 m
* 10 m Relative Pose Error (RPE): 0.27–0.28 m
* Positive effect of barometric aiding
* Feasible bare-metal embedded execution on the Teensy 4.0 platform

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
No dosimetry limitations or future work are mentioned in the extracted sections, because dosimetry is not addressed.

Part 4 contains only references [1]–[26], acknowledgements of Horizon Europe grants SYNERGISE (EC 101121321) and AUTOASSESS (101120732), and author biographies.