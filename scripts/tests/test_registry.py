from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from common import audit_map, compute_statistics, load_protocols, provider_map, source_map  # noqa: E402


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_protocols()

    def test_expected_baseline_shape(self):
        stats = compute_statistics(self.records)
        self.assertEqual(stats["totals"]["all_records"], 25)
        self.assertEqual(stats["totals"]["core_records"], 20)
        self.assertEqual(stats["totals"]["adjacent_records"], 5)
        self.assertEqual(stats["totals"]["providers"], 18)

    def test_adjacent_records_are_not_tunnel_protocols(self):
        adjacent = [record for record in self.records if record["scope"] == "adjacent"]
        self.assertTrue(adjacent)
        self.assertTrue(all(record["kind"] not in {"tunnel_protocol", "branded_protocol_variant", "branded_protocol_stack", "obfuscation_transport"} for record in adjacent))

    def test_references_are_resolvable(self):
        providers = provider_map()
        sources = source_map()
        audits = audit_map()
        for record in self.records:
            self.assertIn(record["provider_id"], providers)
            for ids in record["evidence"].values():
                self.assertTrue(set(ids) <= set(sources))
            self.assertTrue(set(record["verification"]["audit_ids"]) <= set(audits))

    def test_dedicated_audits_have_public_normalized_records(self):
        audits = audit_map()
        for record in self.records:
            if record["verification"]["audit_status"] == "published_dedicated":
                self.assertTrue(record["verification"]["audit_ids"])
                for audit_id in record["verification"]["audit_ids"]:
                    self.assertTrue(audits[audit_id]["public_report"])
                    self.assertIn(record["id"], audits[audit_id]["protocol_ids"])

    def test_query_core_json(self):
        completed = subprocess.run(
            [sys.executable, "scripts/query.py", "--core-only", "--format", "json"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        result = json.loads(completed.stdout)
        self.assertEqual(len(result), 20)
        self.assertTrue(all(record["scope"] == "core" for record in result))

    def test_generated_output_is_current(self):
        completed = subprocess.run(
            [sys.executable, "scripts/build.py", "--check"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)


if __name__ == "__main__":
    unittest.main()
