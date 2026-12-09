# Summary for Sub-Millisecond_Event-Based_Eye_Tracking_on_a_Reso.pdf

Based on the extracted details from the paper, here is a structured summary:

**1. Core Method: What did they do?**

They implemented a fully embedded, event-based eye-tracking system using a DVS-based sensor on an STM32N6 microcontroller.

The system uses a quantized CNN accelerated by the STM32N6 Neural-ART Accelerator for INT8 inference to achieve sub-millisecond operation, without relying on a conventional frame-based camera pipeline.

**2. Main Conclusions: What were the key dosimetry results?**

There are **no non-ionizing radiation dosimetry results** in this excerpt.

No dosimetry methods, measurements, or safety results are presented. The paper only notes in passing that conventional frame-based eye trackers often use infrared illumination, but provides no wavelength, irradiance, radiant exposure, SAR, or safety-limit data for this DVS-based system.

The main conclusions reported are about eye-tracking performance and electrical efficiency, not radiated EMF exposure:

* 5.76-pixel median gaze error
* 204 µs inference latency, 385 µs total pipeline time
* Energy consumption: 69 µJ for preprocessing, 35 µJ for loading, 155 µJ for INT8 inference
* Projected >16 hours of smart-glasses battery life at 120 fps

**3. Limitations / Future Work: What are the gaps mentioned by the authors?**

No dosimetry-related limitations or future work are discussed in Part 3, which concludes with the performance results above followed by references [1]–[27].

The key gap for a dosimetry assessment is the complete absence of characterization data — e.g., illumination source type, wavelength, irradiance/radiant exposure, and exposure metrics — which prevents any conclusion about non-ionizing radiation safety from this excerpt.