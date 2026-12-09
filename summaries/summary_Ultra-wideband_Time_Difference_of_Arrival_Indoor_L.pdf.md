# Summary for Ultra-wideband_Time_Difference_of_Arrival_Indoor_L.pdf

Based on the extracted details, the paper is on UWB indoor localization, not non-ionizing radiation dosimetry.

**1. Core Method: What did they do?**
- Developed ESKF-based UWB TDOA/IMU indoor localization using Bitcraze DWM1000 anchors and LSM9DS1 IMU handheld devices.
- Used CRLB-based sensor placement optimization for anchor constellation design.
- Validated positioning against Leica total station ground truth.
- Conducted a >25 m multi-room case study with 16 decentralized Bitcraze anchors, using an inflated out-of-sequence variance of 0.025 and a Mahalanobis threshold of 10 for outlier rejection.

**2. Main Conclusions: What were the key dosimetry results?**
- **No dosimetry results are reported.** There are no SAR, incident power density, E-field / H-field strength, exposure limit, or regulatory compliance measurements or assessments.
- The only radiation/power-related statement is a qualitative claim that UWB offers low power consumption for TOA measurements compared to camera, radar, and LiDAR.
- The reported results are localization accuracy only:
  - 21 cm RMSE in constellation 1
  - 16 cm RMSE in constellation 2
  - 22 cm RMSE occluded
  - 28 cm RMSE multi-room overall (24 cm in cafeteria, 34 cm in hallway) vs. 17 cm theoretical lower bound

**3. Limitations / Future Work: What are the gaps mentioned by the authors?**
- Achieved RMSE is worse than the theoretical CRLB lower bound.
- Authors attributed the discrepancies to DW1000 biases and multipath effects versus the assumed N(0, 0.01) LOS noise model.
- No dosimetry limitations or future work are discussed, as dosimetry is outside the scope of the paper.