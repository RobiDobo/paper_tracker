# Summary for Reflact__Resilient_Decentralized_Federated_Learnin.pdf

Based on the extracted details provided, this paper contains **no non-ionizing radiation dosimetry methods, data, or results** — no SAR, electric/magnetic field strength, or power-density measurements are reported. It describes a decentralized federated learning system instead.

### 1. Core Method: What did they do?

They designed and tested **Reflact**, a decentralized federated learning protocol for ultra-low-power embedded devices:

* **Hardware / testbed:** nRF52840 devices (64 MHz, 256 KiB RAM, BLE, 8 dBm transmit power) in a 48-node, 8-hop wireless mesh network.
* **Decentralized communication:** The iXdra / Mixer protocol for m-to-all broadcasting, using synchronous transmissions combined with Random Linear Network Coding (RLNC) over GF(2).
* **Device selection:** Highest-M-of-N consensus (MNC) for message assignment and initiator selection, to select m devices per round without a central server.
* **Aggregation:** Server-like FedOpt aggregation of quantized (8-bit) parameter differences from participating devices.
* **Periodic Global Reanchoring (PGR):** Global model reanchoring every K=20 rounds to limit model drift caused by message loss in the serverless, lossy mesh.
* **Evaluation:** Compared to prior embedded FL systems, and tested on FEMNIST, Gestures, and HAR datasets, including tolerance to device failures and to message loss. Appendices detail training hyperparameters and effects of 8-bit quantization on accuracy.

### 2. Main Conclusions: What were the key dosimetry results?

**Dosimetry results: None.**

There are no SAR, field-strength, or exposure results in the extracts.

The key *actual* results reported are for federated learning performance:

* Selecting **m=2 devices per round versus m=48** reduces latency by 89%, energy by 93%, and memory by 78%.
* Periodic Global Reanchoring maintains training accuracy under up to 10% message loss, and its period K was evaluated at 1% message loss.
* The system was demonstrated on a 48-device multi-hop BLE mesh and tested for tolerance to device failures.
* 8-bit quantization of parameter differences was evaluated for its effect on accuracy.

The 8 dBm figure is the BLE radio transmit power setting for communication, not a dosimetry/exposure measurement.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No explicit dosimetry limitations or future-work list is present in the extracts, because dosimetry is not part of the paper.

For the federated learning system, the extracts identify these challenges/gaps addressed:

* **Model drift from message loss:** In decentralized m-to-all broadcast, lost messages cause devices to diverge; PGR every K rounds is proposed as the mitigation, with a trade-off in choice of K.
* **Scalability cost of participation:** Increasing m increases latency, energy, and memory sharply, motivating consensus-based selection of a small m.
* **Resource constraints:** 64 MHz / 256 KiB RAM devices, multi-hop lossy BLE links, and device failures.
* **Quantization impact:** Accuracy effects of 8-bit quantization of updates need to be managed.