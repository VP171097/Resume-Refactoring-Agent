import sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from resume_application import build_application_report, render_markdown, main

RESUME="""Jordan Example
jordan@example.com
Professional Summary
Data Engineer with SQL, Python, PySpark and Databricks experience.
Technical Skills
SQL, Python, PySpark, Databricks, Kafka
Professional Experience
- Developed PySpark pipelines for retail reporting.
- Responsible for successfully working on various data engineering improvements across distributed systems and multiple operational teams with stakeholders.
Jan 2020 - Present
Education
BSc Computer Science, 2019
"""
JD="Senior Data Engineer. Required: SQL, Python, PySpark, Databricks, Kafka, AWS, Airflow."
class ApplicationPipelineTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
  self.resume=self.root/"resume.txt"; self.resume.write_text(RESUME,encoding="utf-8")
  self.jd=self.root/"jd.txt"; self.jd.write_text(JD,encoding="utf-8")
  self.evidence=self.root/"evidence.txt"; self.evidence.write_text("Developed PySpark pipelines for retail reporting\n",encoding="utf-8")
 def tearDown(self): self.tmp.cleanup()
 def test_report_composes_all_modules(self):
  r=build_application_report(self.resume,self.jd,self.evidence)
  self.assertEqual(r["report_schema_version"],"1.0")
  for k in ("resume_score","job_description_match","achievement_review","evidence_ledger","readability_review","employment_timeline","decision"): self.assertIn(k,r)
  self.assertEqual(r["decision"]["status"],"REVIEW_REQUIRED")
 def test_evidence_never_auto_verifies_claim(self):
  r=build_application_report(self.resume,self.jd,self.evidence)
  self.assertTrue(all(c["review_status"]=="MANUAL_REVIEW_REQUIRED" for c in r["evidence_ledger"]["claims"]))
 def test_input_hashes_are_stable(self):
  a=build_application_report(self.resume,self.jd); b=build_application_report(self.resume,self.jd)
  self.assertEqual(a["inputs"],b["inputs"])
  self.assertNotEqual(a["inputs"]["resume"]["sha256"],a["inputs"]["job_description"]["sha256"])
 def test_markdown_includes_gaps_and_review(self):
  md=render_markdown(build_application_report(self.resume,self.jd))
  self.assertIn("Human review required",md); self.assertIn("aws",md.lower()); self.assertIn("not proof",md.lower())
 def test_cli_refuses_to_overwrite_input(self):
  with patch("sys.argv",["resume_application.py",str(self.resume),"--jd",str(self.jd),"--output",str(self.resume)]): self.assertEqual(main(),2)
 def test_cli_requires_jd(self):
  with patch("sys.argv",["resume_application.py",str(self.resume)]):
   with self.assertRaises(SystemExit) as e: main()
   self.assertEqual(e.exception.code,2)
if __name__=="__main__": unittest.main()
