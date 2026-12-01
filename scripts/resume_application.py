#!/usr/bin/env python3
"""Create a deterministic, consolidated job-application readiness report."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from resume_analyzer import read_text, score_resume, jd_match, bullets, WEAK_OPENERS
from resume_evidence import build_ledger
from resume_readability import analyze_readability
from resume_timeline import analyze_timeline

REPORT_SCHEMA_VERSION = "1.0"

def sha256_file(path):
    digest=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b""): digest.update(chunk)
    return digest.hexdigest()

def achievement_review(text):
    prompts=[]
    for item in bullets(text):
        if any(item.lower().startswith(w) for w in WEAK_OPENERS) or len(item.split()) < 10:
            prompts.append({"current_bullet":item,"questions":[
                "What specific deliverable, system, or workflow did you personally work on?",
                "Which tools or technical approach did you use?",
                "What scale, frequency, reliability, quality, time, or cost outcome can you verify?",
                "Was this individual ownership, shared delivery, or support?"]})
    return {"items_requiring_evidence":len(prompts),"prompts":prompts,
            "note":"Questions only; no achievements, ownership, or metrics are inferred."}

def build_application_report(resume_path, jd_path, evidence_path=None):
    resume=read_text(resume_path); jd=read_text(jd_path)
    evidence_text=""
    if evidence_path:
        if evidence_path.suffix.lower() not in {".txt",".md"}: raise ValueError("Evidence notes must be TXT or MD.")
        evidence_text=evidence_path.read_text(encoding="utf-8",errors="replace")
    return {
      "report_schema_version":REPORT_SCHEMA_VERSION,"report_type":"job_application_readiness",
      "inputs":{"resume":{"filename":resume_path.name,"sha256":sha256_file(resume_path)},
        "job_description":{"filename":jd_path.name,"sha256":sha256_file(jd_path)},
        "evidence_notes":({"filename":evidence_path.name,"sha256":sha256_file(evidence_path)} if evidence_path else None)},
      "resume_score":score_resume(resume,jd),"job_description_match":jd_match(resume,jd),
      "achievement_review":achievement_review(resume),"evidence_ledger":build_ledger(resume,evidence_text),
      "readability_review":analyze_readability(resume),"employment_timeline":analyze_timeline(resume),
      "decision":{"status":"REVIEW_REQUIRED","meaning":"Consolidated heuristic signals for human review. Not an application recommendation or ATS prediction.",
        "required_human_checks":["Verify every factual claim, date, metric, and personal contribution.",
          "Review missing JD terms for synonyms and genuine experience; do not add unsupported skills.",
          "Confirm overlapping or unusual employment dates.",
          "Inspect the final rendered DOCX/PDF and check contact details before submission."]},
      "limitations":["Keyword matching is literal text overlap; synonyms may be missed and matches do not prove proficiency.",
        "Resume scoring, readability, evidence matching, and chronology extraction are heuristic.",
        "Evidence-note overlap is a retrieval hint only; all claims remain MANUAL_REVIEW_REQUIRED.",
        "This tool does not rewrite the resume, verify employment, contact employers, or predict hiring outcomes."]
    }

def render_markdown(r):
    s=r["resume_score"]; m=r["job_description_match"]; e=r["evidence_ledger"]; q=r["readability_review"]; t=r["employment_timeline"]
    lines=["# Job Application Readiness Report","",f"**Status:** {r['decision']['status']}  ",
      f"**Resume content score:** {s['score']}/{s['maximum']} (heuristic)  ",
      f"**Literal JD term coverage:** {m['literal_term_coverage_percent']}%  ",
      f"**Claims requiring review:** {e['claims_reviewed']}  ",
      f"**Long bullets flagged:** {len(q['long_bullets'])}  ",
      f"**Employment date ranges:** {len(t['ranges'])}","","## Job description match","","### Terms found",
      ", ".join(m["matched_terms"]) or "None detected","","### Terms not found (investigate; do not add automatically)",
      ", ".join(m["not_found_terms"]) or "None detected","","## Resume score dimensions","","| Dimension | Score | Maximum |","|---|---:|---:|"]
    for k,v in s["dimensions"].items(): lines.append(f"| {k.replace('_',' ').title()} | {v['score']} | {v['maximum']} |")
    lines += ["","## Evidence review",f"{e['claims_reviewed']} bullets listed for manual verification. Every claim remains MANUAL_REVIEW_REQUIRED; matching notes are not proof.",
      "","## Readability findings",f"- Long bullets: {len(q['long_bullets'])}",f"- Long estimated sentences: {len(q['long_sentences'])}",
      f"- Filler phrases: {json.dumps(q['filler_phrases'],ensure_ascii=False)}",
      f"- Repeated terms: {', '.join(x['term'] for x in q['repeated_terms_across_bullets']) or 'None detected'}",
      "","## Employment chronology"]
    lines.extend([f"- {x['date_range']}" for x in t["ranges"]] or ["- No date ranges detected."])
    if t["findings"]:
      lines += ["","### Items to verify"]+[f"- **{x['level']}** {x['date_range']}: {x['issue']}" for x in t["findings"]]
    lines += ["","## Human review required"]+[f"- {x}" for x in r["decision"]["required_human_checks"]]
    lines += ["","## Input fingerprints",f"- Resume SHA-256: {r['inputs']['resume']['sha256']}",
      f"- Job description SHA-256: {r['inputs']['job_description']['sha256']}"]
    if r["inputs"]["evidence_notes"]: lines.append(f"- Evidence notes SHA-256: {r['inputs']['evidence_notes']['sha256']}")
    lines += ["","## Limitations"]+[f"- {x}" for x in r["limitations"]]
    return "\n".join(lines)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("resume",type=Path)
    p.add_argument("--jd",type=Path,required=True); p.add_argument("--evidence",type=Path)
    p.add_argument("--format",choices=("markdown","json"),default="markdown"); p.add_argument("--output",type=Path)
    a=p.parse_args()
    for label,path in (("Resume",a.resume),("Job description",a.jd),("Evidence notes",a.evidence)):
      if path and not path.is_file(): print(f"ERROR: {label} file not found: {path}",file=sys.stderr); return 2
    if a.output and a.output.resolve() in [x.resolve() for x in (a.resume,a.jd,a.evidence) if x]:
      print("ERROR: Output path must not overwrite an input file.",file=sys.stderr); return 2
    try:
      r=build_application_report(a.resume,a.jd,a.evidence)
      rendered=json.dumps(r,indent=2,ensure_ascii=False)+"\n" if a.format=="json" else render_markdown(r)
      if a.output: a.output.write_text(rendered,encoding="utf-8")
      print(rendered,end="")
    except Exception as exc: print(f"ERROR: {exc}",file=sys.stderr); return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
