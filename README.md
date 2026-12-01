# Resume Refactoring Agent

**An evidence-first AI resume assistant for job seekers across roles and industries.**

Resume Refactoring Agent helps turn real career experience into a clearer, role-targeted resume. It combines a command-driven AI skill with local Python utilities for resume checks and a consolidated job-application readiness report.

> **Guiding principle:** Present real experience more effectively. Never invent skills, employers, dates, metrics, responsibilities, ownership, or achievements.

[Try the demo](docs/demo.md) · [Get started](docs/getting-started.md) · [Report a bug](https://github.com/VP171097/Resume-Refactoring-Agent/issues/new?template=bug_report.yml) · [Share feedback](https://github.com/VP171097/Resume-Refactoring-Agent/issues/new?template=review_feedback.yml)

## What it does

- Reviews resume structure, clarity, evidence and ATS readability.
- Tailors content to a supplied job description and highlights literal keyword coverage.
- Prompts candidates to verify missing skills and strengthen achievement evidence.
- Checks employment chronology and readability signals.
- Produces a consolidated application-readiness report in Markdown or JSON.
- Keeps human verification central: results are heuristic signals, not hiring decisions.

## See it in action

The [step-by-step demo](docs/demo.md) uses fictional sample data included in this repository. It shows the local Python workflow from resume and job description inputs to a consolidated report.

```bash
python scripts/resume_application.py examples/sample-resume.txt \
  --jd examples/sample-job-description.txt \
  --format markdown --output /tmp/application-report.md
```

The report combines resume scoring, literal job-description matching, evidence prompts, readability review, chronology signals and a human-review checklist. Its status is always `REVIEW_REQUIRED`.

## Quick start

### 1. Get the project

```bash
git clone https://github.com/VP171097/Resume-Refactoring-Agent.git
cd Resume-Refactoring-Agent
```

### 2. Set up Python

Python 3.10+ is recommended; CI currently tests on Python 3.12. The core scripts use the Python standard library. Install optional packages only when you need DOCX or PDF extraction:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
# Optional: DOCX and text-based PDF support
python -m pip install python-docx pypdf
```

### 3. Run the checks

```bash
python -m unittest discover -s tests -v
python scripts/check_resume.py examples/sample-resume.txt
python scripts/resume_analyzer.py examples/sample-resume.txt --mode score
python scripts/resume_application.py examples/sample-resume.txt \
  --jd examples/sample-job-description.txt \
  --format json --output /tmp/application-report.json
```

See [Getting Started and setup verification](docs/getting-started.md) for Windows/macOS/Linux notes, supported formats, optional dependencies and troubleshooting.

## Use the AI skill

The slash commands below are prompts for an AI assistant that has this skill loaded; they are **not shell commands**. Upload or provide your resume and, where needed, the job description.

| Command | Alias | Purpose |
|---|---|---|
| `/help` | `/commands`, `/menu` | Show all commands and usage |
| `/audit` | `/review` | Review strengths, issues, evidence and ATS readability |
| `/tailor` | `/jd` | Tailor resume to a job description |
| `/rewrite` | `/experience`, `/bullets` | Rewrite selected content without changing facts |
| `/ats` | `/optimize` | Improve structure and natural keyword placement |
| `/quality` | `/automated-check`, `/lint` | Run or perform structured quality checks |
| `/score` | `/resume-score` | Heuristic content-quality score |
| `/match` | `/jd-match` | Literal job-description term overlap |
| `/gaps` | `/missing-keywords` | Terms not found, for candidate investigation |
| `/achievements` | `/achievement-builder` | Evidence prompts and safe bullet templates |
| `/timeline` | `/chronology` | Employment date-range review |
| `/privacy` | `/redact` | Partial redaction into a separate copy |
| `/evidence` | `/claim-audit` | Claim-to-evidence review ledger |
| `/readability` | `/clarity` | Long bullets, filler and repeated-term flags |
| `/application` | `/pack`, `/readiness` | Consolidated resume + JD readiness report |
| `/linkedin` | `/sync` | Align LinkedIn content with the resume |
| `/position` | `/career` | Position experience for role/domain/seniority |
| `/summary` | `/profile` | Improve professional summary |
| `/skills` | `/keywords` | Organize skills and map to evidence |
| `/final` | `/qa`, `/check` | Final accuracy and submission checks |
| `/coverletter` | `/cover` | Draft a role-specific cover letter |
| `/all` | `/complete` | Run the full improvement workflow |

Commands are case-insensitive; a leading slash is optional. The complete skill specification is in [SKILL.md](SKILL.md).

## Local Python tools

| Script | What it does |
|---|---|
| `scripts/check_resume.py` | File-level quality checks; TXT, MD, DOCX, text-based PDF |
| `scripts/resume_analyzer.py` | Score, JD match/gaps and achievement prompts |
| `scripts/resume_timeline.py` | Employment chronology review; TXT/MD |
| `scripts/resume_privacy.py` | Partial redaction into a separate file; TXT/MD |
| `scripts/resume_evidence.py` | Claim/evidence review ledger; TXT/MD |
| `scripts/resume_readability.py` | Readability signals; TXT/MD |
| `scripts/resume_application.py` | Consolidated Markdown/JSON report |

Examples:

```bash
# Score and compare
python scripts/resume_analyzer.py resume.docx --mode score
python scripts/resume_analyzer.py resume.pdf --mode match --jd job-description.txt

# Review evidence and clarity
python scripts/resume_evidence.py resume.txt --evidence evidence-notes.txt --json evidence.json
python scripts/resume_readability.py resume.txt --json readability.json

# Build the complete report
python scripts/resume_application.py resume.docx --jd job-description.pdf \
  --evidence evidence-notes.md --format json --output application-report.json
```

DOCX extraction requires `python-docx`; PDF extraction requires `pypdf`. PDF support is for text-based PDFs, not OCR of scanned documents. The privacy utility performs partial redaction only; it does not guarantee anonymization.

## Sample files

- [Fictional sample resume](examples/sample-resume.txt)
- [Fictional sample job description](examples/sample-job-description.txt)
- [Sample command input](examples/sample-input.md)
- [Illustrative audit output](examples/sample-output.md)

All sample identities and career details are fictional. Do not upload or commit real resumes, contact details or private evidence notes.

## Testing and CI

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs unit tests and sample smoke checks on Python 3.12. See the [Resume intelligence workflow](.github/workflows/resume-intelligence.yml) and [Resume quality workflow](.github/workflows/resume-quality.yml).

## Feedback and reviews

Trying it with a fictional or redacted resume? Please share:
- Your broad job family and seniority level (no personal details needed).
- Which command or script you tried.
- What worked, what was confusing, and what was inaccurate.
- Your most useful improvement idea.

Use [Bug report](https://github.com/VP171097/Resume-Refactoring-Agent/issues/new?template=bug_report.yml), [Feature request](https://github.com/VP171097/Resume-Refactoring-Agent/issues/new?template=feature_request.yml), or [Review feedback](https://github.com/VP171097/Resume-Refactoring-Agent/issues/new?template=review_feedback.yml). Never post an unredacted resume or personal contact information in a public issue.

## Scope and limitations

This project is designed to be useful across job families, but it does not yet contain a validated specialist rubric for every occupation. Domain-specific terminology and evaluation criteria may need human review.

- Scores are heuristic content-quality indicators, not ATS scores or hiring probabilities.
- Keyword matching is literal; synonyms may be missed and matches do not prove proficiency.
- Evidence matching is a retrieval hint only; claims remain `MANUAL_REVIEW_REQUIRED`.
- Chronology overlaps and readability flags are prompts for review, not proof of an error.
- The application report status is `REVIEW_REQUIRED`; it is not an apply/reject recommendation.
- The tools do not verify employment, qualifications, skills, authorship or outcomes, and do not submit applications.

## Project version

Current version: **v2.0.0**. See [CHANGELOG.md](CHANGELOG.md) and [v2.0.0 upgrade notes](docs/v2.0.0-upgrade.md).

## Copyright and permitted use

Copyright © 2026 Vivek Pandey, All Rights Reserved. This repository is proprietary. No open-source license or redistribution rights are granted. Review [LICENSE](LICENSE) and [COPYRIGHT.md](COPYRIGHT.md) for the applicable terms. Do not assume that public repository visibility grants permission to copy, modify, redistribute or commercially exploit the contents.
