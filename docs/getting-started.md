# Getting started and setup verification

## Requirements

- Python 3.10 or newer is recommended.
- The CI workflow currently runs Python 3.12.
- Core TXT/MD analysis and the test suite use the Python standard library.
- Optional DOCX extraction: `python-docx`.
- Optional text-based PDF extraction: `pypdf`.

Scanned/image-only PDFs are not OCR-processed by these scripts.

## Clone the repository

```bash
git clone https://github.com/VP171097/Resume-Refactoring-Agent.git
cd Resume-Refactoring-Agent
```

## Create an isolated environment

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell blocks activation, use the Python executable directly: `.venv\Scripts\python.exe`.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## Optional file-format dependencies

Install only what you need:

```bash
python -m pip install python-docx  # DOCX
python -m pip install pypdf        # text-based PDF
```

No third-party package is required to run TXT/MD sample checks or the unit tests. The project intentionally does not require a dependency installation for its standard-library test suite.

## Verify setup

Run these commands from the repository root:

```bash
python --version
python -m unittest discover -s tests -v
python scripts/check_resume.py examples/sample-resume.txt
python scripts/resume_analyzer.py examples/sample-resume.txt --mode score
python scripts/resume_application.py examples/sample-resume.txt --jd examples/sample-job-description.txt --format json --output application-report.json
```

The application report should contain `"report_schema_version": "1.0"` and `"status": "REVIEW_REQUIRED"` under `decision`. The generated file may contain sensitive resume-derived information; do not commit it. Remove it after inspection if it is no longer needed.

## Common issues

- **`python` not found:** install Python and ensure it is on PATH; on Windows, try `py`.
- **DOCX import error:** run `python -m pip install python-docx` in the active environment.
- **PDF import error:** run `python -m pip install pypdf`. The input must contain extractable text.
- **Permission error while writing output:** choose a writable output path such as `/tmp/application-report.md` (macOS/Linux) or a folder under your user profile (Windows).
- **Unexpected findings:** scripts use heuristics. Inspect the source text and confirm every item manually.

## What setup does not do

The local Python scripts are separate from the AI skill command interface. Commands such as `/audit`, `/tailor` and `/application` are prompts for an AI assistant with `SKILL.md` loaded; they are not terminal commands. Local scripts perform the documented file checks and reports only.
