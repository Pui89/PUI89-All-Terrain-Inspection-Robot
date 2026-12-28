import pytest

from narcotics_platform.sensor_quality import SensorStatus, assess_sensor_quality


def test_sensor_quality_reports_degraded_modality():
    report = assess_sensor_quality({
        "rgb": SensorStatus("rgb", quality=0.9),
        "thermal": SensorStatus("thermal", quality=0.3),
    })
    assert "thermal" in report.degraded_modalities
    assert report.usable


def test_missing_required_modality_blocks_use():
    report = assess_sensor_quality(
        {"rgb": SensorStatus("rgb", quality=0.95)},
        required_modalities={"rgb", "depth"},
    )
    assert not report.usable
    assert "depth" in report.reasons[0] or any("required" in reason for reason in report.reasons)


def test_missing_optional_modality_is_reported_but_does_not_block():
    report = assess_sensor_quality(
        {"rgb": SensorStatus("rgb", quality=0.95)},
        required_modalities={"rgb"},
    )
    assert report.usable


def test_calibration_identifier_can_be_required_by_profile():
    missing = assess_sensor_quality(
        {"rgb": SensorStatus("rgb", quality=0.95)},
        require_calibration=True,
    )
    present = assess_sensor_quality(
        {"rgb": SensorStatus("rgb", quality=0.95, calibration_id="CAL-RGB-001")},
        require_calibration=True,
    )
    assert not missing.usable
    assert present.usable


def test_unsynchronized_sensor_blocks_use():
    report = assess_sensor_quality({
        "rgb": SensorStatus("rgb", quality=0.95, synchronized=False),
    })
    assert not report.usable


def test_boolean_quality_is_rejected():
    with pytest.raises(ValueError):
        SensorStatus("rgb", quality=True)
