# v1.1.0 Intelligence Upgrade

## Commands added

- \`/score\`: transparent six-dimension resume content score.
- \`/match\`: literal JD term coverage and matched/not-found terms.
- \`/gaps\`: gap prompts from the supplied JD; investigate before adding terms.
- \`/achievements\`: prompts and safe templates to turn vague duties into evidence-based bullets.

## Scoring model

| Dimension | Weight |
|---|---:|
| Experience relevance and evidence | 25 |
| Technical skills visibility | 20 |
| Achievement quality | 20 |
| JD alignment | 15 |
| Structure | 10 |
| Readability | 10 |
| **Total** | **100** |

The score is a heuristic content-quality indicator. If no JD is supplied, the JD-alignment dimension uses a neutral placeholder and is explicitly not a match score. Never present the total as an ATS score, hiring probability, or proof of competence.

## Run locally

\`\`\`bash
python scripts/resume_analyzer.py resume.docx --mode score
python scripts/resume_analyzer.py resume.pdf --mode match --jd job-description.txt
python scripts/resume_analyzer.py resume.txt --mode gaps --jd job-description.txt --json gaps.json
python scripts/resume_analyzer.py resume.txt --mode achievements
python -m unittest discover -s tests -v
\`\`\`

DOCX requires \`python-docx\`; PDF requires \`pypdf\`.

## Interpretation guardrails

- A literal keyword match is not proof of skill.
- A term not found may be represented by a synonym; manually review it.
- Add a keyword only when the candidate confirms real experience.
- Achievement prompts are questions/templates, not permission to invent impact or metrics.
- Scoring varies by resume format, target role, and available evidence; human review is required.
