# Changelog

## v1.2.0

Chronology, privacy, and quality-check reliability upgrade.

### Added
- `/timeline` (`/chronology`) and `scripts/resume_timeline.py` for employment date extraction and chronology review.
- `/privacy` (`/redact`) and `scripts/resume_privacy.py` for partial redaction of email addresses, phone-like numbers, and URLs into a separate output.
- Unit tests for date extraction, reversed ranges, overlap warnings, and redaction behavior.
- v1.2.0 upgrade documentation and release notes.

### Fixed
- Corrected over-escaped regular expressions in `scripts/check_resume.py` so bullet, weak-opener, action-starter, numeric-claim, and date-format checks can detect their intended patterns.

### Guardrails
- Timeline overlap is a review prompt, not an automatic error.
- Redaction is partial and is not guaranteed anonymization; source files are never overwritten.
- New utilities accept TXT and MD; existing analyzer/checker formats are unchanged.
- Existing commands, aliases, and proprietary copyright/license are preserved.

## v1.1.0

Intelligence upgrade.

### Added
- `/score` with a transparent six-dimension, 100-point heuristic framework.
- `/match` for literal job-description term coverage.
- `/gaps` for missing JD term investigation prompts.
- `/achievements` for evidence-gathering prompts and safe bullet templates.
- Local `scripts/resume_analyzer.py` supporting TXT, MD, DOCX, and text-based PDF.
- Unit tests for scoring, matching, weak bullet detection, and no-JD disclosure.
- Dedicated GitHub Actions workflow for tests and sample analysis.
- Documentation for scoring and responsible interpretation.

### Guardrails
- A keyword hit is not proof of proficiency.
- A missing term may be represented by a synonym.
- No unsupported metrics, skills, or achievements are generated.
- Scores are content-quality heuristics, not ATS scores or hiring predictions.

## v1.0.0

Initial command-driven release. See the v1.0.0 release notes.
