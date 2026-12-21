# Summary for SepAl__Sepsis_Alerts_On_Low_Power_Wearables_With_D.pdf

Based solely on the extracted details:

### 1. **Core Method**
SepAl is a quantized temporal convolutional network (TCN) for sepsis prediction using six wearable-derived vital signs.

- Sensors described: PPG, IMU/accelerometer, and temperature sensors
  - PPG: a few mW active
  - Temperature: sub-mW in sleep / a few mW active
  - Accelerometer: tens of µW
- Model deployed with INT8 quantization on an nRF5340 (ARM Cortex-M33)
- Model size/compute: ~2M MACs

### 2. **Main Conclusions**
**Key dosimetry results: None.**

No non-ionizing radiation dosimetry methods, data, or results are reported in the extracted sections, including:
- No optical irradiance for the PPG emitters
- No SAR or incident power density
- No exposure-limit compliance assessment for PPG, IMU, or temperature sensors

The reported results are instead for sepsis prediction and low-power inference:
- **Latency:** 143 ms per inference on ARM Cortex-M33
- **Energy:** 2.68 mJ per inference
- **Median predicted time to sepsis:** 9.8 hours
- **Sensitivity:** 0.60
- **Specificity:** 0.48

### 3. **Limitations / Future Work**
No author-stated dosimetry limitations or future work are present in the extracted material. The remaining extracted content is bibliography entries [17]–[41] on sepsis prediction, wearable sensing, and TinyML deployment.

The principal gap with respect to dosimetry is the complete absence of any optical or RF exposure assessment for the wearable sensors.