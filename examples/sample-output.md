# Example: Sample resume audit output

> **Demonstration only.** This is an illustrative response to [sample-input.md](sample-input.md). The output does not add unverified metrics or responsibilities.

## Command executed

`/audit Data Engineer`

## Executive diagnosis

The resume has a relevant foundation for Data Engineer roles: Python, SQL, PySpark, Databricks, Azure Data Factory, ADLS, and Delta Lake are visible. The main weakness is that the experience section describes activities at a high level and does not show pipeline scope, engineering decisions, reliability practices, or verified outcomes.

## Strengths

- Relevant data engineering title and chronology.
- A focused technical stack that is easy to scan.
- Experience includes ingestion, transformation, production support, and collaboration.

## Priority improvements

1. Add context to each pipeline: source, target, processing type, and business purpose, if the candidate can verify it.
2. Clarify personal ownership: built, enhanced, maintained, tested, or supported.
3. Replace generic phrases such as "worked on" and "helped maintain" with accurate action verbs.
4. Add verified outcomes where available. Do not invent percentages, data volumes, or time savings.
5. Separate platform skills from languages and data engineering concepts.

## Example bullet refactoring

**Original:** Worked on data pipelines using PySpark and SQL.

**Improved, pending candidate confirmation:** Developed and maintained PySpark and SQL data pipelines for [verified business use case], transforming [confirmed source data] into [confirmed target layer or system].

**Why confirmation is needed:** The original bullet does not establish the use case, source, target, or whether the candidate developed or maintained the pipeline.

**Original:** Fixed issues in production pipelines.

**Improved, pending candidate confirmation:** Investigated and resolved production pipeline failures by [confirmed troubleshooting steps], restoring [confirmed downstream process or data availability].

**Why confirmation is needed:** Monitoring tools, root cause, resolution method, and operational impact were not specified.

## Skills presentation suggestion

- **Languages:** Python, SQL
- **Distributed processing:** PySpark
- **Platforms:** Databricks
- **Azure data services:** Azure Data Factory, Azure Data Lake Storage
- **Lakehouse:** Delta Lake
- **Version control:** Git

Only retain categories and skills that accurately represent the candidate's proficiency.

## Questions before a rewrite

1. What were the main source and target systems for the PySpark pipelines?
2. Did you design the pipelines, implement specifications, enhance existing jobs, or provide support?
3. Can you verify any data volumes, runtime improvements, SLA results, or reduction in failures?
4. What specific production troubleshooting steps and tools did you use?

## Quality-check status

This example illustrates a content audit. A local automated checker can validate document text, common section headings, contact-pattern presence, placeholders, and basic readability signals. It cannot verify whether a claim is true or guarantee how an employer's ATS will parse a file.
