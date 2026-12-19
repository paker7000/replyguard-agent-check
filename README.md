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

## Pricing

- **Free:** public core in this repository, plus a 100-check pilot evaluation.
- **Hosted API Starter:** USD 29/month for 5,000 checks. [Buy Starter](https://buy.stripe.com/6oUdR1ezl8XG61i7YxaIM00)
- **Hosted API Growth:** USD 99/month for 25,000 checks. [Buy Growth](https://buy.stripe.com/fZu3cn62PddWcpGceNaIM01)
- **Custom policy pilot:** USD 499 fixed, 14 days. [Book on Contra](https://contra.com/s/QWXqY2Rq-reply-guard-agent-check-custom-policy-pilot)

Contact via GitHub issues in this repository to start a pilot or ask about hosted access.

## Agent discovery

Agents can discover and call ReplyGuard from the machine-readable specs in this repository:

- [`catalog.json`](catalog.json) — catalog entry: what ReplyGuard does, its input/output, and pricing hypothesis.
- [`mcp-tool.json`](mcp-tool.json) — MCP tool definition for `replyguard_check`.
- [`openapi.yaml`](openapi.yaml) — OpenAPI spec, `POST /check`.

**Input:** a draft customer-facing reply (`agent_reply`, required), with optional context — the `customer_message` it responds to and `language` (EN/ES).

**Output:** a trust score and verdict, risk flags, an escalation recommendation when a human should take over, and a safer rewrite.

## MCP server

ReplyGuard is available as a local Model Context Protocol (MCP) server over stdio (Python standard library only, no dependencies):

```bash
git clone https://github.com/paker7000/replyguard-agent-check.git
cd replyguard-agent-check
python3 mcp_server.py
```

It exposes one tool, `replyguard_check`, which takes a draft `agent_reply` (required) with optional `customer_message` and `language` (`en`/`es`), and returns a trust score, verdict, risk flags, and an escalation recommendation. Tested locally over stdio.

Example MCP client configuration:

```json
{
  "mcpServers": {
    "replyguard": {
      "command": "python3",
      "args": ["/path/to/replyguard-agent-check/mcp_server.py"]
    }
  }
}
```

A `Dockerfile` is also included for containerized runs.

## License

MIT — see [LICENSE](LICENSE).

## Glama MCP listing

ReplyGuard is listed in the Glama MCP server registry: [replyguard-agent-check on Glama](https://glama.ai/mcp/servers/@paker7000/replyguard-agent-check). There you can browse the server's tools, check its quality score, and test the server online using MCP Inspector before installing it.
