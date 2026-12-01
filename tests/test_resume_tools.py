import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from resume_timeline import analyze_timeline
from resume_privacy import redact
import check_resume
import contextlib, io, tempfile
from check_resume import main as checker_main

class TimelineTests(unittest.TestCase):
    def test_extracts_month_and_numeric_ranges(self):
        result=analyze_timeline("Experience\nJan 2020 - Feb 2022\n03/2022 - Present")
        self.assertEqual(len(result["ranges"]),2)
    def test_flags_reversed_dates(self):
        result=analyze_timeline("Experience\nJan 2024 - Feb 2022")
        self.assertTrue(any("earlier" in x["issue"] for x in result["findings"]))
    def test_overlap_is_review_not_error(self):
        result=analyze_timeline("Jan 2020 - Present\nJun 2021 - Dec 2022")
        self.assertTrue(any(x["level"]=="REVIEW" for x in result["findings"]))

class PrivacyTests(unittest.TestCase):
    def test_redacts_email_phone_and_url(self):
        text,counts=redact("mail a@example.com call +1 202-555-0199 https://example.com")
        self.assertNotIn("a@example.com",text)
        self.assertNotIn("202-555-0199",text)
        self.assertEqual(counts["EMAIL"],1)
        self.assertEqual(counts["URL"],1)
    def test_does_not_change_unmatched_text(self):
        self.assertEqual(redact("Databricks and PySpark")[0],"Databricks and PySpark")

class CheckerRegressionTests(unittest.TestCase):
    def test_detects_weak_duplicate_bullets_and_metrics(self):
        sample = ("Contact\\nEmail: test@example.com\\nSummary\\n" + "x " * 260 + "\\nSkills\\nSQL\\nExperience\\n" + "- Worked on pipeline for 20% improvement\\n" + "- Worked on pipeline for 20% improvement\\nEducation\\nBSc\\n")
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"resume.txt"; path.write_text(sample,encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                from unittest.mock import patch
                with patch("sys.argv",["check_resume.py",str(path)]):
                    self.assertEqual(check_resume.main(),0)
            # Run once more and inspect the emitted JSON for the regression checks.
            output=io.StringIO()
            with contextlib.redirect_stdout(output):
                with patch("sys.argv",["check_resume.py",str(path)]): check_resume.main()
            import json
            checks={item["check"]:item for item in json.loads(output.getvalue())["checks"]}
            self.assertEqual(checks["duplicate_bullets"]["level"],"WARN")
            self.assertEqual(checks["weak_bullet_openers"]["level"],"WARN")
            self.assertEqual(checks["numeric_claim_review"]["level"],"WARN")

if __name__=="__main__": unittest.main()
