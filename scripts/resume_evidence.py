#!/usr/bin/env python3
"""Build a candidate-evidence review ledger for resume bullets.

Evidence matches are lexical suggestions only. They never verify a claim.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

BULLET_RE = re.compile(r"^\s*(?:[-*•▪]|\d+[.)])\s+(.+?)\s*$", re.M)
TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9+#.-]{1,}")
STOP = {"the","and","for","with","from","that","this","using","used","into","over","under","across","within","have","has","was","were","been","being","their","your","our","they","them","then","than","also","more","less","which","while","when","where","what","who","will","would","could","should","work","worked","responsible","helped","involved","team","project"}

def tokens(text: str) -> set[str]:
    return {t.lower().strip(".-") for t in TOKEN_RE.findall(text) if t.lower() not in STOP and len(t) > 2}

def build_ledger(resume: str, evidence_notes: str = "", limit: int = 3) -> dict:
    notes = [line.strip("- •\t ") for line in evidence_notes.splitlines() if line.strip("- •\t ")]
    claims = []
    for match in BULLET_RE.finditer(resume):
        claim = match.group(1).strip()
        claim_terms = tokens(claim)
        candidates = []
        for note in notes:
            note_terms = tokens(note)
            union = claim_terms | note_terms
            overlap = len(claim_terms & note_terms) / max(1, len(union))
            if overlap > 0:
                candidates.append({"evidence_note": note, "token_overlap_percent": round(overlap * 100)})
        candidates.sort(key=lambda x: x["token_overlap_percent"], reverse=True)
        claims.append({
            "resume_claim": claim,
            "candidate_evidence": candidates[:limit],
            "review_status": "MANUAL_REVIEW_REQUIRED",
            "questions": [
                "What artifact, report, ticket, code, or stakeholder can substantiate this claim?",
                "What was your personal contribution versus the wider team's contribution?",
                "Are the scope, tools, dates, and any stated outcome accurate?"
            ]
        })
    return {
        "claims_reviewed": len(claims),
        "evidence_notes_supplied": len(notes),
        "claims": claims,
        "disclaimer": "Text overlap is only a retrieval hint. It does not verify accuracy, ownership, impact, or proficiency. Manually confirm every claim; do not add unsupported facts."
    }

def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("resume",type=Path)
    p.add_argument("--evidence",type=Path,help="Optional TXT/MD file containing one evidence note per line")
    p.add_argument("--json",dest="json_path",type=Path)
    a=p.parse_args()
    if not a.resume.is_file(): print(f"ERROR: Resume file not found: {a.resume}",file=sys.stderr); return 2
    if a.evidence and not a.evidence.is_file(): print(f"ERROR: Evidence file not found: {a.evidence}",file=sys.stderr); return 2
    try:
        if a.resume.suffix.lower() not in {".txt",".md"}: raise ValueError("Evidence ledger currently accepts TXT and MD resume files.")
        if a.evidence and a.evidence.suffix.lower() not in {".txt",".md"}: raise ValueError("Evidence notes must be TXT or MD.")
        result=build_ledger(a.resume.read_text(encoding="utf-8",errors="replace"),a.evidence.read_text(encoding="utf-8",errors="replace") if a.evidence else "")
    except Exception as exc: print(f"ERROR: {exc}",file=sys.stderr); return 2
    rendered=json.dumps(result,indent=2,ensure_ascii=False)
    print(rendered)
    if a.json_path: a.json_path.write_text(rendered+"\n",encoding="utf-8")
    return 0

if __name__=="__main__": raise SystemExit(main())
