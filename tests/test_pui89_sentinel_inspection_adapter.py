import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from pui89_sentinel_inspection_adapter import (
    adapt_sentinel_inspection_mock,
    build_sentinel_inspection_v01_records,
)

def request():
    return {
        "request_id": "sentinel-inspection-001",
        "timestamp": "2026-12-29T10:00:01Z",
        "evidence": {
            "source_id": "sentinel-fixture-001",
            "source_ref": "synthetic://sentinel/inspection/001",
            "timestamp": "2026-12-29T10:00:00Z",
            "evidence_kind": "synthetic",
            "lineage": ["fixture-generator-v1"],
        },
        "mock_observation": {
            "asset_context": "synthetic pump-house exterior inspection",
            "modality_observations": [
                {"modality": "rgb", "context": "synthetic visual surface context", "sensor_id": "camera-fixture"},
                {"modality": "thermal", "context": "synthetic thermal anomaly cue", "sensor_id": "thermal-fixture"},
            ],
        },
    }

class SentinelInspectionSharedCoreTests(unittest.TestCase):
    def test_maps_to_active_industrial_inspection_domain_and_advisory_only(self):
        bundle = build_sentinel_inspection_v01_records(adapt_sentinel_inspection_mock(request()))
        self.assertEqual(bundle["observation"]["schema_version"], "0.1.0")
        self.assertEqual(bundle["observation"]["payload"]["domain"], "industrial_inspection")
        self.assertEqual(bundle["observation"]["source"]["source_type"], "simulation")
        self.assertEqual(bundle["observation"]["quality"]["status"], "unknown")
        authority = bundle["action_proposal"]["authority"]
        self.assertEqual(authority["mode"], "advisory_only")
        self.assertTrue(authority["human_approval_required"])
        self.assertFalse(authority["execution_authorized"])

    def test_rejects_legacy_narcotics_forensic_and_enforcement_scope(self):
        for key in ("narcotics", "chemical_identity", "suspect_score", "enforcement_action", "forensic_spectrum"):
            invalid = request()
            invalid["mock_observation"][key] = "not-allowed"
            with self.subTest(key=key), self.assertRaises(ValueError):
                adapt_sentinel_inspection_mock(invalid)

    def test_rejects_xray_and_chemical_modalities(self):
        for modality in ("xray", "chemical"):
            invalid = request()
            invalid["mock_observation"]["modality_observations"][0]["modality"] = modality
            with self.subTest(modality=modality), self.assertRaises(ValueError):
                adapt_sentinel_inspection_mock(invalid)

    def test_rejects_physical_command_fields(self):
        invalid = request()
        invalid["motor_command"] = {"move": "forward"}
        with self.assertRaises(ValueError):
            adapt_sentinel_inspection_mock(invalid)

    def test_rejects_real_or_malformed_evidence_and_timestamps(self):
        for kind, timestamp in (("observed", "2026-12-29T10:00:00Z"), ("synthetic", "2026-12-29T10:00:00")):
            invalid = request()
            invalid["evidence"]["evidence_kind"] = kind
            invalid["evidence"]["timestamp"] = timestamp
            with self.subTest(kind=kind, timestamp=timestamp), self.assertRaises(ValueError):
                build_sentinel_inspection_v01_records(adapt_sentinel_inspection_mock(invalid))

    def test_local_shared_core_schema_invariants(self):
        bundle = build_sentinel_inspection_v01_records(adapt_sentinel_inspection_mock(request()))
        for key, filename in (("observation", "observation.schema.json"),
                              ("action_proposal", "action-proposal.schema.json")):
            schema = json.loads((ROOT / "schemas" / "v0.1" / filename).read_text(encoding="utf-8"))
            self.assertEqual(schema["properties"]["schema_version"]["const"], "0.1.0")
            self.assertTrue(set(schema["required"]).issubset(bundle[key].keys()))

if __name__ == "__main__":
    unittest.main()
