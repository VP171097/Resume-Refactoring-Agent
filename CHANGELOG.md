# Changelog

## Unreleased

### Added
- Public-facing README refresh with quick start, complete command reference, tool boundaries, privacy notes and feedback links.
- Reproducible demo walkthrough and cross-platform setup/verification guide.
- GitHub issue forms for bug reports, feature requests and user reviews, with privacy reminders.


## v2.0.0

Major release: unified job-application readiness pipeline.

### Added
- /application (/pack, /readiness) consolidates resume scoring, literal JD match/gaps, achievement prompts, evidence ledger, readability analysis, and employment chronology.
- scripts/resume_application.py supports TXT, MD, DOCX, and text-based PDF resume/JD inputs; optional TXT/MD evidence notes; Markdown and JSON output.
- Versioned report schema (1.0) and SHA-256 fingerprints for input traceability.
- Unit tests for report composition, evidence guardrails, stable fingerprints, Markdown output, required JD input, and overwrite protection.
- v2.0.0 upgrade guide and release notes.

### Changed
- Documents an end-to-end application readiness workflow while retaining all v1.x commands and aliases.
- Pipeline is read-only and produces a consolidated report; it does not rewrite resumes or submit applications.

### Guardrails
- Every evidence-ledger claim remains MANUAL_REVIEW_REQUIRED.
- Matching, scoring, chronology, readability, and evidence matching remain heuristic.
- Report status is REVIEW_REQUIRED, not an apply/reject recommendation or ATS prediction.
- Output paths cannot overwrite resume, JD, or evidence input.
- Proprietary copyright and all-rights-reserved license remain unchanged.

## v1.3.0

Evidence traceability and readability review upgrade.

### Added
- /evidence (/claim-audit) and scripts/resume_evidence.py for candidate evidence retrieval via lexical overlap.
- /readability (/clarity) and scripts/resume_readability.py for long bullets/sentences, filler phrases, and repeated terms.
- Unit tests, upgrade documentation, and release notes.

### Guardrails
- Evidence overlap is a retrieval hint only; claims remain MANUAL_REVIEW_REQUIRED.
- Tools do not verify truth, authorship, ownership, proficiency, or impact.
- Readability checks are heuristic and never rewrite source content.
- New utilities accept TXT and MD; existing analyzer/checker formats are unchanged.
- Existing commands and proprietary copyright/license are preserved.

## v1.2.0

Chronology, privacy, and quality-check reliability upgrade.

### Added
- /timeline (/chronology) and scripts/resume_timeline.py for employment date extraction and chronology review.
- /privacy (/redact) and scripts/resume_privacy.py for partial redaction into a separate output.
- Unit tests for date extraction, reversed ranges, overlap warnings, and redaction behavior.

### Fixed
- Corrected over-escaped regular expressions in scripts/check_resume.py.

### Guardrails
- Timeline overlap is a review prompt, not an automatic error.
- Redaction is partial, not guaranteed anonymization, and never overwrites source.
- Existing commands and proprietary copyright/license are preserved.

## v1.1.0

Intelligence upgrade: /score, /match, /gaps, /achievements; analyzer, tests, CI, and documentation.
Scores are heuristic content-quality indicators, not ATS scores or hiring predictions.

## v1.0.0

Initial command-driven release. See the v1.0.0 release notes.
