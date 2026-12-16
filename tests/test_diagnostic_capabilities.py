"""Contract checks for the declarative diagnostic capability inventory."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "tools" / "capabilities.yml"
SCHEMA = ROOT / "schemas" / "tool-capabilities.schema.json"


class DiagnosticCapabilityManifestTests(unittest.TestCase):
    def test_manifest_matches_schema_and_declares_existing_unique_scripts(self) -> None:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        manifest = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(manifest)

        commands = manifest["commands"]
        ids = [command["id"] for command in commands]
        scripts = [command["script"] for command in commands]
        self.assertEqual(
            set(ids),
            {
                "ingestion-candidate-preflight",
                "graph-reconciliation",
                "registry-validation",
                "synthesis-freshness",
                "synthesis-validation",
                "source-impact-trace",
            },
            "the inventory must cover the six audited diagnostics",
        )
        self.assertEqual(len(ids), len(set(ids)), "command identifiers must be unique")
        self.assertEqual(len(scripts), len(set(scripts)), "each script must be declared once")

        for command in commands:
            for input_item in command["inputs"]:
                if input_item["mode"] in {
                    "optional_read",
                    "conditional_read",
                    "optional_revision_read",
                }:
                    self.assertTrue(
                        input_item.get("condition"),
                        f"{command['id']}: conditional input needs an explicit condition",
                    )

        for command in commands:
            with self.subTest(command=command["id"]):
                self.assertEqual(command["command"][:2], ["python", command["script"]])
                self.assertTrue((ROOT / command["script"]).is_file(), command["script"])
                self.assertEqual(command["side_effects"]["canonical_data_mutation"], "none")
                self.assertTrue(command["failure_reporting"]["diagnostics_preserved"])

    def test_optional_report_writes_are_not_declared_as_registry_mutations(self) -> None:
        manifest = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
        by_id = {command["id"]: command for command in manifest["commands"]}

        for command_id in ("graph-reconciliation", "source-impact-trace"):
            command = by_id[command_id]
            self.assertTrue(command["outputs"]["files"])
            self.assertEqual(
                command["side_effects"]["filesystem_writes"],
                "caller_selected_report_only",
            )

        freshness = by_id["synthesis-freshness"]
        self.assertEqual(freshness["outputs"]["environment"][0]["name"], "GITHUB_STEP_SUMMARY")
        self.assertEqual(
            freshness["side_effects"]["filesystem_writes"],
            "optional_ci_summary_only",
        )


if __name__ == "__main__":
    unittest.main()
