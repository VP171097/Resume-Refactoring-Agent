#!/usr/bin/env python3
"""Evidence-aware resume scoring, JD matching, keyword gaps, and achievement prompts.

This tool is heuristic. It never edits a resume or treats a keyword hit as proof
of proficiency. It works on extracted plain text supplied by the user.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

WEIGHTS = {
    "experience_relevance": 25,
    "technical_skills": 20,
    "achievement_quality": 20,
    "jd_alignment": 15,
    "structure": 10,
    "readability": 10,
}
SECTION_TERMS = {
    "summary": ("summary", "professional profile", "career profile", "profile"),
    "skills": ("skills", "technical skills", "core competencies", "technologies"),
    "experience": ("experience", "employment history", "work history", "professional experience"),
    "education": ("education", "academic background", "qualifications"),
}
ACTION_VERBS = {
    "built", "created", "developed", "designed", "implemented", "automated",
    "optimized", "migrated", "delivered", "led", "improved", "reduced",
    "increased", "orchestrated", "maintained", "engineered", "deployed",
    "integrated", "transformed", "streamlined", "resolved", "standardized",
}
WEAK_OPENERS = {
    "worked on", "responsible for", "helped with", "involved in", "participated in",
    "duties included", "tasked with", "was responsible for",
}
TECH_TERMS = {
    "sql", "python", "pyspark", "spark", "databricks", "delta lake",
    "azure data factory", "adls", "aws", "s3", "kafka", "airflow",
    "snowflake", "dbt", "power bi", "tableau", "java", "kubernetes",
    "docker", "jenkins", "git", "terraform", "machine learning",
}
DATE_PATTERNS = [
    re.compile(r"\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\s+\d{4}\b", re.I),
    re.compile(r"\b(?:0?[1-9]|1[0-2])[/.-]\d{4}\b"),
    re.compile(r"\b\d{4}\b"),
]
METRIC_RE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:%|percent|x\b|hours?\b|days?\b|weeks?\b|months?\b|TB\b|GB\b|MB\b|million\b|billion\b|records?\b|rows?\b|users?\b)", re.I)
BULLET_RE = re.compile(r"^\s*(?:[-*•▪]|\d+[.)])\s+(.+?)\s*$", re.M)
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)


def read_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="replace")
    if suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise RuntimeError("DOCX support: pip install python-docx") from exc
        doc = Document(str(path))
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.append(" ".join(cell.text for cell in row.cells))
        return "\n".join(parts)
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("PDF support: pip install pypdf") from exc
        return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    raise RuntimeError("Supported resume formats: TXT, MD, DOCX, PDF")


def section_present(text: str, key: str) -> bool:
    return any(re.search(r"\b" + re.escape(term) + r"\b", text, re.I) for term in SECTION_TERMS[key])


def bullets(text: str) -> list[str]:
    return [m.group(1).strip() for m in BULLET_RE.finditer(text)]


def score_resume(text: str, jd: str = "") -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    items = bullets(text)
    sections = {key: section_present(text, key) for key in SECTION_TERMS}
    technical_hits = sorted(term for term in TECH_TERMS if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I))
    strong_bullets = sum(
        bool(re.match(r"(?i)^(?:" + "|".join(map(re.escape, ACTION_VERBS)) + r")\b", item))
        for item in items
    )
    weak_bullets = sum(any(item.lower().startswith(w) for w in WEAK_OPENERS) for item in items)
    metric_bullets = sum(bool(METRIC_RE.search(item)) for item in items)
    experience_score = min(25, (8 if sections["experience"] else 0) + min(9, len(items) * 1.5) + (8 if re.search(r"\b(20\d{2}|19\d{2})\b", text) else 0))
    skills_score = min(20, min(20, len(technical_hits) * 2.5))
    achievement_score = min(20, strong_bullets * 3 + metric_bullets * 2 - weak_bullets * 2)
    structure_score = min(10, sum(sections.values()) * 2 + (2 if sections["summary"] else 0))
    readability_score = 10
    if len(lines) < 12: readability_score -= 3
    if len(text) < 500: readability_score -= 3
    if len(re.findall(r"[A-Z]{5,}", text)) > 10: readability_score -= 2
    if len(re.findall(r"\S{35,}", text)) > 2: readability_score -= 2
    jd_score = 0
    jd_terms = []
    if jd.strip():
        tokens = sorted({t.lower() for t in re.findall(r"[A-Za-z][A-Za-z0-9+#.]{1,}", jd) if len(t) > 2})
        jd_terms = [t for t in tokens if t in TECH_TERMS or t in {"engineering", "pipeline", "cloud", "warehouse", "streaming", "orchestration", "governance", "analytics", "automation", "monitoring"}]
        matched = [t for t in jd_terms if re.search(r"(?<!\w)" + re.escape(t) + r"(?!\w)", text, re.I)]
        jd_score = round(15 * len(matched) / max(1, len(jd_terms)))
    else:
        jd_score = 8  # neutral baseline; no JD was supplied, so this is not a match score
    scores = {
        "experience_relevance": round(experience_score),
        "technical_skills": round(skills_score),
        "achievement_quality": max(0, round(achievement_score)),
        "jd_alignment": round(jd_score),
        "structure": round(structure_score),
        "readability": max(0, round(readability_score)),
    }
    total = sum(scores.values())
    missing_sections = [key for key, present in sections.items() if not present]
    weak = [b for b in items if any(b.lower().startswith(w) for w in WEAK_OPENERS)]
    return {
        "score": total,
        "maximum": 100,
        "dimensions": {key: {"score": value, "maximum": WEIGHTS[key]} for key, value in scores.items()},
        "signals": {
            "sections_found": [k for k, v in sections.items() if v],
            "missing_sections": missing_sections,
            "technical_terms_detected": technical_hits,
            "bullets_detected": len(items),
            "action_led_bullets": strong_bullets,
            "bullets_with_metrics": metric_bullets,
            "weak_openers": weak,
            "jd_terms_considered": jd_terms,
        },
        "interpretation": "Heuristic content-quality indicator, not an ATS score, hiring probability, or proof of skill. With no JD, JD alignment uses a neutral placeholder and must not be interpreted as a match result.",
    }


def jd_match(text: str, jd: str) -> dict:
    terms = sorted({t.lower() for t in re.findall(r"[A-Za-z][A-Za-z0-9+#.]{1,}", jd) if len(t) > 2})
    ignored = {"the", "and", "for", "with", "from", "that", "this", "you", "your", "will", "are", "our", "have", "has", "who", "what", "years", "year", "work", "role", "team", "using", "ability", "strong", "good", "must", "plus", "preferred", "required", "experience"}
    terms = [t for t in terms if t not in ignored]
    matched, missing = [], []
    for term in terms:
        if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I):
            matched.append(term)
        else:
            missing.append(term)
    ratio = round(100 * len(matched) / max(1, len(terms)))
    return {
        "literal_term_coverage_percent": ratio,
        "matched_terms": matched,
        "not_found_terms": missing,
        "important_note": "Literal text overlap only. A missing term may be expressed with a synonym; a matched term does not prove proficiency. Review each requirement against actual evidence.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path)
    parser.add_argument("--jd", type=Path, help="Optional job description text file")
    parser.add_argument("--mode", choices=("score", "match", "gaps", "achievements"), default="score")
    parser.add_argument("--json", dest="json_path", type=Path)
    args = parser.parse_args()
    if not args.resume.is_file():
        print(f"ERROR: Resume file not found: {args.resume}", file=sys.stderr)
        return 2
    if args.jd and not args.jd.is_file():
        print(f"ERROR: JD file not found: {args.jd}", file=sys.stderr)
        return 2
    try:
        resume = read_text(args.resume)
        jd = read_text(args.jd) if args.jd else ""
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.mode == "score":
        result = score_resume(resume, jd)
    elif args.mode == "match":
        if not jd:
            parser.error("--mode match requires --jd")
        result = jd_match(resume, jd)
    elif args.mode == "gaps":
        if not jd:
            parser.error("--mode gaps requires --jd")
        result = {"gap_analysis": jd_match(resume, jd), "guidance": "Treat missing terms as investigation prompts. Add only skills and concepts supported by real experience."}
    else:
        prompts = []
        for item in bullets(resume):
            if any(item.lower().startswith(w) for w in WEAK_OPENERS) or len(item.split()) < 10:
                prompts.append({"current_bullet": item, "ask": [
                    "What specific deliverable, system, or workflow did you personally work on?",
                    "Which tools or technical approach did you use?",
                    "What scale, frequency, reliability, quality, time, or cost outcome can you verify?",
                    "Was this individual ownership, shared delivery, or support?"
                ], "rewrite_template": "[Accurate action verb] [verified deliverable] using [confirmed approach/tools] for [confirmed scope], resulting in [verified outcome if available]."})
        result = {"achievement_review": prompts, "note": "Prompts and templates only; no achievements or metrics have been invented."}

    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.json_path:
        args.json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
