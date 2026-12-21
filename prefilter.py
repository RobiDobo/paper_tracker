import re
from typing import Literal

Action = Literal["pass", "flag_quantum_ref", "drop"]

# If a paper hits one of these, never auto-drop it before Layer B.
SAFE_OVERRIDE = re.compile(
    r"|".join([
        r"\bpersonal exposimet\w*\b",
        r"\brf dosimet\w*\b",
        r"\bemf expos\w*\b",
        r"\bradio[- ]?frequency.{0,25}exposure\b",
        r"\bfrequency[- ]selective.{0,35}(?:expos|dosimet|emf|meter|probe)\b",
        r"\brtl[- ]?sdr\b",
        r"\bhackrf\b",
        r"\bspectrum (?:monitoring|sensing|measurement|survey)\b",
        r"\bnon[- ]anechoic\b",
        r"\bbody[- ]worn.{0,30}(?:measurement|receiver|channel sounding|dosimet)\b",
    ]),
    re.IGNORECASE,
)

# Separate quantum/Rydberg bucket: keep only broad surveys/SI-traceable metrology refs.
QUANTUM_PATTERNS = re.compile(
    r"\brydberg\b|\bvapor[- ]cell\b|\bnv[- ]center\b|\bdiamond[- ]spin\b",
    re.IGNORECASE,
)
QUANTUM_KEEP_REF = re.compile(
    r"\b(?:survey|review|self[- ]calibrat\w*|si[- ]traceable)\b",
    re.IGNORECASE,
)

# Hard drops: (reason_tag, regex)
HARD_DROP_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("mri_coil", re.compile(
        r"\bmri[- ]?(?:linac|coil\w*|rf|scanner\w*|field\w*)\b"
        r"|\bmagnetic resonance imaging\b"
        r"|\brf coil\w*\b.{0,30}\b(?:mri|7\s*t|3\s*t)\b"
        r"|\bmri\b.{0,40}\b(?:field map\w*|b1\+?|sar map\w*|birdcage|transmit array)\b"
        r"|\bb1\+\s*(?:field|map\w*|shim\w*)\b",
        re.IGNORECASE,
    )),
    ("implant_endoscope", re.compile(
        r"\bcapsule endoscop\w*\b|\bbrain[- ]machine interface\w*\b|\bimplantable\b.{0,35}\b(?:antenna|sensor|biomedical|device)\b",
        re.IGNORECASE,
    )),
    ("medical_imaging", re.compile(
        r"\bbreast (?:cancer|imaging|phantom|tomograph\w*)\b|\bmicrowave imaging\b|\bcalcaneus phantom\b|\btumor detection\b",
        re.IGNORECASE,
    )),
    ("wpt_ev", re.compile(
        r"\bmicev\b|\binductive (?:power transfer|charging)\b|\belectric vehicle\w*\b.{0,40}\b(?:charg\w*|wpt)\b",
        re.IGNORECASE,
    )),
    ("comms_beamforming", re.compile(
        r"\bcsi[- ]free\b.{0,30}\bbeamform\w*\b|\b(?:rotary|movable|fluid) antenna\b.{0,30}\bbeamform\w*\b|\breconfigurable intelligent surface\w*\b",
        re.IGNORECASE,
    )),
    ("astro_cosmology", re.compile(
        r"\b21[- ]cm\b|\bcosmolog\w*\b|\bpulsar\w*\b|\bexoplanet\w*\b|\binterferometr\w*\b.{0,25}\bgalax\w*\b",
        re.IGNORECASE,
    )),
]

DROP_CATEGORIES = {"quant-ph", "astro-ph.CO", "astro-ph.GA", "astro-ph.SR", "hep-ex", "hep-ph"}


def prefilter(title: str, abstract: str = "", category: str = "") -> tuple[Action, str]:
    text = f"{title}\n{abstract}"

    if SAFE_OVERRIDE.search(text):
        return ("pass", "safe_override")

    if QUANTUM_PATTERNS.search(text):
        if QUANTUM_KEEP_REF.search(title):
            return ("flag_quantum_ref", "rydberg_ref")
        return ("drop", "quantum_rydberg")

    if category and any(c.strip() in DROP_CATEGORIES for c in category.split(",")):
        return ("drop", f"category:{category}")

    for reason, pattern in HARD_DROP_PATTERNS:
        if pattern.search(text):
            return ("drop", reason)

    return ("pass", "ok")