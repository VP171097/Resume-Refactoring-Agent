# Demo: from resume + job description to readiness report

This walkthrough uses only the fictional files committed in `examples/`. It is reproducible from the repository root and does not require third-party Python packages for TXT inputs.

## 1. Inspect the inputs

- Resume: [`examples/sample-resume.txt`](../examples/sample-resume.txt)
- Job description: [`examples/sample-job-description.txt`](../examples/sample-job-description.txt)

The sample candidate is fictional. The sample JD asks for SQL, Python, PySpark, Databricks, Kafka, AWS and Airflow.

## 2. Run individual checks

```bash
python scripts/check_resume.py examples/sample-resume.txt
python scripts/resume_analyzer.py examples/sample-resume.txt --mode score
python scripts/resume_analyzer.py examples/sample-resume.txt --mode match --jd examples/sample-job-description.txt
python scripts/resume_evidence.py examples/sample-resume.txt
python scripts/resume_readability.py examples/sample-resume.txt
python scripts/resume_timeline.py examples/sample-resume.txt
```

Each utility prints heuristic findings. Review the messages rather than treating them as definitive assessments.

## 3. Build a consolidated report

```bash
python scripts/resume_application.py examples/sample-resume.txt \
  --jd examples/sample-job-description.txt \
  --format markdown \
  --output /tmp/application-report.md
```

To produce JSON instead:

```bash
python scripts/resume_application.py examples/sample-resume.txt \
  --jd examples/sample-job-description.txt \
  --format json \
  --output /tmp/application-report.json
```

The output is saved to the requested path and also printed to the terminal. Open `/tmp/application-report.md` (or the JSON file) to inspect it.

## 4. What to look for

The report contains:
1. Resume content score with six heuristic dimensions.
2. Literal JD term coverage, terms found and terms not found.
3. Achievement prompts for claims that may need stronger evidence.
4. Claim-to-evidence review ledger.
5. Readability signals such as long bullets and repeated terms.
6. Extracted employment date ranges and chronology findings.
7. Required human checks, limitations and input SHA-256 fingerprints.

The report status is always `REVIEW_REQUIRED`. A term not found may be expressed as a synonym or may not apply to the candidate. Do not add it unless the candidate confirms genuine experience. Evidence-note similarity is not proof; each claim remains `MANUAL_REVIEW_REQUIRED`.

## 5. Verify the installation

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs the same test suite plus sample-file smoke checks on Python 3.12. See [Getting Started](getting-started.md) for environment setup and troubleshooting.
