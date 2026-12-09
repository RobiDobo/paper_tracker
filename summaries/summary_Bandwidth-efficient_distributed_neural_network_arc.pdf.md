# Summary for Bandwidth-efficient_distributed_neural_network_arc.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results** — no assessment of SAR, exposure limits, or electromagnetic fields. It is about distributed EEG classification.

### 1. Core Method: What did they do?
They developed a bandwidth-efficient distributed neural network for wireless EEG body-sensor networks, evaluated on the High Gamma motor-execution dataset (14 subjects, 4 classes, 44 motor-cortex channels emulated as 286 short-distance ≤3 cm mini-EEG nodes).

Architectures tested:
- **ClassFuse:** Local MSFBCNN classifiers whose outputs are fused by a 50-unit ReLU MLP
- **CompressFuse:** Strided-convolution compression/reconstruction
- **FullFuse**
- **Entropy-threshold early exiting** and pre-training

Appendix A specifies the local MSFBCNN: T = 1125, FT = 10, FS = 10, NC = 4, with temporal convolutions, spatial convolution, average pooling, and dense classification.

Performance was reported as EEG motor-execution classification accuracy versus bandwidth, compared to a centralized baseline.

### 2. Main Conclusions: What were the key dosimetry results?
**None.** There are no dosimetry results in this paper.

The key reported results were instead for EEG classification:
- Up to a 20-fold bandwidth reduction with minimal, up to 2%, accuracy loss
- ~5% of original bandwidth with <2% accuracy loss using ClassFuse/CompressFuse with early exiting and pre-training
- 80% accuracy at 1.3% bandwidth with 6 nodes
- Short-distance nodes reduced accuracy versus Cz-referenced channels, with the gap narrowing as node count increases

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
No explicit limitations or future-work section is described in the extracted excerpts (Part 4 contains only bibliography [22]–[33] and Appendix A).

The main limitation identified in the results is the accuracy drop from short-distance ≤3 cm mini-EEG nodes compared to Cz-referenced channels, which diminishes as more nodes are used.