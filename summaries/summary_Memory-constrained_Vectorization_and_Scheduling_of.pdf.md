# Summary for Memory-constrained_Vectorization_and_Scheduling_of.pdf

Based on the technical details provided, here is the structured summary of the paper:

### 1. Core Method
The authors developed a computational framework for optimizing the throughput of **Synchronous Dataflow (SDF) graphs** on heterogeneous CPU-GPU embedded systems. The central innovation is **Actor-Level Vectorization (ALV)**, which replaces rigid, graph-wide vectorization with a granular, actor-specific approach. Key components of this methodology include:
*   **Vectorization Heuristics:** Implementation of **Incremental Actor Vectorization (IAV)** and **Mapping-Based Devectorization (MBD)** to manage buffer constraints while increasing throughput.
*   **Scheduling Optimization:** Use of the **Incremental Actor Re-assignment (IAR)** heuristic to dynamically map tasks between CPU and GPU resources.
*   **Performance Evaluation:** Utilization of scoring functions (**TMSV** and **TMSVPB**) to guide greedy optimization, validated via an OFDM receiver case study.

### 2. Main Conclusions
Regarding the "dosimetry results" requested, the paper **contains no information related to non-ionizing radiation dosimetry**, as the research is strictly focused on computational performance and signal processing. The key findings related to the study's actual goals include:
*   **Throughput Gains:** The ALV framework achieved average throughput improvements of up to **1.36X** over standard Graph-Level Vectorization (GLV-HEFT) baselines on synthetic SDF graphs.
*   **Hardware Efficiency:** Automated synthesis using these methods provided speedups of up to **47.6X** compared to single-CPU implementations in specific OFDM receiver configurations.
*   **Constraint Management:** The methodology successfully maintains high performance while adhering to strict memory budgets, providing a scalable solution for complex embedded signal processing.

### 3. Limitations / Future Work
While the provided text focuses on the successful deployment of the ALV framework, the following gaps and areas for future development are implied:
*   **Optimization Runtime:** The research highlights a trade-off between the complexity of the optimization algorithms (e.g., N-Candidates IAV) and the time required to complete the design space exploration.
*   **Scalability:** While the methodology is scalable for embedded systems, future work would likely involve applying these scheduling heuristics to even more complex, multi-core, or multi-GPU architectures.
*   **Heuristic Refinement:** Future iterations could further explore the balance between memory consumption and throughput for extremely large-scale dataflow graphs where the current greedy search might become computationally expensive.