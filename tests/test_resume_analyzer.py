import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from resume_analyzer import jd_match, score_resume


SAMPLE = """Jordan Example
jordan@example.com
Professional Summary
Data Engineer with experience in SQL, Python, PySpark and Databricks.
Technical Skills
SQL, Python, PySpark, Databricks, Azure Data Factory
Professional Experience
- Developed batch data pipelines using PySpark and SQL for reporting.
- Optimized Databricks transformations for reliable daily processing.
Education
BSc Computer Science, 2020
"""


class ResumeAnalyzerTests(unittest.TestCase):
    def test_score_has_six_dimensions_and_bounded_total(self):
        result = score_resume(SAMPLE)
        self.assertEqual(set(result["dimensions"]), {
            "experience_relevance", "technical_skills", "achievement_quality",
            "jd_alignment", "structure", "readability"
        })
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)

    def test_jd_match_finds_present_and_absent_terms(self):
        result = jd_match(SAMPLE, "PySpark Databricks Kafka SQL")
        self.assertIn("pyspark", result["matched_terms"])
        self.assertIn("kafka", result["not_found_terms"])

    def test_score_flags_weak_bullet_openers(self):
        result = score_resume(SAMPLE + "\n- Worked on various tasks.")
        self.assertTrue(result["signals"]["weak_openers"])

    def test_no_jd_is_disclosed(self):
        self.assertIn("no JD", score_resume(SAMPLE)["interpretation"])


if __name__ == "__main__":
    unittest.main()
