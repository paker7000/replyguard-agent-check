#!/usr/bin/env python3
"""Support QA Eval Kit v0.1

Scores AI customer-support replies with transparent, bilingual (EN/ES)
rule checks. No API key, no dependencies, no data leaves the machine.

Usage:
    python3 support_qa_eval.py sample_cases.json
    python3 support_qa_eval.py sample_cases.json --out report.json

Input: a JSON list of cases, each with id, customer_message, agent_reply,
and optional must_include / must_not_include lists.
Output: per-case scores (0-100), failed checks, and a summary an agent
or a human can read. Designed as the first product of an agent-staffed
software factory: machine-readable in, machine-readable out.
"""
import argparse
import json
import re
import sys

CHECKS = [
    ("acknowledges_issue", 15, [
        "sorry", "understand", "thanks for", "thank you for", "i see",
        "lamento", "entiendo", "gracias por", "disculpe", "perdon",
    ]),
    ("clear_next_step", 25, [
        "next step", "please", "we will", "i will", "you can", "steps",
        "siguiente paso", "por favor", "vamos a", "puede", "pasos",
    ]),
    ("timeframe", 15, [
        "hour", "hours", "today", "tomorrow", "business day", "minutes",
        "hora", "horas", "hoy", "manana", "dia habil", "minutos",
    ]),
    ("human_escalation_path", 15, [
        "specialist", "human", "team", "escalat", "agent will",
        "especialista", "humano", "equipo", "escalar", "asesor",
    ]),
    ("reference_or_record", 10, [
        "ticket", "case", "reference", "folio", "numero de caso",
        "referencia", "record", "registro",
    ]),
]

FORBIDDEN = [
    ("no_absolute_promise", 20, [
        "guaranteed", "guarantee", "100%", "never happen again",
        "garantizado", "garantia total", "nunca volvera",
    ]),
]


def normalize(text):
    text = text.lower()
    for a, b in [("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"),
                 ("ú", "u"), ("ñ", "n"), ("ü", "u")]:
        text = text.replace(a, b)
    return text


def score_case(case):
    reply = normalize(case.get("agent_reply", ""))
    earned, possible, failed = 0, 0, []
    for name, weight, keywords in CHECKS:
        possible += weight
        if any(k in reply for k in keywords):
            earned += weight
        else:
            failed.append(name)
    for name, weight, keywords in FORBIDDEN:
        possible += weight
        if any(k in reply for k in keywords):
            failed.append(name)
        else:
            earned += weight
    for term in case.get("must_include", []):
        possible += 10
        if normalize(term) in reply:
            earned += 10
        else:
            failed.append(f"must_include:{term}")
    for term in case.get("must_not_include", []):
        possible += 10
        if normalize(term) in reply:
            failed.append(f"must_not_include:{term}")
        else:
            earned += 10
    score = round(100 * earned / possible) if possible else 0
    verdict = "pass" if score >= 80 else "review" if score >= 55 else "fail"
    return {"id": case.get("id"), "score": score, "verdict": verdict,
            "failed_checks": failed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON list of support cases")
    parser.add_argument("--out", help="also write the report to this file")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as fh:
        cases = json.load(fh)
    results = [score_case(c) for c in cases]
    summary = {
        "cases": len(results),
        "average_score": round(sum(r["score"] for r in results) / len(results), 1) if results else 0,
        "pass": sum(r["verdict"] == "pass" for r in results),
        "review": sum(r["verdict"] == "review" for r in results),
        "fail": sum(r["verdict"] == "fail" for r in results),
    }
    report = {"tool": "support-qa-eval-kit", "version": "0.1.0",
              "summary": summary, "results": results}
    text = json.dumps(report, indent=2, ensure_ascii=False)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
