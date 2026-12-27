# Summary for Observability_Engineering__From_Measurement_to_Inf.pdf

Based on the provided technical details from the paper, here is a structured summary:

### 1. Core Method: What did they do?
* **Observability Engineering Framework:** Framed electromagnetic sensing as a physics-constrained observation operator and an engineered outcome of action-physics coupling, rather than relying on static hardware metrics.
* **Fisher Information Geometry:** Utilized Fisher Information Matrices (FIM) and projected Fisher information to quantify state distinguishability, evaluate information structures, and employ metrics like the Cramér-Rao bound.
* **Quotient-Space Identifiability:** Applied symmetry-reduced quotient spaces ($\Theta/G$ or $\Theta/g$) via projection ($P_\perp$) to remove redundant ambient parameters (such as phase or rotational symmetry) and isolate observable equivalence classes.
* **Trajectory-Centric Design:** Optimized sensing trajectories using multi-domain diversity (spatial, frequency, polarization) instead of hardware modifications.
* **Trajectory Diversity Index (TDI):** Introduced TDI (defined as the minimum eigenvalue, $\lambda_{min}$, of the projected Fisher information matrix) alongside five geometric signatures to diagnose operational regimes (under-excited, ill-conditioned, well-excited) and mitigate sensing failure modes.

### 2. Main Conclusions: What were the key dosimetry results?
* *Note:* The provided text explicitly states that **the paper does not focus on non-ionizing radiation dosimetry, Specific Absorption Rate (SAR), thermal deposition in tissue, or biological effects measurements.** 
* Instead of numerical dosimetry results, the core conclusions establish that:
  * Sensing architectures (e.g., MIMO vs. TDM-MIMO) can be proven "information-equivalent" if they induce comparable Fisher geometries over a task region, enabling cross-platform model transfer.
  * Geometric perturbations exhibit quadratic Fisher information growth relative to frequency (via phase), while material sensitivity remains relatively stable (via amplitude).
  * Effective world models must be defined over observable equivalence classes rather than redundant ambient parameters to ensure representational efficiency.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?
* **Approximation Limits:** The framework relies on high-frequency geometric-optics approximations and second-order Fisher information approximations, which must be supplemented by global measures when operating in non-ionizing radiation sensing ambiguities, non-linear, or strongly resonant regimes.
* **Potential Failure Modes:** The methodology must actively diagnose and remediate systemic issues such as ill-conditioned excitation, unresolved symmetries, and physics-data mismatches.