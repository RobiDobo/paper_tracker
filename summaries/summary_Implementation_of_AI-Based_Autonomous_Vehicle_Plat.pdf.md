# Summary for Implementation_of_AI-Based_Autonomous_Vehicle_Plat.pdf

### 1. Core Method: What did they do?

This is **not a non-ionizing radiation dosimetry paper**. It describes an AI-based autonomous vehicle platooning framework:

* Raspberry Pi vehicles with cameras, LiDAR, and RYLR896 LoRa transceivers
* Differential-drive kinematics, LiDAR-based distance/bearing estimation and steering control, and YOLO traffic-sign detection
* Leader-centered RYLR896 LoRa command/acknowledgment vehicle-to-vehicle communication for platoon control at 915 MHz, with 916 MHz as backup
* Jamming experiments using an NI USRP-2901 SDR generating Gaussian noise near the 915/916 MHz channels — 1 MSps, 125 kHz bandwidth, 90 dB TX gain setting
* Machine-learning-based jammer detection with JATNet, using uncalibrated RSSI, SNR, and RTT as detection features, followed by adaptive frequency hopping for communication recovery

No calibrated E-field/H-field, power density, SAR, transmit power, antenna gain/distance, or exposure measurements were made.

### 2. Main Conclusions: What were the key dosimetry results?

**There are no dosimetry results.**

No SAR, power density, E/H-field strength, absorbed dose, or exposure-limit assessment is reported in any section.

The only RF-related findings are communication-resilience results: JATNet detected jamming at packet ~43, and packet delivery ratio recovered to ~100% after hopping from 915 MHz to 916 MHz. RSSI, SNR, RTT, PDR, and PLR were used as operational communication metrics, not as calibrated dosimetry measurements.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No dosimetry-related limitations or future work are reported in the extracted details, because dosimetry was outside the scope of the paper.

The concluding section in the extracts only summarizes the autonomous platoon platform and lists references [14]–[43] on LoRa communications, with no SAR, power-density, or exposure gaps identified.