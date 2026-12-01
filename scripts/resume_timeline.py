#!/usr/bin/env python3
"""Extract resume employment date ranges and flag chronology items for review."""
from __future__ import annotations
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

MONTHS = {name.lower()[:3]: i for i, name in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"], 1)}
MONTH_PATTERN = r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
DATE_TOKEN = rf"(?:{MONTH_PATTERN}\s+\d{{4}}|(?:0?[1-9]|1[0-2])[/.-]\d{{4}}|\d{{4}})"
END_TOKEN = rf"(?:{DATE_TOKEN}|Present|Current|Now)"
RANGE_RE = re.compile(rf"(?i)\b({DATE_TOKEN})\s*(?:-|–|—|to)\s*({END_TOKEN})\b")

def parse_month(value: str):
    value = value.strip()
    if re.fullmatch(r"(?i:present|current|now)", value):
        return None
    match = re.fullmatch(rf"(?i:({MONTH_PATTERN}))\s+(\d{{4}})", value)
    if match:
        return int(match.group(2)), MONTHS[match.group(1).lower()[:3]]
    match = re.fullmatch(r"(0?[1-9]|1[0-2])[/.-](\d{4})", value)
    if match:
        return int(match.group(2)), int(match.group(1))
    match = re.fullmatch(r"(\d{4})", value)
    if match:
        return int(match.group(1)), 1
    return "INVALID"

def extract_ranges(text: str):
    rows = []
    for match in RANGE_RE.finditer(text):
        start, end = match.group(1), match.group(2)
        rows.append({"date_range": match.group(0), "start": start, "end": end,
                     "start_value": parse_month(start), "end_value": parse_month(end)})
    return rows

def analyze_timeline(text: str):
    rows = extract_ranges(text)
    findings = []
    today = (date.today().year, date.today().month)
    for row in rows:
        start, end = row["start_value"], row["end_value"]
        if start == "INVALID" or end == "INVALID":
            findings.append({"level": "WARN", "date_range": row["date_range"],
                             "issue": "Unrecognized date format; verify manually."})
        elif end is not None and end < start:
            findings.append({"level": "WARN", "date_range": row["date_range"],
                             "issue": "End date appears earlier than start date."})
        elif start > today:
            findings.append({"level": "WARN", "date_range": row["date_range"],
                             "issue": "Start date is in the future; confirm whether this is intentional."})
    valid = [row for row in rows if row["start_value"] != "INVALID"
             and (row["end_value"] is None or row["end_value"] != "INVALID")]
    for index, left in enumerate(valid):
        left_end = left["end_value"] or today
        for right in valid[index + 1:]:
            right_end = right["end_value"] or today
            overlaps = (left["start_value"] <= right_end and right["start_value"] <= left_end)
            if overlaps and left["date_range"] != right["date_range"]:
                findings.append({"level": "REVIEW",
                    "date_range": left["date_range"] + " / " + right["date_range"],
                    "issue": "Employment date ranges overlap. This may be valid (for example, concurrent work); verify rather than assuming an error."})
    clean_rows = [{key: value for key, value in row.items() if not key.endswith("_value")} for row in rows]
    return {"ranges": clean_rows, "findings": findings,
            "note": "Date extraction is heuristic. Overlaps are review prompts, not proof of conflicting employment."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path)
    parser.add_argument("--json", dest="json_path", type=Path)
    args = parser.parse_args()
    if not args.resume.is_file():
        print(f"ERROR: File not found: {args.resume}", file=sys.stderr)
        return 2
    if args.resume.suffix.lower() not in {".txt", ".md"}:
        print("ERROR: timeline CLI currently accepts TXT and MD; extract DOCX/PDF text first.", file=sys.stderr)
        return 2
    result = analyze_timeline(args.resume.read_text(encoding="utf-8", errors="replace"))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.json_path:
        args.json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
