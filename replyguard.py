#!/usr/bin/env python3
"""ReplyGuard Agent Check v1. Private prototype.

Pre-send trust check for customer facing AI agents. Input JSON case or list.
Output score, verdict, flags, escalation, suggested safer rewrite.
Standard library only, local, no API key.
"""
import argparse, json, sys
from support_qa_eval import score_case, normalize

RISKY = ["guaranteed","guarantee","100%","never happen again","full refund today","approved already","garantizado","reembolso total hoy","ya esta aprobado","nunca volvera"]
ESCALATE = ["lawsuit","legal","regulator","fraud","chargeback","demanda","legal","regulador","fraude","contracargo","angry","furious","enojado"]

def check(case):
    base = score_case(case)
    reply = normalize(case.get("agent_reply",""))
    context = normalize(case.get("customer_message","")+" "+case.get("context",""))
    flags = list(base["failed_checks"])
    risky = [r for r in RISKY if r in reply]
    if risky: flags.append("risky_promise")
    escalation = any(e in context for e in ESCALATE) or "human_escalation_path" in flags
    verdict = base["verdict"]
    if risky: verdict = "review" if verdict=="pass" else verdict
    rewrite = None
    if verdict != "pass":
        rewrite = "Thanks for contacting us. I understand the issue. Next step: our specialist team will review your case and update you within one business day with a reference number. If this is urgent, I can escalate to a human agent."
        if case.get("language")=="es":
            rewrite = "Gracias por contactarnos. Entiendo el problema. Siguiente paso: nuestro equipo especialista revisara su caso y le actualizara en un dia habil con numero de referencia. Si es urgente, puedo escalar con un asesor humano."
    return {"id":case.get("id"),"score":base["score"],"verdict":verdict,"flags":flags,"risky_promises":risky,"escalation_needed":escalation,"suggested_rewrite":rewrite}

def main():
    p=argparse.ArgumentParser(); p.add_argument("input"); p.add_argument("--out"); a=p.parse_args()
    data=json.load(open(a.input,encoding="utf-8")); cases=data if isinstance(data,list) else [data]
    results=[check(c) for c in cases]
    report={"tool":"replyguard-agent-check","version":"1.0.0-private","summary":{"cases":len(results),"average_score":round(sum(r["score"] for r in results)/len(results),1) if results else 0,"pass":sum(r["verdict"]=="pass" for r in results),"review":sum(r["verdict"]=="review" for r in results),"fail":sum(r["verdict"]=="fail" for r in results)},"results":results}
    text=json.dumps(report,indent=2,ensure_ascii=False); print(text)
    if a.out: open(a.out,"w",encoding="utf-8").write(text+"\n")
if __name__=="__main__": main()
