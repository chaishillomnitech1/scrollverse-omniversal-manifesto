import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OBS = ROOT / "OBSERVATORY"

class ResearchLayerContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (OBS / "atlas" / "index.html").read_text(encoding="utf-8")
        cls.schema = json.loads((OBS / "DISCOVERY-RECORD.schema.json").read_text(encoding="utf-8"))
        cls.sources = json.loads((OBS / "SOURCES.json").read_text(encoding="utf-8"))
        cls.discoveries = json.loads((OBS / "discoveries" / "index.json").read_text(encoding="utf-8"))
        cls.pyramids = json.loads((OBS / "pyramids" / "index.json").read_text(encoding="utf-8"))
        cls.aurellion = json.loads((OBS / "integrations" / "AURELLION-READ-ONLY-CONTRACT.json").read_text(encoding="utf-8"))

    def test_geographic_coordinates_require_provenance_fields(self):
        geo = self.schema["properties"]["geographic_origin"]["properties"]
        self.assertIn("coordinate_source_reference", geo)
        self.assertIn("coordinate_method", geo)
        self.assertIn("coordinate_recorded_at_utc", geo)

    def test_map_gate_requires_completed_review_and_source_backed_coordinates(self):
        self.assertIn('r.review.domain_review_status==="complete"', self.html)
        self.assertIn('g.precision!=="unknown"', self.html)
        self.assertIn('!g.sensitive_location', self.html)
        self.assertIn('safeUrl(g.coordinate_source_reference)', self.html)

    def test_timeline_keeps_original_dates_and_revisions_separate(self):
        self.assertIn("event_or_publication_date", self.html)
        self.assertIn("revision_history", self.html)
        self.assertIn("Original event / publication date", self.html)
        self.assertIn("Later interpretation / revision", self.html)

    def test_evidence_comparison_is_claim_level(self):
        self.assertIn("claim_records", self.html)
        self.assertIn("independent_corroboration", self.html)
        self.assertIn("competing_explanations", self.html)

    def test_empty_curated_index_does_not_fabricate_discoveries(self):
        self.assertEqual(self.discoveries["record_count"], 0)
        self.assertEqual(self.discoveries["records"], [])

    def test_pyramid_crosswalk_preserves_five_distinct_records(self):
        self.assertEqual(len(self.pyramids["records"]), 5)
        states = {x["artifact_state"] for x in self.pyramids["records"]}
        self.assertGreaterEqual(len(states), 4)

    def test_aurellion_contract_is_read_only_and_fails_closed(self):
        self.assertEqual(self.aurellion["access_mode"], "read_only")
        self.assertIn("create_record", self.aurellion["denied_operations"])
        self.assertIn("update_record", self.aurellion["denied_operations"])
        self.assertIn("fail closed", self.aurellion["failure_behavior"].lower())
        self.assertEqual(self.aurellion["status"], "ALLOWLISTED_READ_ONLY_NOT_CONNECTED")

    def test_expanded_sensitive_sources_are_manual_review_only(self):
        pages = {x["id"]: x for x in self.sources["monitored_pages"]}
        for source_id in ("nara-ufo-records", "nmai-official", "loc-indigenous",
                          "vatican-library", "sefaria-library",
                          "buddhist-digital-resource-center",
                          "society-psychical-research", "rhine-research-center"):
            self.assertIn(source_id, pages)
            self.assertEqual(pages[source_id]["fetch_mode"], "manual_review_only")
            self.assertFalse(pages[source_id]["enabled"])

if __name__ == "__main__":
    unittest.main()
