import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audit"))

from audit_registry_coverage import TARGETS, audit_syntheses, inventory


class RegistryCoverageTargetTests(unittest.TestCase):
    def test_inventory_covers_every_validated_canonical_registry(self):
        targets = {registry: (collection, schema, prefix) for _, registry, collection, schema, prefix, _ in TARGETS}
        expected = {
            "sources/registry.yml": ("sources", "schemas/source.schema.json", "SOURCE"),
            "research/studies/registry.yml": ("studies", "schemas/study.schema.json", "STUDY"),
            "research/datasets/registry.yml": ("datasets", "schemas/dataset.schema.json", "DATASET"),
            "claims/registry.yml": ("claims", "schemas/claim.schema.json", "CLAIM"),
            "hypotheses/registry.yml": ("hypotheses", "schemas/hypothesis.schema.json", "HYPOTHESIS"),
            "forecasts/registry.yml": ("forecasts", "schemas/forecast.schema.json", "FORECAST"),
            "dossiers/registry.yml": ("dossiers", "schemas/dossier.schema.json", "DOSSIER"),
            "knowledge/concepts/registry.yml": ("concepts", "schemas/concept.schema.json", "CONCEPT"),
            "knowledge/mechanisms/registry.yml": ("mechanisms", "schemas/mechanism.schema.json", "MECHANISM"),
        }
        self.assertEqual(targets, expected)


class RegistryCoverageFileCountTests(unittest.TestCase):
    def test_yaml_file_count_is_distinct_from_canonical_record_count(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "sources").mkdir()
            (root / "schemas").mkdir()
            (root / "sources" / "registry.yml").write_text(
                "sources:\\n  - id: SOURCE-A\\n", encoding="utf-8"
            )
            (root / "sources" / "lifecycle.yml").write_text(
                "events: []\\n", encoding="utf-8"
            )
            (root / "sources" / "source-a.yml").write_text(
                "id: SOURCE-A\\n", encoding="utf-8"
            )
            (root / "schemas" / "source.schema.json").write_text(
                json.dumps({"properties": {"id": {}}, "required": ["id"]}),
                encoding="utf-8",
            )
            target = (
                "Source", "sources/registry.yml", "sources",
                "schemas/source.schema.json", "SOURCE", "sources",
            )
            with patch("audit_registry_coverage.ROOT", root):
                result = inventory(target)

        self.assertEqual(result["records"], 1)
        self.assertEqual(result["yaml_files_in_directory"], 3)
        self.assertNotIn("record_files", result)


class SynthesisRegistryIntegrityTests(unittest.TestCase):
    def test_dossier_to_synthesis_mappings_resolve(self):
        result = audit_syntheses()
        self.assertGreater(result["entries"], 0)
        self.assertGreater(result["distinct_syntheses"], 0)
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
