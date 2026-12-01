#!/usr/bin/env python3
"""Create a redacted copy of resume text without changing the source file."""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path

PATTERNS = [
    ("EMAIL", re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)),
    ("URL", re.compile(r"\b(?:https?://|www\.)[^\s<>]+", re.I)),
    ("PHONE", re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)")),
]
def redact(text: str):
    counts={}
    for label, pattern in PATTERNS:
        text, count=pattern.subn(f"[REDACTED_{label}]",text)
        counts[label]=count
    return text, counts

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("resume",type=Path); p.add_argument("--output",type=Path,help="Write a separate redacted file; default is stdout")
    a=p.parse_args()
    if not a.resume.is_file(): print(f"ERROR: File not found: {a.resume}",file=sys.stderr); return 2
    if a.resume.suffix.lower() not in {".txt",".md"}: print("ERROR: privacy CLI currently accepts TXT and MD; export extracted text first.",file=sys.stderr); return 2
    redacted,counts=redact(a.resume.read_text(encoding="utf-8",errors="replace"))
    if a.output:
        if a.output.resolve()==a.resume.resolve(): print("ERROR: Output must be a different file; source is never overwritten.",file=sys.stderr); return 2
        a.output.write_text(redacted,encoding="utf-8")
        print(f"Redacted copy written to {a.output}. Replacements: {counts}")
    else:
        print(redacted,end="")
        print(f"\n\n# Redaction summary: {counts}",file=sys.stderr)
    return 0
if __name__=="__main__": raise SystemExit(main())
