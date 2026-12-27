# Summary for Sub-6_GHz_Over-the-Air_AMC_via_Curriculum_Fine-Tun.pdf

Based on the provided details, here is the structured summary of the paper:

### 1. Core Method
The authors proposed a **sequential curriculum fine-tuning strategy** to adapt a hybrid CNN-Transformer model for automatic modulation classification (AMC). They transitioned the model from a controlled 915 MHz cabled environment to a 4 GHz over-the-air (OTA) free-space link. The fine-tuning process involved keeping the 1D-ResNet feature extraction stem "frozen" while updating the Transformer encoder across five incremental distances (25–75 cm) and varying antenna alignment conditions.

### 2. Main Conclusions
*   **Performance Stability:** The curriculum fine-tuning approach successfully maintained high classification accuracy despite the transition from a cabled to an OTA environment.
*   **Consistency:** Matched-distance test accuracies remained stable, ranging between 91.8% and 93.7% across all 4 GHz experimental setups.
*   **Dosimetry Results:** None. As stated in the provided text, the paper focuses exclusively on signal processing performance (classifier accuracy and I/Q constellation degradation). It does not contain data, methods, or analysis related to SAR, power density, or human exposure to radiofrequency radiation.

### 3. Limitations / Future Work
*   **Gap regarding Dosimetry:** The research is strictly limited to the domain of machine learning for AMC; it does not address biological impacts or safety metrics related to the 4 GHz signals utilized.
*   **Operational Context:** While not explicitly detailed in the excerpt, the focus on specific path loss and antenna misalignment scenarios suggests that future work may need to address broader, more dynamic propagation environments or further generalization of the Transformer encoder to handle greater variability in the wireless channel.