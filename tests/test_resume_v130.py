import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from resume_evidence import build_ledger
from resume_readability import analyze_readability

class EvidenceLedgerTests(unittest.TestCase):
    def test_matches_are_suggestions_and_never_verified(self):
        result=build_ledger("- Built PySpark pipelines for retail reporting.", "Built PySpark pipelines for retail reporting\n")
        claim=result["claims"][0]
        self.assertGreater(claim["candidate_evidence"][0]["token_overlap_percent"],0)
        self.assertEqual(claim["review_status"],"MANUAL_REVIEW_REQUIRED")
        self.assertIn("does not verify",result["disclaimer"])
    def test_empty_notes_keep_claim_unverified(self):
        result=build_ledger("- Improved data quality checks.")
        self.assertEqual(result["claims"][0]["candidate_evidence"],[])
        self.assertEqual(result["claims"][0]["review_status"],"MANUAL_REVIEW_REQUIRED")
    def test_no_bullets_is_valid(self):
        self.assertEqual(build_ledger("Plain summary only")["claims_reviewed"],0)

class ReadabilityTests(unittest.TestCase):
    def test_flags_long_bullets_fillers_and_repetition(self):
        text=("- Responsible for successfully working on various data pipeline improvements "
              "across several important systems while coordinating multiple stakeholders and delivery teams across distributed business units and operational groups while supporting complex cross-functional delivery dependencies across multiple business-critical environments.\n")*3
        result=analyze_readability(text)
        self.assertEqual(len(result["long_bullets"]),3)
        self.assertIn("responsible for",result["filler_phrases"])
        self.assertTrue(result["repeated_terms_across_bullets"])
    def test_readability_does_not_rewrite_source(self):
        source="- Built reliable ETL pipelines."
        result=analyze_readability(source)
        self.assertEqual(result["summary"]["bullets"],1)
        self.assertNotIn("rewritten_text",result)

if __name__=="__main__":unittest.main()
