from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass
from typing import Any

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    BadRequestError,
    OpenAI,
    RateLimitError,
)

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MAX_TEXT_CHARS = 6000

SYSTEM_PROMPT = """You grade research papers for a Master's dissertation building a **frequency-selective personal RF dosimeter** (receive-only ambient EMF exposure logger using an RF switch, SDR front-end like RTL-SDR/HackRF, and MCU logging, evaluated against ICNIRP/IEEE limits and body-worn artifacts).

CRITICAL RULES:
1. Score the 4 sub-scores independently on their own merit. A paper does NOT need exposure/dosimetry keywords to earn high `arch_transferability` or `calibration_validation`.
2. Do NOT zero out sub-scores just because a flag (such as `is_rydberg_quantum` or `is_tx_sar_reduction_only`) is true. Python enforces the final caps automatically.
3. Set a boolean flag to true ONLY when the paper's PRIMARY topic literally matches that flag. Passive/reciprocal antennas, SDR spectrum sensing, measurement-system validation (even for SAR setups), VNA calibration, and spatial EMF mapping are NOT implant/Tx-only/beamforming papers.
4. Never reward bare keywords like "SAR", "ICNIRP", or "phantom" unless the paper measures ambient/personal exposure or validates a measurement system.
5. Do NOT output a combined 1-10 score.

Sub-score rubric:
- exposimetry_rx_match (0-4):
  4 = Directly studies personal/ambient frequency-selective RF exposure logging or body-worn RF dosimeters.
  3 = Ambient RF field/base-station/Wi-Fi exposure survey methodology against exposure limits (ICNIRP/IEEE).
  2 = Spatial EMF field mapping/reconstruction, body-worn Rx measurement error budgets, or validation of SAR/EMF measurement systems (metrology, NOT Tx antenna design).
  1 = Spectrum monitoring or propagation measurements with no explicit exposure limits.
  0 = No ambient/personal exposure, field mapping, or EMF metrology angle.
- arch_transferability (0-4):
  4 = Portable/mobile SDR, RF-switch, or spectrum-monitoring hardware/firmware directly adaptable to a handheld frequency-selective logger.
  3 = Field RF capture pipelines, PSD/weak-signal estimation DSP, or ultra-low-power envelope/wake-up Rx architectures.
  2 = Broadband, flexible, or quasi-isotropic antenna usable as a passive/Rx probe front-end (even if pitched for IoT/comms).
  1 = Tangential Rx hardware component or commercial meter workflow.
  0 = No transferable Rx hardware, DSP, or probe antenna.
- calibration_validation (0-3):
  3 = Directly transferable calibration/metrology: non-anechoic multipath cleanup, VNA/probe uncertainty budgets, multi-variable SAR/EMF measurement-system validation, or body-shadowing characterization.
  2 = Spatial field reconstruction/interpolation or empirical body-worn/phantom measurements with reported error metrics.
  1 = Empirical field/lab survey protocol or commercial meter comparison against standards.
  0 = Simulation-only or unrelated validation.
- usability_novelty (0-1):
  1 = Open/low-cost hardware, concrete error budget, reproducible sweep/survey configuration, or useful benchmark survey/reference.
  0 = Otherwise.
"""

USER_TEMPLATE = """Title: {title}
Existing Category: {category}
Paper Text / Summary:
{text}

Return strictly valid JSON matching this schema:
{{
  "rationale": "<=25 words explaining why this fits or misses a receive-only personal RF dosimeter",
  "bucket": "01_rf_dosimetry_exposure | 02_probes_calibration_phantoms | 03_antennas_wearables | 04_receivers_sdr_detectors | 05_low_power_sensors_harvesting | 06_quantum_reference | unrelated",
  "exposimetry_rx_match": 0,
  "arch_transferability": 0,
  "calibration_validation": 0,
  "usability_novelty": 0,
  "flags": {{
    "is_rydberg_quantum": false,
    "is_mri_or_coil": false,
    "is_implant_or_inbody": false,
    "is_medical_imaging": false,
    "is_wpt_ev": false,
    "is_pure_comms_beamforming": false,
    "is_tx_sar_reduction_only": false
  }}
}}"""

EXPECTED_FLAGS = (
    "is_rydberg_quantum",
    "is_mri_or_coil",
    "is_implant_or_inbody",
    "is_medical_imaging",
    "is_wpt_ev",
    "is_pure_comms_beamforming",
    "is_tx_sar_reduction_only",
)

@dataclass(frozen=True)
class ModelTarget:
    name: str
    base_url: str
    api_key: str
    model: str
    use_json_mode: bool = True


_CLIENT_CACHE: dict[tuple[str, str], OpenAI] = {}


def _build_targets() -> list[ModelTarget]:
    targets: list[ModelTarget] = []
    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    openrouter_key = os.environ.get("OPENROUTER_API_KEY", "").strip()

    if gemini_key:
        primary_model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
        targets.append(ModelTarget("gemini_primary", GEMINI_BASE_URL, gemini_key, primary_model, True))
        if primary_model != "gemini-3.1-flash-lite":
            targets.append(ModelTarget("gemini_fallback", GEMINI_BASE_URL, gemini_key, "gemini-3.1-flash-lite", True))

    if openrouter_key:
        or_model = os.environ.get("OPENROUTER_MODEL", "openrouter/free").strip()
        targets.append(ModelTarget("openrouter", OPENROUTER_BASE_URL, openrouter_key, or_model, False))

    if not targets:
        raise RuntimeError("Neither GEMINI_API_KEY nor OPENROUTER_API_KEY is set.")
    return targets


def _get_client(target: ModelTarget) -> OpenAI:
    key = (target.base_url, target.api_key)
    if key not in _CLIENT_CACHE:
        _CLIENT_CACHE[key] = OpenAI(base_url=target.base_url, api_key=target.api_key, timeout=60.0)
    return _CLIENT_CACHE[key]


def extract_json(raw_text: str) -> dict[str, Any]:
    """Strip reasoning tags/markdown fences and parse the first JSON object."""
    cleaned = re.sub(r"<think>.*?</think>", "", raw_text, flags=re.DOTALL | re.IGNORECASE).strip()
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", cleaned, flags=re.IGNORECASE).strip()
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise ValueError(f"No JSON object found in response: {cleaned[:200]!r}")
    data = json.loads(cleaned[start : end + 1])
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object, got {type(data).__name__}")
    return data


def _normalize_payload(data: dict[str, Any], model_label: str) -> dict[str, Any]:
    raw_flags = data.get("flags") if isinstance(data.get("flags"), dict) else {}
    return {
        "rationale": str(data.get("rationale", "")).strip(),
        "bucket": str(data.get("bucket", "unrelated")).strip(),
        "exposimetry_rx_match": data.get("exposimetry_rx_match", 0),
        "arch_transferability": data.get("arch_transferability", 0),
        "calibration_validation": data.get("calibration_validation", 0),
        "usability_novelty": data.get("usability_novelty", 0),
        "flags": {flag: bool(raw_flags.get(flag, False)) for flag in EXPECTED_FLAGS},
        "_model": model_label,
    }


def _call_target(target: ModelTarget, user_prompt: str, max_retries: int) -> dict[str, Any]:
    client = _get_client(target)
    use_json_mode = target.use_json_mode
    last_err: Exception | None = None

    for attempt in range(max_retries + 1):
        kwargs: dict[str, Any] = {
            "model": target.model,
            "temperature": 0,
            "max_tokens": 1024,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        }
        if use_json_mode:
            kwargs["response_format"] = {"type": "json_object"}

        try:
            resp = client.chat.completions.create(**kwargs)
            content = resp.choices[0].message.content or ""
            parsed = extract_json(content)
            return _normalize_payload(parsed, f"{target.name}:{target.model}")
        except BadRequestError as exc:
            last_err = exc
            # Some providers/models reject response_format; retry once without it.
            if use_json_mode:
                use_json_mode = False
                continue
            raise
        except (ValueError, json.JSONDecodeError) as exc:
            last_err = exc
            if attempt < max_retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise
        except (RateLimitError, APITimeoutError, APIConnectionError) as exc:
            last_err = exc
            if attempt < max_retries:
                time.sleep(3.0 * (2**attempt))
                continue
            raise
        except APIStatusError as exc:
            last_err = exc
            if exc.status_code >= 500 and attempt < max_retries:
                time.sleep(3.0 * (2**attempt))
                continue
            raise

    raise RuntimeError(f"Target {target.name}:{target.model} failed: {last_err}")


def call_llm(title: str, text: str = "", category: str = "", max_retries: int = 2) -> dict[str, Any]:
    """Grade one paper using Gemini first and OpenRouter as fallback."""
    clipped_text = (text or "No summary text found; score from title only.").strip()
    if len(clipped_text) > MAX_TEXT_CHARS:
        clipped_text = clipped_text[:MAX_TEXT_CHARS] + "\n...[truncated]"

    user_prompt = USER_TEMPLATE.format(
        title=title.strip(),
        category=(category or "unknown").strip(),
        text=clipped_text,
    )

    errors: list[str] = []
    for target in _build_targets():
        try:
            return _call_target(target, user_prompt, max_retries=max_retries)
        except Exception as exc:
            errors.append(f"{target.name}({target.model}): {exc}")

    raise RuntimeError("All LLM targets failed:\n  " + "\n  ".join(errors))