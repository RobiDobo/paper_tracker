# Summary for Lunar_Crater_Radio_Telescope__LCRT__on_the_Far-Sid.pdf

Based solely on the provided excerpts from the LCRT Phase 2 report:

### 1. Core Method: What did they do?

**No non-ionizing radiation dosimetry method is described in any excerpt.**

There are no E/H-field measurements, incident/absorbed power density calculations, SAR calculations, exposure-limit comparisons, or compliance assessments.

Instead, the sections describe the LCRT concept and modeling:

- A Lunar Crater Radio Telescope operating at **4.7–47 MHz**, shielded by the Moon from terrestrial radio interference
- Radiometric sensitivity using $\sigma = T_{sys}/\sqrt{\Delta\nu\tau}$ with $T_{sys}\approx10^{5}$ K and $\Delta\nu=1$ MHz
- GRASP feed/reflector/crater beam modeling using a crater DEM and Chang'E-4 regolith dielectric constant / loss tangent, simplified for the pipeline to an azimuthally uniform 1° co-latitude beam on HEALPix NSIDE=64 maps at e.g. 4.7, 10, 30, and 47 MHz
- Drift-scan 21-cm signal extraction from 50 time-binned, beam-weighted sky spectra per lunar night by maximum-likelihood separation of time-varying foreground from the time-invariant signal, using BPIC-selected weighted-SVD eigenmodes trained on 100 foreground realizations
- Foreground training-set generation from the Haslam 408 MHz map with a power-law spectral-index model, SPICE-based drift-scan smearing and beam convolution, Dark Ages 21-cm turning-point signal modeling, and radiometer noise $\sigma_n = y_{fg}/\sqrt{\Delta\nu\,\Delta t_b}$
- Method A/B input sampling and bias-RMS Dark Ages signal retrieval
- Crater selection with SELENE-LOLA and LROC data, regolith characterization from Chang'e-3 LPR at 500 MHz and Diviner/Mini-RF rock abundance
- Illumination-based assembly drive-time planning via a scaled-time two-point boundary value problem
- MILP-based multi-robot assembly scheduling and a literature survey of anchor design/deployment, with anchor load calculations for the reflector ($F_t = 112.05$ N) and receiver ($F_t = 209.91$ N)

### 2. Main Conclusions: What were the key dosimetry results?

**None.**

Across all excerpts — title page/table of contents, author biographies, executive summary, RF performance, signal extraction, crater selection, regolith characterization, assembly planning, anchoring, and bibliography [111]–[185] — there are:

- No dosimetric quantities reported
- No exposure measurements or monitoring results
- No specific absorption rate (SAR), absorbed/incident power density, field strength, or dose-limit data
- No compliance assessment against exposure limits

The RF quantities that *are* mentioned are astrophysical / astronomical, not dosimetric, e.g.:

- Galactic background peaking ~$10^{-9}$ W m$^{-2}$ Hz$^{-1}$ near 100 m wavelength for foreground modeling
- Requirement of ~half a year of integration to reach ~25 mK sensitivity

These are not human exposure results.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

**No dosimetry gaps or future dosimetry work are discussed, because dosimetry is not addressed in these sections.**

The excerpts provide no field strength, power density, SAR, or safety assessment for construction or operation, so human RF exposure cannot be evaluated from this material.

Non-dosimetric limitations noted in the excerpts include:

- Beam model simplification to an azimuthally uniform 1° co-latitude beam for the pipeline
- Long integration time required for the target radiometric sensitivity