# Resume Refactoring Agent

**An evidence-first AI skill for resume audits, ATS-aware improvements, job-description tailoring, and LinkedIn alignment.**

Resume Refactoring Agent helps turn an existing resume into a clear, relevant, recruiter-friendly document without exaggerating experience or inventing achievements. It is designed to work across roles, with additional reference material for **Data Engineering** candidates.

> **Core principle:** Improve how real experience is presented. Never manufacture experience.

---

## What it does

| Capability | What the agent helps with |
|---|---|
| Resume audit | Reviews structure, clarity, relevance, chronology, and weak content |
| ATS-aware optimization | Improves headings, formatting, readability, and relevant keyword coverage |
| Job description tailoring | Maps job requirements to evidence in the candidate's resume |
| Experience refactoring | Rewrites vague responsibilities into specific, evidence-based bullets |
| Skills organization | Groups technical and professional skills into clear categories |
| LinkedIn alignment | Checks consistency between the resume and LinkedIn profile |
| Career positioning | Adjusts emphasis for a target role and seniority without inflating claims |
| Final quality review | Checks consistency, unsupported claims, links, and document readability |

## Operating modes

Choose the mode that matches the task:

1. **Resume Audit** — get a structured review and prioritized improvement plan.
2. **JD Tailoring** — tailor the resume to a specific job description.
3. **Experience Refactoring** — improve existing experience bullets while preserving their meaning.
4. **ATS Optimization** — improve document structure, readability, and keyword placement.
5. **LinkedIn Alignment** — align LinkedIn headline, About, Experience, and Skills with the resume.
6. **Career Positioning** — position experience for a target role or seniority level.

## How to use

### What you need

- Your latest resume in **PDF or DOCX** format.
- The target job description, if you want a tailored resume.
- Any verified achievements, project details, or corrections missing from the resume.

### Suggested prompts

**Audit my resume**
> Review my attached resume for a Senior Data Engineer role. Identify strengths, gaps, weak bullets, ATS readability issues, and the highest-priority improvements. Do not rewrite or assume facts that are not present.

**Tailor my resume to a job**
> Compare my resume with the attached job description. Build a requirement-to-evidence matrix, identify strong and partial matches, highlight missing evidence, and produce a tailored resume using only verified experience.

**Rewrite my experience**
> Refactor my experience section into concise, achievement-oriented bullets. Preserve the actual scope of my work. Ask me for missing metrics instead of making them up.

**Align my LinkedIn profile**
> Compare my resume with my LinkedIn content. Identify inconsistencies and recommend aligned wording for my headline, About, Experience, and Skills.

## Workflow

The agent follows a repeatable process:

1. **Intake** — understand the target role and review the supplied resume and job description.
2. **Fact extraction** — capture employers, titles, dates, projects, technologies, responsibilities, achievements, and qualifications.
3. **Diagnosis** — identify relevance, clarity, evidence, ATS readability, and content gaps.
4. **Requirement mapping** — compare the resume with the target job description when provided.
5. **Refactoring** — improve the summary, skills, experience, and project sections.
6. **Quality assurance** — check accuracy, consistency, formatting, and keyword use.
7. **Delivery** — provide the revised resume, findings, and unresolved questions.

## Data Engineering specialization

The repository includes a Data Engineering keyword reference to help evaluate relevant experience in areas such as:

- **Languages:** SQL, Python, PySpark
- **Processing:** Apache Spark, batch processing, streaming
- **Platforms:** Databricks, Azure, AWS
- **Lakehouse:** Delta Lake, medallion architecture, Auto Loader, Unity Catalog
- **Azure services:** Azure Data Factory, ADLS, Azure Cosmos DB
- **AWS services:** Amazon S3 and other AWS data services, where applicable
- **Integration:** Apache Kafka, CDC, schema evolution
- **Performance:** partitioning, broadcast joins, data skew, predicate pushdown
- **Delivery:** Git, Jenkins, Bitbucket, CI/CD
- **Governance:** access controls, data lineage, secrets management

These are **reference keywords, not automatic resume additions**. A technology should appear in a candidate's resume only when their actual experience supports it and it is relevant to the target role.

## Repository structure

```text
Resume-Refactoring-Agent/
├── SKILL.md
├── README.md
├── references/
│   ├── ats-guidelines.md
│   ├── resume-writing-guide.md
│   ├── data-engineering-keywords.md
│   └── achievement-bullet-guide.md
├── workflows/
│   ├── resume-audit.md
│   ├── jd-tailoring.md
│   └── linkedin-sync.md
└── templates/
    ├── data-engineer-resume.md
    └── resume-review-checklist.md
```

### Key files

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Main agent instructions, rules, modes, and workflow |
| [ATS guidelines](references/ats-guidelines.md) | ATS readability and document validation |
| [Resume writing guide](references/resume-writing-guide.md) | Summary, skills, bullets, projects, and structure |
| [Data Engineering keywords](references/data-engineering-keywords.md) | Technology and domain vocabulary |
| [Achievement bullet guide](references/achievement-bullet-guide.md) | Evidence prompts and bullet-writing formula |
| [Resume audit workflow](workflows/resume-audit.md) | Step-by-step resume review |
| [JD tailoring workflow](workflows/jd-tailoring.md) | Job requirement mapping and tailoring |
| [LinkedIn sync workflow](workflows/linkedin-sync.md) | Resume and LinkedIn consistency |
| [Data Engineer template](templates/data-engineer-resume.md) | Editable text-first resume outline |
| [Review checklist](templates/resume-review-checklist.md) | Final accuracy and quality checks |

## Using the skill in an AI assistant

This repository is a portable skill definition. To use it in an AI assistant or agent environment that supports custom skills:

1. Download or clone this repository.
2. Provide `SKILL.md` as the agent's primary instruction file.
3. Keep the `references/`, `workflows/`, and `templates/` folders available to the agent.
4. Upload your resume and, when relevant, the target job description.
5. Select the appropriate operating mode.

For an assistant that does not support loading skill folders, paste the contents of `SKILL.md` into its custom instructions and provide the reference files when needed.

## Accuracy and responsible use

The agent must follow these rules:

- Never invent employers, job titles, dates, responsibilities, technologies, certifications, education, project scope, metrics, or outcomes.
- Never turn exposure or learning into professional hands-on experience.
- Never convert team achievements into individual ownership without evidence.
- Ask the candidate to verify conflicting dates or unclear claims.
- Do not keyword-stuff or hide text for ATS manipulation.
- Do not claim a guaranteed ATS score, interview, or job offer.
- Keep personal contact information private unless the candidate chooses to include it.

## ATS note

Applicant tracking systems differ by vendor, employer configuration, and recruitment process. This project provides general resume readability and relevance guidance; it does not connect to or reproduce a specific employer's ATS. Any match assessment is an informed review, not a guaranteed system score.

## Output recommendations

When supported by the available tools, the agent should provide:

- An editable **DOCX** resume.
- A submission-ready **PDF**.
- A concise audit summary.
- A job-description match and gap matrix, when a JD is supplied.
- A list of facts that still need candidate confirmation.

Always review the generated files before submitting an application.

## Contributing

Suggestions, corrections, and improvements are welcome. Please keep contributions aligned with the project's evidence-first approach. Do not add claims that imply guaranteed ATS performance or encourage fabricated resume content.

## License

No license has been specified yet. Until a license is added, all rights are reserved by the repository owner; reuse and redistribution are not automatically granted.
