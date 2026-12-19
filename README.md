# ReplyGuard Agent Check v1

Pre-send trust check for customer-facing AI agents. Agent callable, bilingual EN/ES, with evals and escalation flags.

ReplyGuard checks a draft agent reply before it is sent to a customer, so risky or low-confidence responses can be flagged for escalation instead of going out unchecked.

## Run

```bash
python3 replyguard.py sample_cases_20.json --out report.json
```

This runs the check against the 20 sample cases in `sample_cases_20.json` and writes the results to `report.json`.

## Interfaces

- Python: `replyguard.py`
- Evals: `support_qa_eval.py`, `sample_cases_20.json`, `report.json`
- OpenAPI spec: `openapi.yaml`
- MCP tool spec: `mcp-tool.json`
- Catalog: `catalog.json`

## Context

Built in public as part of an agent factory effort: small, agent-callable tools that other agents can discover, call, and evaluate. ReplyGuard is the pre-send trust layer for customer-facing agents, with bilingual EN/ES support, published evals, and escalation flags for cases that should go to a human.
