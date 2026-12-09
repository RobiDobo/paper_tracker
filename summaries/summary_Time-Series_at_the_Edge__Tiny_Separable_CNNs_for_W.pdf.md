# Summary for Time-Series_at_the_Edge__Tiny_Separable_CNNs_for_W.pdf

Based solely on the extracted details, this paper is **not** about non-ionizing radiation dosimetry.

### 1. **Core Method**: What did they do?
They performed IMU-based gait-event detection in Parkinson's disease using lightweight separable 1D CNNs evaluated against thresholding.

- Input: 2-second, 60×3 windows from a 30 Hz triaxial accelerometer (chest IMU, and other body locations in the concluding evaluation)
- Evaluation protocol: Leave-One-Subject-Out (LOSO) training/evaluation
- Comparators: A threshold method and a 5,552-parameter baseline CNN
- Deployment target: STM32 microcontrollers

### 2. **Main Conclusions**: What were the key dosimetry results?
**There were no dosimetry results.** No non-ionizing radiation exposure metrics, methods, SAR, or power-density data/results are reported in these sections.

The actual reported results were for gait detection:
- Model 2, with only 533 parameters, reached F1 91.2% and PR-AUC 94.5%
- It outperformed both the 5,552-parameter baseline and the threshold method
- It could be deployed efficiently on STM32 MCUs
- The threshold baseline had negligible window cost, but poor precision and high inter-subject variance

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No explicit future work is listed in the extracted sections, which end with conclusions and references.

The limitation noted in the comparison is for the threshold baseline: poor precision and high inter-subject variance across subjects/body locations, which the tiny separable CNNs were shown to improve upon.