# Automated resume quality checks

The repository includes `scripts/check_resume.py`, a local, read-only checker for common resume quality signals.

## Install optional readers

```bash
python -m pip install python-docx pypdf
```

- `.txt` and `.md` are read using the Python standard library.
- `.docx` requires `python-docx`.
- `.pdf` requires `pypdf`.

## Run

```bash
python scripts/check_resume.py path/to/resume.docx
python scripts/check_resume.py path/to/resume.pdf --json report.json
python scripts/check_resume.py path/to/resume.txt --strict
```

## Checks performed

- File can be read and contains extractable text.
- Common resume sections are present (contact, summary/profile, skills, experience, education).
- Email and phone-like contact details are present.
- Common placeholder text such as `[Company]`, `TODO`, or `Lorem ipsum` is flagged.
- Excessive first-person wording is flagged as a style warning.
- Very short extracted content is flagged.
- Repeated section headings are noted as a possible structure issue.

The checker emits PASS/WARN/FAIL findings and an overall result. Warnings do not fail a normal run; use `--strict` to return a non-zero exit code when warnings are present.

## What it cannot verify

It cannot prove employment, dates, credentials, technical proficiency, ownership, metrics, or truthfulness. It does not know the target employer's ATS configuration and cannot promise ATS parsing or selection. Human review remains required.
