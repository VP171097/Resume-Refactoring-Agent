# Resume Refactoring Agent

**A command-driven AI skill for resume audits, ATS-aware improvements, job-description tailoring, and LinkedIn alignment.**

Choose an operation by entering a short command. The agent works from your supplied resume and supporting information without inventing experience, skills, metrics, or achievements.

> **Core principle:** Improve how real experience is presented. Never manufacture experience.

## Quick start

1. Upload your latest resume (PDF or DOCX).
2. Enter a command, for example **/audit**.
3. Add a target role or instructions after the command.
4. For job tailoring, also provide the job description.

Examples:
- **/audit** Senior Data Engineer
- **/tailor** Data Engineer — use the attached job description
- **/rewrite** Experience section — concise, impact-focused bullets
- **/quality** Check the attached resume file
- **/ats** Keep it to two pages and use a single-column layout
- **/linkedin** Align my headline and About with my resume
- **/final** Check this resume before I apply

Enter **/help** to see all commands.

## Command reference

| Command | Aliases | What it does | Main input |
|---|---|---|---|
| /help | /commands, /menu | Displays commands and usage | None |
| /audit | /review | Reviews strengths, weaknesses, missing evidence, and ATS readability | Resume |
| /tailor | /jd, /match | Tailors resume to a job and creates a match/gap matrix | Resume + job description |
| /rewrite | /experience, /bullets | Rewrites selected sections and bullets | Resume or selected text |
| /ats | /optimize | Improves ATS structure, readability, and keyword placement | Resume |
| /quality | /automated-check, /lint | Runs automated file checks where execution is available | Resume file |
| /score | /resume-score | Scores resume content across six dimensions | Resume |
| /match | /jd-match | Measures literal JD term coverage | Resume + JD |
| /gaps | /missing-keywords | Finds JD terms not present for verification | Resume + JD |
| /achievements | /achievement-builder | Builds evidence prompts and safe bullet templates | Resume |
| /timeline | /chronology | Extracts employment date ranges and flags chronology for review | TXT/MD resume |
| /privacy | /redact | Redacts email, phone-like numbers, and URLs in a separate copy | TXT/MD resume |
| /evidence | /claim-audit | Builds a claim-to-evidence review ledger | TXT/MD resume; evidence notes optional |
| /readability | /clarity | Flags long bullets, filler phrases, and repeated terms | TXT/MD resume |
| /application | /pack, /readiness | Builds one consolidated job-application readiness report | Resume + JD; evidence notes optional |
| /linkedin | /sync | Aligns resume with LinkedIn profile content | Resume + LinkedIn content |
| /position | /career | Positions experience for a target role or seniority | Resume + target role |
| /summary | /profile | Creates or improves the professional summary | Resume + target role |
| /skills | /keywords | Organizes skills and maps keywords to evidence | Resume |
| /final | /qa, /check | Runs final accuracy and submission-readiness checks | Revised resume |
| /coverletter | /cover | Drafts a role-specific cover letter | Resume + job description |
| /all | /complete | Runs the complete improvement workflow | Resume; JD/profile optional |

Commands are case-insensitive. A leading slash is optional.

## Example inputs and outputs

The `examples/` directory contains a fictional sample resume, a sample command input, and an illustrative audit output. These demonstrate the expected level of detail and evidence-based rewriting. All sample identities and career details are fictional.

- [Sample resume input](examples/sample-input.md)
- [Sample resume file for checker](examples/sample-resume.txt)
- [Illustrative audit output](examples/sample-output.md)

## Automated resume quality checks

A local read-only checker is included:

```bash
python -m pip install python-docx pypdf
python scripts/check_resume.py path/to/resume.docx
python scripts/check_resume.py path/to/resume.pdf --json report.json
python scripts/check_resume.py path/to/resume.txt --strict
```

Supported formats: TXT, MD, DOCX, and text-based PDF. The script checks extractable text, common section labels, email/phone-like patterns, common placeholders, first-person wording, and repeated headings. It reports PASS/WARN/FAIL and can write JSON.

A GitHub Actions workflow runs the checker against the sample resume on relevant pushes and pull requests.

- [Automated checks guide](docs/automated-quality-checks.md)
- [Quality checker source](scripts/check_resume.py)
- [GitHub Actions workflow](.github/workflows/resume-quality.yml)

**Limitations:** Checks are heuristic. They cannot validate the truth of claims, inspect every visual layout defect, reproduce a specific employer's ATS, or guarantee ATS parsing or hiring outcomes. Human review is required.

## DOCX and PDF generation

The document guide explains how to generate an editable DOCX using `python-docx` and a PDF using ReportLab Platypus, with code examples and a final validation checklist.

- [DOCX/PDF generation guide](docs/docx-pdf-generation.md)

Recommended delivery: create and review the DOCX first, export or generate the PDF from the same approved content, compare the extracted text, then run `/quality` and `/final`.

## v1.1.0 intelligence upgrade

New commands extend the agent to evidence-aware analysis:

| Command | Purpose | Required input |
|---|---|---|
| /score | Transparent six-dimension content-quality score out of 100 | Resume |
| /match | Literal JD term coverage with matched/not-found terms | Resume + JD |
| /gaps | Investigate missing or weakly visible JD terms | Resume + JD |
| /achievements | Evidence-gathering prompts and safe bullet templates | Resume |

Run the analyzer locally:

```bash
python scripts/resume_analyzer.py resume.docx --mode score
python scripts/resume_analyzer.py resume.pdf --mode match --jd job-description.txt
python scripts/resume_analyzer.py resume.txt --mode gaps --jd job-description.txt --json gaps.json
python scripts/resume_analyzer.py resume.txt --mode achievements
python -m unittest discover -s tests -v
```

The scoring dimensions are experience relevance (25), technical skills (20), achievement quality (20), JD alignment (15), structure (10), and readability (10).

**Important:** These are heuristic indicators, not ATS scores, hiring probabilities, or verification of competence. A keyword hit is not proof of skill; a missing term may be expressed by a synonym. Candidate confirmation is required before adding any skill, metric, or achievement.

## v1.2.0 chronology and privacy utilities

Check employment dates and potential overlaps:

```bash
python scripts/resume_timeline.py resume.txt
python scripts/resume_timeline.py resume.md --json timeline.json
```

Create a separate redacted copy before sharing:

```bash
python scripts/resume_privacy.py resume.txt --output resume-redacted.txt
```

These new utilities accept TXT and MD. Timeline overlaps are review prompts, not proof of an error. Redaction covers email-like addresses, phone-like numbers, and URLs only; it is not guaranteed anonymization and does not overwrite the source. Review the output before sharing. The v1.2.0 upgrade also fixes over-escaped quality-checker patterns.

See [v1.2.0 upgrade notes](docs/v1.2.0-upgrade.md).


## v1.3.0 evidence and readability upgrade

Build a claim review ledger, optionally using a plain-text evidence-notes file (one note per line):

```bash
python scripts/resume_evidence.py resume.txt --evidence evidence-notes.txt --json evidence-ledger.json
```

Review clarity signals without changing the source:

```bash
python scripts/resume_readability.py resume.txt --json readability.json
```

The evidence tool uses token overlap only to suggest candidate notes; every claim remains marked `MANUAL_REVIEW_REQUIRED`. It cannot prove authorship, ownership, skill, or impact. The readability tool flags long bullets/sentences, filler phrases, and repeated terms using approximate heuristics. Both utilities accept TXT and MD and never rewrite the resume. See [v1.3.0 upgrade notes](docs/v1.3.0-upgrade.md).

## v2.0.0 unified application readiness

Use the new command to consolidate the existing analysis tools into one report:

    python scripts/resume_application.py resume.docx --jd job-description.pdf --format markdown --output application-report.md
    python scripts/resume_application.py resume.pdf --jd job-description.txt --evidence evidence-notes.md --format json --output application-report.json

The pipeline combines scoring, literal JD match/gaps, achievement prompts, evidence review, readability and chronology. JSON reports include schema version 1.0 and SHA-256 fingerprints of the input files. The pipeline is read-only; all findings are heuristic and the report status remains REVIEW_REQUIRED. See [v2.0.0 upgrade notes](docs/v2.0.0-upgrade.md).

## Workflow

1. **Intake** — identify the command, target role, and supplied files.
2. **Fact extraction** — capture employers, titles, dates, projects, technologies, responsibilities, achievements, and qualifications.
3. **Diagnosis** — identify relevance, clarity, evidence, ATS readability, and content gaps.
4. **Execution** — perform the selected operation.
5. **Quality assurance** — check accuracy, consistency, formatting, and keyword use.
6. **Delivery** — provide the requested result and unresolved questions.

## Data Engineering specialization

The repository includes a Data Engineering keyword reference for experience involving SQL, Python, PySpark, Apache Spark, Databricks, Delta Lake, Lakehouse, Azure Data Factory, ADLS, AWS S3, Kafka, streaming, CDC, orchestration, medallion architecture, performance tuning, CI/CD, and governance.

These are reference keywords, not automatic resume additions. A technology should appear only when the candidate's actual experience supports it and it is relevant to the target role.

## Repository structure

    Resume-Refactoring-Agent/
    ├── SKILL.md
    ├── README.md
    ├── VERSION
    ├── CHANGELOG.md
    ├── scripts/resume_analyzer.py
    ├── tests/
    ├── docs/intelligence-upgrade.md
    ├── examples/
    ├── docs/
    ├── scripts/
    ├── .github/workflows/
    ├── references/
    ├── workflows/
    └── templates/

## Accuracy and responsible use

- Never invent employers, job titles, dates, responsibilities, technologies, certifications, education, project scope, metrics, or outcomes.
- Never turn exposure or learning into professional hands-on experience.
- Never convert team achievements into individual ownership without evidence.
- Ask the candidate to verify conflicting dates or unclear claims.
- Do not keyword-stuff or hide text for ATS manipulation.
- Do not claim a guaranteed ATS score, interview, or job offer.
- Keep personal contact information private unless the candidate chooses to include it.

## Version

Current repository version: **v2.0.0**. See [CHANGELOG.md](CHANGELOG.md).

## License

This repository uses a **proprietary, all-rights-reserved notice**. No permission is granted to copy, modify, redistribute, or commercially exploit its contents without prior written permission, subject to applicable law and GitHub's platform terms. See [LICENSE](LICENSE) and [COPYRIGHT.md](COPYRIGHT.md). This is not an open-source license.
