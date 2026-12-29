"""Synthetic, human-reviewed adapter for the active PUI89 Sentinel inspection product."""
from __future__ import annotations
from typing import Any
from pui89_project_adapter_common import build_review_envelope, reject_command_fields

ALLOWED_MODALITIES = {"rgb", "audio", "thermal", "acoustic", "depth", "lidar", "radar", "imu", "gps"}
FORBIDDEN_SCOPE_KEYS = {
    "chemical_identity", "substance_name", "drug_name", "narcotics",
    "guilt", "suspect_score", "enforcement_action", "detention",
    "arrest", "seizure", "prosecution", "xray",
}

def _reject_legacy_scope(value: Any) -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            lowered = str(key).lower()
            if lowered in FORBIDDEN_SCOPE_KEYS or "narcotic" in lowered or "forensic" in lowered:
                raise ValueError(f"legacy screening/forensic scope is outside Sentinel inspection: {key}")
            _reject_legacy_scope(child)
    elif isinstance(value, list):
        for child in value:
            _reject_legacy_scope(child)

def adapt_sentinel_inspection_mock(request: Any) -> dict[str, Any]:
    if not isinstance(request, dict):
        raise ValueError("request must be an object")
    reject_command_fields(request)
    _reject_legacy_scope(request)
    sample = request.get("mock_observation")
    if not isinstance(sample, dict):
        raise ValueError("mock_observation must be an object")
    asset_context = sample.get("asset_context")
    if not isinstance(asset_context, str) or not asset_context.strip():
        raise ValueError("asset_context must be a non-empty inspection-context string")
    channels = sample.get("modality_observations")
    if not isinstance(channels, list) or not channels:
        raise ValueError("modality_observations must be a non-empty list")
    cleaned = []
    for index, channel in enumerate(channels):
        if not isinstance(channel, dict):
            raise ValueError(f"modality_observations[{index}] must be an object")
        modality = channel.get("modality")
        context = channel.get("context")
        if modality not in ALLOWED_MODALITIES:
            raise ValueError(f"modality_observations[{index}] has unsupported Sentinel inspection modality")
        if not isinstance(context, str) or not context.strip():
            raise ValueError(f"modality_observations[{index}].context must be non-empty")
        item = {"modality": modality, "context": context}
        sensor_id = channel.get("sensor_id")
        if sensor_id is not None:
            if not isinstance(sensor_id, str) or not sensor_id.strip():
                raise ValueError(f"modality_observations[{index}].sensor_id must be non-empty when supplied")
            item["sensor_id"] = sensor_id
        cleaned.append(item)
    observation = {
        "domain": "industrial_inspection",
        "observation_type": "inspection_context_for_human_review",
        "asset_context": asset_context,
        "modality_observations": cleaned,
        "interpretation": "non_diagnostic_inspection_context_only",
    }
    return build_review_envelope(
        project_id="sentinel_industrial_inspection",
        request=request,
        observation=observation,
        modality="multimodal_inspection_mock_fixture",
        limitations=[
            "Synthetic inspection fixture only; no live sensor reading or model inference is represented.",
            "No structural integrity, atmosphere, electrical safety or site-entry safety conclusion is produced.",
            "Do not infer that a site or asset is safe to enter from this record.",
            "No robot movement, gait, actuator or mission command is authorised.",
            "A qualified human operator must review evidence and the site-specific hazard assessment.",
        ],
    )

def _timestamp(value: Any) -> str:
    from datetime import datetime
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp must be a non-empty ISO-8601 string")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("timestamp must be valid ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp must include a timezone")
    return value

def build_sentinel_inspection_v01_records(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict):
        raise ValueError("envelope must be an object")
    evidence = envelope.get("evidence")
    observations = envelope.get("observations")
    message = envelope.get("agent_message")
    if not isinstance(evidence, dict) or not isinstance(observations, list) or not observations or not isinstance(message, dict):
        raise ValueError("envelope must contain evidence, observations and agent_message")
    source_id = evidence.get("source_id")
    if not isinstance(source_id, str) or not source_id.strip():
        raise ValueError("evidence.source_id must be a non-empty string")
    observed_at = _timestamp(evidence.get("timestamp"))
    recorded_at = _timestamp(message.get("timestamp"))
    if evidence.get("evidence_kind") != "synthetic":
        raise ValueError("Sentinel inspection adapter accepts synthetic fixtures only")
    source_ref = evidence.get("source_ref")
    if not isinstance(source_ref, str) or not source_ref.startswith("synthetic://"):
        raise ValueError("synthetic evidence source_ref must use synthetic://")
    source_observation = observations[0]
    if not isinstance(source_observation, dict) or source_observation.get("domain") != "industrial_inspection":
        raise ValueError("observation must use the active industrial_inspection domain")
    observation = {
        "schema_version": "0.1.0",
        "observation_id": source_id,
        "observed_at": observed_at,
        "source": {"source_id": source_id, "source_type": "simulation",
                   "device_or_system": "PUI89 Sentinel synthetic inspection adapter"},
        "modality": "other",
        "payload": source_observation,
        "quality": {"status": "unknown",
                    "notes": "Synthetic inspection context only; physical sensor quality and asset condition are not established."},
        "uncertainty": {"description": "No physical inspection, sensor calibration or model accuracy is established."},
        "provenance": {"recorded_at": recorded_at, "dataset_or_file": source_ref},
    }
    proposal = {
        "schema_version": "0.1.0",
        "proposal_id": f"sentinel-inspection-review:{source_id}",
        "created_at": recorded_at,
        "objective": "Request human review of synthetic industrial inspection context.",
        "actions": [{
            "action_id": f"review:{source_id}",
            "description": "Review inspection observations, provenance, uncertainty and site-specific hazards.",
            "risk_level": "unknown",
            "preconditions": ["Verify site authorisation and independent evidence.",
                              "Complete a site-specific hazard assessment before entry or movement.",
                              "Keep the human operator in control."],
            "expected_effect": "A human reviewer records evidence limitations or requests further inspection.",
            "hazards": ["Synthetic context is not a structural or atmospheric safety assessment.",
                        "No robot movement or hazardous-site entry is authorised."],
            "evidence_refs": [source_id],
        }],
        "authority": {"mode": "advisory_only", "human_approval_required": True,
                      "execution_authorized": False},
        "uncertainties": ["Synthetic fixture only; no real-world inspection performance is validated."],
    }
    return {"observation": observation, "action_proposal": proposal}
