#!/usr/bin/env python3
"""Extract resume employment date ranges and flag chronology items for review."""
from __future__ import annotations
import argparse, json, re, sys
from datetime import date
from pathlib import Path

MONTHS = {name.lower(): i for i, name in enumerate(
    ["January","February","March","April","May","June","July","August","September","October","November","December"], 1)}
MONTHS.update({k[:3]: v for k, v in list(MONTHS.items())})

def parse_month(value: str):
    value = value.strip()
    if re.fullmatch(r"(?i)present|current|now", value):
        return None
    m = re.fullmatch(r"(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\s+(\d{4})", value, re.I)
    if m:
        return int(m.group(2)), MONTHS[m.group(1).lower()[:3]]
    m = re.fullmatch(r"(0?[1-9]|1[0-2])[/.-](\d{4})", value)
    if m:
        return int(m.group(2)), int(m.group(1))
    m = re.fullmatch(r"(\d{4})", value)
    if m:
        return int(m.group(1)), 1
    return "INVALID"

def extract_ranges(text: str):
    pattern = re.compile(r"(?i)\b((?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?\s+\d{4}|(?:0?[1-9]|1[0-2])[/.-]\d{4}|\d{4}))\s*(?:-|–|—|to)\s*((?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?\s+\d{4}|(?:0?[1-9]|1[0-2])[/.-]\d{4}|\d{4}|Present|Current|Now)\b)")
    rows=[]
    for m in pattern.finditer(text):
        start,end=parse_month(m.group(1)),parse_month(m.group(2))
        rows.append({"date_range":m.group(0),"start":m.group(1),"end":m.group(2),"start_value":start,"end_value":end})
    return rows

def analyze_timeline(text: str):
    rows=extract_ranges(text); findings=[]
    today=(date.today().year,date.today().month)
    for row in rows:
        a,b=row["start_value"],row["end_value"]
        if a=="INVALID" or b=="INVALID":
            findings.append({"level":"WARN","date_range":row["date_range"],"issue":"Unrecognized date format; verify manually."})
        elif b is not None and b<a:
            findings.append({"level":"WARN","date_range":row["date_range"],"issue":"End date appears earlier than start date."})
        elif a>today:
            findings.append({"level":"WARN","date_range":row["date_range"],"issue":"Start date is in the future; confirm whether this is intentional."})
    dated=[(i,r) for i,r in enumerate(rows) if r["start_value"]!="INVALID"]
    for i,(idx,left) in enumerate(dated):
        for _,right in dated[i+1:]:
            lend=left["end_value"] or today
            rend=right["end_value"] or today
            if left["start_value"]<=right["start_value"] and right["start_value"]<=lend and left["date_range"]!=right["date_range"]:
                findings.append({"level":"REVIEW","date_range":left["date_range"]+" / "+right["date_range"],"issue":"Employment date ranges overlap. This may be valid (for example, concurrent work); verify rather than assuming an error."})
            elif right["start_value"]<=left["start_value"] and left["start_value"]<=rend and left["date_range"]!=right["date_range"]:
                findings.append({"level":"REVIEW","date_range":left["date_range"]+" / "+right["date_range"],"issue":"Employment date ranges overlap. This may be valid (for example, concurrent work); verify rather than assuming an error."})
    return {"ranges":[{k:v for k,v in r.items() if not k.endswith("_value")} for r in rows],"findings":findings,"note":"Date extraction is heuristic. Overlaps are review prompts, not proof of conflicting employment."}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("resume",type=Path); p.add_argument("--json",dest="json_path",type=Path)
    a=p.parse_args()
    if not a.resume.is_file(): print(f"ERROR: File not found: {a.resume}",file=sys.stderr); return 2
    text=a.resume.read_text(encoding="utf-8",errors="replace") if a.resume.suffix.lower() in {".txt",".md"} else None
    if text is None: print("ERROR: timeline CLI currently accepts TXT and MD; extract DOCX/PDF text first.",file=sys.stderr); return 2
    result=analyze_timeline(text); print(json.dumps(result,indent=2,ensure_ascii=False))
    if a.json_path: a.json_path.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    return 0
if __name__=="__main__": raise SystemExit(main())
