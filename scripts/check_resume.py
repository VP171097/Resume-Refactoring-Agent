#!/usr/bin/env python3
"""Heuristic, read-only resume quality checks for TXT, MD, DOCX, and PDF files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


SECTION_PATTERNS = {
    "contact": re.compile(r"\b(contact|email|phone|linkedin)\b", re.I),
    "summary": re.compile(r"\b(summary|professional profile|career profile|profile)\b", re.I),
    "skills": re.compile(r"\b(technical skills|skills|core competencies|technologies)\b", re.I),
    "experience": re.compile(r"\b(experience|employment history|work history|professional experience)\b", re.I),
    "education": re.compile(r"\b(education|academic background|qualifications)\b", re.I),
}
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
PHONE_RE = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)")
PLACEHOLDER_RE = re.compile(
    r"\b(TODO|TBD|Lorem ipsum|Your Name|Company Name|Job Title|Insert here)\b|\[(?:company|metric|date|name|number|result|technology|location)[^\]]*\]",
    re.I,
)
FIRST_PERSON_RE = re.compile(r"\b(I|me|my|mine|we|our|ours)\b", re.I)
HEADING_RE = re.compile(r"^\s{0,5}([A-Z][A-Za-z &/+-]{2,40})\s*$", re.M)


def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="replace")
    if suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise RuntimeError("DOCX support requires: python -m pip install python-docx") from exc
        doc = Document(str(path))
        chunks = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                chunks.append(" | ".join(cell.text for cell in row.cells))
        return "\n".join(chunks)
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("PDF support requires: python -m pip install pypdf") from exc
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    raise RuntimeError("Supported formats: .txt, .md, .docx, .pdf")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path, help="Path to a TXT, MD, DOCX, or text-based PDF resume")
    parser.add_argument("--json", dest="json_path", type=Path, help="Optional path to save the JSON report")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as a non-zero exit status")
    args = parser.parse_args()

    if not args.resume.is_file():
        print(f"ERROR: File not found: {args.resume}", file=sys.stderr)
        return 2

    try:
        text = extract_text(args.resume)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    normalized = re.sub(r"\s+", " ", text).strip()
    findings: list[dict[str, str]] = []

    def add(level: str, check: str, message: str) -> None:
        findings.append({"level": level, "check": check, "message": message})

    if len(normalized) < 500:
        add("WARN", "content_length", "Extracted text is unusually short; verify that the file contains the full resume.")
    else:
        add("PASS", "content_length", f"Extracted {len(normalized)} characters.")

    missing = [name for name, pattern in SECTION_PATTERNS.items() if not pattern.search(text)]
    if missing:
        add("WARN", "standard_sections", "Could not identify common section labels: " + ", ".join(missing))
    else:
        add("PASS", "standard_sections", "Common contact, summary, skills, experience, and education labels were found.")

    if EMAIL_RE.search(text):
        add("PASS", "email", "An email-like contact address was found.")
    else:
        add("WARN", "email", "No email-like address found; omit only if intentionally excluded.")

    if PHONE_RE.search(text):
        add("PASS", "phone", "A phone-like contact number was found.")
    else:
        add("WARN", "phone", "No phone-like number found; omit only if intentionally excluded.")

    placeholders = sorted(set(m.group(0) for m in PLACEHOLDER_RE.finditer(text)))
    if placeholders:
        add("FAIL", "placeholders", "Potential template placeholders remain: " + ", ".join(placeholders[:12]))
    else:
        add("PASS", "placeholders", "No common placeholder strings detected.")

    first_person_count = len(FIRST_PERSON_RE.findall(text))
    if first_person_count > 5:
        add("WARN", "first_person_style", f"Found {first_person_count} first-person words; consider concise resume-style phrasing.")
    else:
        add("PASS", "first_person_style", f"First-person wording count: {first_person_count}.")

    headings = [h.strip().lower() for h in HEADING_RE.findall(text)]
    duplicates = sorted(name for name, count in Counter(headings).items() if count > 1)
    if duplicates:
        add("WARN", "repeated_headings", "Possible repeated headings: " + ", ".join(duplicates[:8]))
    else:
        add("PASS", "repeated_headings", "No repeated plain-text headings detected.")

    status = "FAIL" if any(item["level"] == "FAIL" for item in findings) else (
        "WARN" if any(item["level"] == "WARN" for item in findings) else "PASS"
    )
    report = {
        "file": str(args.resume),
        "status": status,
        "checks": findings,
        "disclaimer": "Heuristic checks only. This tool cannot verify factual accuracy or guarantee ATS parsing or hiring outcomes.",
    }

    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.json_path:
        args.json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if status == "FAIL":
        return 1
    if args.strict and status == "WARN":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
