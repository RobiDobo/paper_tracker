# Summary for Wireless_Powered_Short_Packet_Communications_with_.pdf

Based on the extracted details, this paper contains **no dosimetry methods, data, or results** — no SAR, absorbed/incident power density, E-field, or exposure compliance assessment. The work is about communication performance in a wirelessly powered short-packet network.

### 1. **Core Method**: What did they do?

They studied a multi-source wireless power transfer (WPT) network for short-packet information transfer, accounting for mutual RF interference between sources/sensors.

- **Energy harvesting model:** Nonlinear Lambert-W energy harvesting model, not a linear model.
- **Objective:** Minimize finite-blocklength error probability.
- **Optimization variables:** Joint WPT power allocation and blocklength allocation.
- **Constraints:** Abstract source powers $P_j$ bounded by total power $P_{total}$ and per-source maximum $P_{max}$. Recast with $\hat{P}_j = 1/P_j$ as:
  $$\sum 1/\hat{P}_j \le P_{total} \quad \text{and} \quad \hat{P}_j \ge 1/P_{max}$$
- **Algorithm:** Successive Convex Approximation (SCA). Using reciprocal substitution, Taylor linearization of the nonlinear EH function, and an AM-GM bound, subproblem (SP3) in Algorithm 2 is proven convex and solved iteratively.
- **Simulation setup reported:** 30 dBm max per source, $m_0=500$, $m_{total}=2000$, 3 sources and 5 sensors.

### 2. **Main Conclusions**: What were the key dosimetry results?

**There are no dosimetry results.** No SAR, field strength, power-density, exposure limit, or safety-compliance values are reported.

The key *communication* conclusions reported instead are:

- The SCA algorithm converges in ~10 iterations to within $10^{-7}$–$10^{-9}$ of exhaustive search.
- Joint power and blocklength allocation outperforms average power sharing.
- A linear-EH-based design overestimates practical reliability by over two orders of magnitude compared to the nonlinear model.
- Reliability improves with total power in the 31–36 dBm range and total blocklength in the 1400–2200 symbols range.
- The optimal WPT blocklength ratio is about 0.60–0.65.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?

No dosimetry-specific limitations or future dosimetry work are described in the extracts, because dosimetry is entirely absent from the paper.

Part 6 is described as providing only concluding remarks on the multi-source WPT nonlinear energy-harvesting design and its extensibility, followed by references [1]–[45]. No exposure-assessment gaps, safety limits, or SAR-related future work are specified in the provided details.