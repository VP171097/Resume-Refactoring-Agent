# Changelog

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
