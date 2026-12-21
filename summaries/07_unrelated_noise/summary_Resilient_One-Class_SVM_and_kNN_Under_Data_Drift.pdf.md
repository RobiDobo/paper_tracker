# Summary for Resilient_One-Class_SVM_and_kNN_Under_Data_Drift.pdf

### 1. Core Method

The paper proposes dynamically adaptive, resilient anomaly detection methods for data drift:

- **Pointed and spherical One-Class SVM**
- **One-class kNN**

Both use previous measurements as references for adaptation.

Evaluation was performed on Wi-Fi Channel State Information (CSI):

- 5 GHz Wi-Fi from two TP-Link N750 routers with Atheros hardware
- RIS-generated channel anomalies
- 504-element CSI vectors over 200 ms windows
- 30,000 evaluated time instants
- Features tested: CSI amplitudes, averaged CSI, standard-deviation CSI, and single CSI vectors
- Metrics: F1-score, balanced accuracy, resilience, and runtime, evaluated versus $\alpha$

### 2. Main Conclusions

**Dosimetry results: None.**

No dosimetry-related methods, data, or results are presented. There are no E/H-field measurements, SAR values, power-density measurements, exposure quantities, or exposure-limit assessments.

The actual findings reported are for CSI anomaly detection:

- For averaged and standard-deviation CSI features, most variants achieve balanced accuracy significantly above 95%.
- For single CSI vectors, one-class kNN outperforms the SVM variants.
- Runtimes are below 1 ms per iteration, mostly below 0.1 ms.

### 3. Limitations / Future Work

The extracted details do not state specific author-identified dosimetry limitations or future work, because dosimetry is not addressed in the work.

Within the presented scope, performance is feature-dependent: SVM variants perform less well on single CSI vectors than one-class kNN, while most variants perform strongly on averaged and standard-deviation features.