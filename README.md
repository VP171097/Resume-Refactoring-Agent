# Resume Refactoring Agent

**A command-driven AI skill for resume audits, ATS-aware improvements, job-description tailoring, and LinkedIn alignment.**

Choose an operation by entering a short command. The agent executes that operation against your supplied resume and supporting information—without inventing experience, skills, metrics, or achievements.

> **Core principle:** Improve how real experience is presented. Never manufacture experience.

## Quick start

1. Upload your latest resume (PDF or DOCX).
2. Enter a command, for example **/audit**.
3. Add a target role or instructions after the command.
4. For job tailoring, also provide the job description.

Examples:

- **/audit** Senior Data Engineer
- **/tailor** Data Engineer — use the attached job description
- **/rewrite** Experience section — make bullets concise and impact-focused
- **/ats** Keep it to two pages and use a single-column layout
- **/linkedin** Align my headline and About with my resume
- **/final** Check this resume before I apply

Enter **/help** at any time to see all commands.

## Command reference

| Command | Aliases | What it does | Main input |
|---|---|---|---|
| /help | /commands, /menu | Displays commands and usage | None |
| /audit | /review | Reviews strengths, weaknesses, missing evidence, and ATS readability | Resume |
| /tailor | /jd, /match | Tailors resume to a job and creates a match/gap matrix | Resume + job description |
| /rewrite | /experience, /bullets | Rewrites selected sections and bullets | Resume or selected text |
| /ats | /optimize | Improves ATS structure, readability, and keyword placement | Resume |
| /linkedin | /sync | Aligns resume with LinkedIn profile content | Resume + LinkedIn content |
| /position | /career | Positions experience for a target role or seniority | Resume + target role |
| /summary | /profile | Creates or improves the professional summary | Resume + target role |
| /skills | /keywords | Organizes skills and maps keywords to evidence | Resume |
| /final | /qa, /check | Runs final accuracy and submission-readiness checks | Revised resume |
| /coverletter | /cover | Drafts a role-specific cover letter | Resume + job description |
| /all | /complete | Runs the complete improvement workflow | Resume; JD/profile optional |

Commands are case-insensitive. A leading slash is optional: /audit and audit are equivalent.

## Command examples

### Audit a resume
**/audit Senior Data Engineer**

Returns a structured diagnosis, strengths, critical issues, weak bullets, missing evidence, ATS-readability risks, and a prioritized action plan.

### Tailor to a job description
**/tailor Data Engineer — prioritize Databricks, PySpark, SQL, and AWS**

Provide the job description along with your resume. Each requirement is mapped to evidence as **strong**, **partial**, or **not evidenced**, followed by a tailored version.

### Rewrite experience
**/rewrite Experience section — concise, outcome-oriented bullets**

Rewrites selected content while preserving factual meaning. Missing metrics are requested, never guessed.

### Optimize ATS readability
**/ats Use a clean single-column layout and keep it to two pages**

Improves headings, layout, keyword relevance, and text readability. It does not promise a particular ATS score or interview outcome.

### Align LinkedIn
**/linkedin Align my headline, About, Experience, and Skills with this resume**

Checks dates, titles, projects, skills, and claims for consistency while adapting the writing style to LinkedIn.

### Final checks
**/final Check factual accuracy, dates, links, and ATS readability**

Checks the revised resume before submission.

### Complete workflow
**/all target role: Senior Data Engineer**

Runs audit, job matching when a JD is provided, resume refactoring, optional LinkedIn alignment when profile content is provided, and final QA.

## How command routing works

- The first recognized command selects the operation.
- Only that operation runs unless multiple commands are explicitly requested.
- If a required input is missing, the agent asks only for that input.
- If no command is supplied, the agent asks the user to choose one or enter /help; it does not silently run the full workflow.
- Additional instructions after a command are treated as constraints for that operation.
- Commands can be combined explicitly, for example: **/audit + /tailor + /final**.

## Workflow

1. **Intake** — identify the command, target role, and supplied files.
2. **Fact extraction** — capture employers, titles, dates, projects, technologies, responsibilities, achievements, and qualifications.
3. **Diagnosis** — identify relevance, clarity, evidence, ATS readability, and content gaps.
4. **Execution** — perform the selected operation.
5. **Quality assurance** — check accuracy, consistency, formatting, and keyword use.
6. **Delivery** — provide the requested result and unresolved questions.

## Data Engineering specialization

The repository includes a Data Engineering keyword reference for experience involving:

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

These are reference keywords, not automatic resume additions. A technology should appear only when the candidate's actual experience supports it and it is relevant to the target role.

## Repository structure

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

## Accuracy and responsible use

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

When supported by available tools, provide an editable DOCX, a submission-ready PDF, a concise audit summary, a JD match/gap matrix when relevant, and a list of facts that still need candidate confirmation. Review generated files before submitting an application.

## Contributing

Keep contributions aligned with the command-driven interface and evidence-first approach. Update this command reference whenever a command or alias changes. Do not add claims that imply guaranteed ATS performance or encourage fabricated resume content.

## License

No license has been specified yet. Until a license is added, all rights are reserved by the repository owner; reuse and redistribution are not automatically granted.
