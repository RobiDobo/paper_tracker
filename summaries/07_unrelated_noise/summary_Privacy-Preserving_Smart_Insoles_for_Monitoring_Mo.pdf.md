# Summary for Privacy-Preserving_Smart_Insoles_for_Monitoring_Mo.pdf

1. **Core Method**: An ESP32-S3-based smart insole with an LSM6DS IMU and 16-point pressure array transmitted data via Wi-Fi/WebSocket. Data were sampled at 80 Hz at the device and downsampled to 60 Hz at the host, and used for activity classification with a CNN-LSTM model.

2. **Main Conclusions**: No non-ionizing radiation dosimetry results were reported — no SAR, power density, field strength, RF transmitter power, exposure conditions, or compliance assessment are provided. The reported results are for activity classification: 96.21% accuracy with 22 sensors, dropping to 94.15% with the top 5 sensors (R4, R12, R2, R16 and z-acceleration).

3. **Limitations / Future Work**: The authors note a 2–3 hour battery life and that data were limited to healthy adults.