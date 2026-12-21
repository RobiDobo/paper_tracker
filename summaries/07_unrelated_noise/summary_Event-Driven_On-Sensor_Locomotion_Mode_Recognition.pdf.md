# Summary for Event-Driven_On-Sensor_Locomotion_Mode_Recognition.pdf

Based on the extracted details, this is **not** a non-ionizing radiation dosimetry paper. It reports no RF field, SAR, or exposure methods, data, or results.

### 1. **Core Method**: What did they do?
- Mounted an LSM6DSV16X IMU on the shank for locomotion mode recognition.
- Used the sensor's on-board 240 Hz MLC (Machine Learning Core) decision-tree classifier for real-time, event-driven classification.
- Classified three modes: **stance, walk, and stair ascent (stairsUp)**.
- Performed classification entirely on-sensor, with no host-side feature computation.
- BLE was mentioned only as a data link, not for exposure measurement.

### 2. **Main Conclusions**: What were the key dosimetry results?
- **No dosimetry results were reported.** No RF field strength, SAR, or exposure measurements are presented.
- The key reported finding was for locomotion recognition: real-time, on-sensor MLC classification of stance, walk, and stairsUp with stable transitions between modes.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
- The authors discuss limitations of the locomotion-recognition approach and identify a need for future validation.
- The extracted details do not list specific dosimetry gaps, as no dosimetry was performed. The validated scope in the extraction is limited to the three tested modes (stance, walk, stairsUp) using the shank-mounted IMU setup.