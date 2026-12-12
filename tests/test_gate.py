"""Synthetic controls for the canonical research integrity validator."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

CORE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CORE / "tools"))
from validate import validate, review_digest


class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(CORE / "schemas", self.root / "schemas")
        for name in ("claims", "evidence", "reviews", "artifacts"):
            (self.root / name).mkdir()
        self.cid = "CIR-01-C001"
        self.eid = "CIR-01-E001"
        self.rid = "CIR-01-R001"
        self.claim = dict(id=self.cid, statement="Synthetic hypothesis",
                          status="proposed", evidence_refs=[], review_refs=[],
                          falsification_criteria="Synthetic negative control")
        self.write("research.json", dict(id="CIR-01", schema_version="0.1.0"))
        self.save_claim()

    def write(self, path, value):
        (self.root / path).write_text(json.dumps(value), encoding="utf-8")

    def save_claim(self, **changes):
        self.claim.update(changes)
        self.write(f"claims/{self.cid}.json", self.claim)

    def add_evidence(self):
        data = b"synthetic evidence"
        (self.root / "artifacts" / "fixture.txt").write_bytes(data)
        self.evidence = dict(id=self.eid, description="Synthetic fixture",
                             path="artifacts/fixture.txt",
                             sha256=hashlib.sha256(data).hexdigest(),
                             source_repository="example/fixture",
                             source_commit="0" * 40, kind="test")
        self.write(f"evidence/{self.eid}.json", self.evidence)

    def bind_review(self, decision="supported"):
        self.add_evidence()
        self.save_claim(status=decision, evidence_refs=[self.eid],
                        review_refs=[self.rid])
        self.review = dict(id=self.rid, claim_id=self.cid,
                           claim_sha256=review_digest(self.claim, {self.eid: self.evidence}),
                           reviewer="Synthetic declaration, not human approval",
                           decision=decision, rationale="Synthetic positive control")
        self.write(f"reviews/{self.rid}.json", self.review)

    def test_proposed_claim(self):
        result = validate(self.root)
        self.assertEqual(len(result["claims"]), 1)
        self.assertEqual(result["validation"], "structural_and_local_integrity_only")

    def test_empty_claims(self):
        (self.root / f"claims/{self.cid}.json").unlink()
        with self.assertRaisesRegex(ValueError, "empty claim set"):
            validate(self.root)

    def test_missing_evidence(self):
        self.save_claim(evidence_refs=[self.eid])
        with self.assertRaisesRegex(ValueError, "unknown evidence"):
            validate(self.root)

    def test_unsupported_promotion(self):
        self.save_claim(status="supported")
        with self.assertRaisesRegex(ValueError, "missing evidence"):
            validate(self.root)

    def test_evidence_without_review(self):
        self.add_evidence()
        self.save_claim(status="supported", evidence_refs=[self.eid])
        with self.assertRaisesRegex(ValueError, "missing matching review declaration"):
            validate(self.root)

    def test_supported_fixture(self):
        self.bind_review()
        self.assertEqual(validate(self.root)["claims"][0]["status"], "supported")

    def test_contradicted_fixture(self):
        self.bind_review("contradicted")
        self.assertEqual(validate(self.root)["claims"][0]["status"], "contradicted")

    def test_digest_mismatch(self):
        self.add_evidence()
        (self.root / "artifacts" / "fixture.txt").write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            validate(self.root)

    def test_changed_evidence_invalidates_review(self):
        self.bind_review()
        data = b"changed but internally consistent"
        (self.root / "artifacts" / "fixture.txt").write_bytes(data)
        self.evidence["sha256"] = hashlib.sha256(data).hexdigest()
        self.write(f"evidence/{self.eid}.json", self.evidence)
        with self.assertRaisesRegex(ValueError, "missing matching review declaration"):
            validate(self.root)

    def test_changed_claim_invalidates_review(self):
        self.bind_review()
        self.save_claim(statement="Changed hypothesis")
        with self.assertRaisesRegex(ValueError, "missing matching review declaration"):
            validate(self.root)

    def test_invalid_status(self):
        self.save_claim(status="verified_by_ai")
        with self.assertRaisesRegex(ValueError, "invalid enum"):
            validate(self.root)

    def test_unknown_field(self):
        self.save_claim(unexpected="not allowed")
        with self.assertRaisesRegex(ValueError, "unknown keys"):
            validate(self.root)

    def test_duplicate_key(self):
        p = self.root / f"claims/{self.cid}.json"
        p.write_text('{"id":"CIR-01-C001","id":"CIR-01-C001"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            validate(self.root)

    def test_artifact_escape(self):
        self.add_evidence()
        (self.root / "outside.txt").write_bytes(b"synthetic evidence")
        self.evidence["path"] = "artifacts/../outside.txt"
        self.write(f"evidence/{self.eid}.json", self.evidence)
        with self.assertRaisesRegex(ValueError, "missing/unsafe artifact"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
