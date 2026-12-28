import math

import pytest

from narcotics_platform.fusion import ModalityEvidence, MultimodalFusion


def test_fusion_prefers_multi_modal_agreement_for_inspection_labels():
    result = MultimodalFusion().fuse([
        ModalityEvidence("rgb", "obstacle", 0.8),
        ModalityEvidence("depth", "obstacle", 0.7),
        ModalityEvidence("thermal", "unknown_inspection_state", 0.3),
    ])
    assert result.label == "obstacle"
    assert result.agreement > 0.5


def test_empty_fusion_abstains_to_inspection_unknown():
    result = MultimodalFusion().fuse([])
    assert result.label == "unknown_inspection_state"
    assert result.confidence == 0.0
    assert result.evidence_count == 0


def test_duplicate_observations_from_one_modality_do_not_inflate_agreement():
    result = MultimodalFusion().fuse([
        ModalityEvidence("rgb", "obstacle", 0.8, source_id="frame-1"),
        ModalityEvidence("rgb", "obstacle", 0.8, source_id="frame-2"),
        ModalityEvidence("depth", "obstacle", 0.7, source_id="depth-1"),
    ])
    assert result.agreement == 1.0
    assert result.contributing_modalities == ("depth", "rgb")


def test_contradictory_modalities_are_explicitly_flagged():
    result = MultimodalFusion().fuse([
        ModalityEvidence("rgb", "obstacle", 0.9),
        ModalityEvidence("thermal", "no_anomaly", 0.8),
    ])
    assert result.contradiction is True


@pytest.mark.parametrize(
    "bad_value",
    [math.nan, math.inf, -math.inf, -0.01, 1.01, True, "0.8", None],
)
@pytest.mark.parametrize("field", ["confidence", "quality"])
def test_modality_evidence_rejects_invalid_numeric_values(field, bad_value):
    values = {"modality": "rgb", "label": "obstacle", "confidence": 0.8, "quality": 1.0}
    values[field] = bad_value
    with pytest.raises(ValueError):
        ModalityEvidence(**values)


@pytest.mark.parametrize("field", ["modality", "label"])
@pytest.mark.parametrize("bad_value", ["", "   ", None, 3])
def test_modality_evidence_rejects_missing_or_invalid_identity(field, bad_value):
    values = {"modality": "rgb", "label": "obstacle", "confidence": 0.8, "quality": 1.0}
    values[field] = bad_value
    with pytest.raises(ValueError):
        ModalityEvidence(**values)
