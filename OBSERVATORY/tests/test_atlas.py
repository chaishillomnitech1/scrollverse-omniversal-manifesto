import unittest
from pathlib import Path

ATLAS = Path(__file__).resolve().parents[1] / "atlas" / "index.html"

class AtlasContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = ATLAS.read_text(encoding="utf-8")

    def test_six_domains_are_declared(self):
        for key in (
            "ancient_civilizations", "religious_developments",
            "uap_disclosure", "unexplained_phenomena",
            "cosmic_discoveries", "consciousness_intelligence",
        ):
            self.assertIn(key, self.html)

    def test_live_review_branch_is_the_data_source(self):
        self.assertIn('REVIEW_BRANCH="automation/observatory-daily-ingest"', self.html)
        self.assertIn("contents/OBSERVATORY/ingest/daily", self.html)

    def test_source_leads_are_not_presented_as_verified_findings(self):
        self.assertIn("not verified discoveries", self.html)
        self.assertIn("SOURCE LOCATED", self.html)
        self.assertIn("UNREVIEWED", self.html)
        self.assertIn("NOT ASSESSED", self.html)

    def test_no_stale_or_sample_fallback(self):
        self.assertIn("No sample or stale data has been substituted", self.html)

    def test_original_source_links_are_https_only(self):
        self.assertIn('return u.protocol==="https:"?u.href:null', self.html)

    def test_accessible_controls_and_diagnostics_exist(self):
        for element_id in ("search", "domain-filter", "source-filter", "year-filter",
                           "lead-list", "page-monitor-list", "feed-diagnostic-list"):
            self.assertIn('id="'+element_id+'"', self.html)

if __name__ == "__main__":
    unittest.main()
