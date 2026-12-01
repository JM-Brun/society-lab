import json
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


class ConceptIdentifierSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = json.loads((ROOT / "schemas" / "concept.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        cls.validator = Draft202012Validator(schema)

    def valid_record(self, identifier):
        return {
            "id": identifier,
            "label": "Concept test",
            "definition": "A sufficiently detailed concept definition.",
            "domain_ids": ["DOMAIN-ECONOMY"],
        }

    def test_accepts_existing_semantic_identifier_shapes(self):
        for identifier in (
            "CONCEPT-CAUSAL-ALTERNATIVE-EXPLANATION",
            "CONCEPT-DELIBERATIVE-DEMOCRACY",
            "CONCEPT-DOUBLE-CARBON-CONSTRAINT",
        ):
            with self.subTest(identifier=identifier):
                self.assertEqual(list(self.validator.iter_errors(self.valid_record(identifier))), [])

    def test_rejects_opaque_sequential_identifiers(self):
        for identifier in ("CONCEPT-001", "CONCEPT-123", "CONCEPT-0001"):
            with self.subTest(identifier=identifier):
                self.assertTrue(list(self.validator.iter_errors(self.valid_record(identifier))))

    def test_all_canonical_concept_ids_validate(self):
        registry = yaml.safe_load(
            (ROOT / "knowledge" / "concepts" / "registry.yml").read_text(encoding="utf-8")
        )
        for concept in registry["concepts"]:
            with self.subTest(identifier=concept["id"]):
                self.assertEqual(list(self.validator.iter_errors(concept)), [])


if __name__ == "__main__":
    unittest.main()
