from typing import Any

FLAG_CAPS: dict[str, int] = {
    "is_mri_or_coil": 2,
    "is_implant_or_inbody": 2,
    "is_medical_imaging": 2,
    "is_wpt_ev": 2,
    "is_pure_comms_beamforming": 2,
    "is_rydberg_quantum": 4,        # caps survey/SI-traceable refs below Tier 2
    "is_tx_sar_reduction_only": 4,  # citable background, never Tier 2/1
}


def _clamp(value: Any, hi: int) -> int:
    try:
        n = int(round(float(value)))
    except (TypeError, ValueError):
        return 0
    return max(0, min(n, hi))


def compute_final_score(payload: dict[str, Any], prefilter_action: str = "pass") -> tuple[int, list[str]]:
    raw = (
        _clamp(payload.get("exposimetry_rx_match"), 4)
        + _clamp(payload.get("arch_transferability"), 4)
        + _clamp(payload.get("calibration_validation"), 3)
        + _clamp(payload.get("usability_novelty"), 1)
    )

    flags = payload.get("flags") or {}
    triggered = [name for name in FLAG_CAPS if bool(flags.get(name))]
    cap = 10

    if triggered:
        cap = min(FLAG_CAPS[name] for name in triggered)

    if prefilter_action == "flag_quantum_ref":
        cap = min(cap, 4)
        if "prefilter_quantum_ref" not in triggered:
            triggered.append("prefilter_quantum_ref")

    return min(raw, 10, cap), triggered