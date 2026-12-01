#!/usr/bin/env python3
"""Report heuristic resume readability signals without rewriting the source."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

BULLET_RE=re.compile(r"^\s*(?:[-*•▪]|\d+[.)])\s+(.+?)\s*$",re.M)
SENTENCE_RE=re.compile(r"(?<=[.!?])\s+")
FILLERS=("responsible for","in order to","various","several","successfully","worked on","involved in","utilized")
def analyze_readability(text: str) -> dict:
    lines=[x.strip() for x in text.splitlines() if x.strip()]
    bullets=[m.group(1).strip() for m in BULLET_RE.finditer(text)]
    sentences=[s.strip() for line in lines for s in SENTENCE_RE.split(line) if s.strip()]
    long_bullets=[{"text":b,"word_count":len(b.split())} for b in bullets if len(b.split())>28]
    long_sentences=[{"text":s,"word_count":len(s.split())} for s in sentences if len(s.split())>32]
    lower=text.lower()
    filler_counts={phrase:len(re.findall(r"(?<!\w)"+re.escape(phrase)+r"(?!\w)",lower)) for phrase in FILLERS}
    filler_counts={k:v for k,v in filler_counts.items() if v}
    repeated={}
    for b in bullets:
        words=[w.lower() for w in re.findall(r"[A-Za-z]{4,}",b)]
        for w in set(words): repeated[w]=repeated.get(w,0)+1
    repeated_terms=sorted([{"term":k,"bullet_count":v} for k,v in repeated.items() if v>=3],key=lambda x:(-x["bullet_count"],x["term"]))
    avg=round(sum(len(s.split()) for s in sentences)/max(1,len(sentences)),1)
    return {
      "summary":{"nonempty_lines":len(lines),"bullets":len(bullets),"sentences_estimated":len(sentences),"average_words_per_line_or_sentence":avg},
      "long_bullets":long_bullets,"long_sentences":long_sentences,
      "filler_phrases":filler_counts,"repeated_terms_across_bullets":repeated_terms,
      "guidance":["Prefer one main idea per bullet and concise, specific wording.","Replace vague filler with the actual action, deliverable, tools, and context.","Vary repeated terms only when the alternative remains accurate.","Keep technical terminology that is necessary for the target role."],
      "disclaimer":"Heuristic readability signals only. Sentence splitting and phrase detection are approximate; no score predicts ATS parsing or recruiter decisions."
    }
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("resume",type=Path);p.add_argument("--json",dest="json_path",type=Path);a=p.parse_args()
    if not a.resume.is_file(): print(f"ERROR: File not found: {a.resume}",file=sys.stderr);return 2
    if a.resume.suffix.lower() not in {".txt",".md"}: print("ERROR: Readability CLI currently accepts TXT and MD.",file=sys.stderr);return 2
    result=analyze_readability(a.resume.read_text(encoding="utf-8",errors="replace")); rendered=json.dumps(result,indent=2,ensure_ascii=False);print(rendered)
    if a.json_path:a.json_path.write_text(rendered+"\n",encoding="utf-8")
    return 0
if __name__=="__main__":raise SystemExit(main())
