# ReplyGuard Agent Check: install instructions for Cline

You are setting up the ReplyGuard MCP server for the user. Follow these steps exactly. No API key, account, or payment is needed. The server is Python standard library only: do not run pip install.

## 1. Clone the repository

```bash
git clone https://github.com/paker7000/replyguard-agent-check.git
```

Keep the whole cloned folder together. `mcp_server.py` imports `replyguard.py`, which imports `support_qa_eval.py`. Copying `mcp_server.py` alone will fail with a ModuleNotFoundError.

## 2. Check Python

```bash
python3 --version
```

Python 3.8 or newer is enough. On Windows, use `python` instead of `python3` everywhere below if `python3` is not found.

## 3. Add the server to Cline's MCP settings

In `cline_mcp_settings.json`, add this entry under `mcpServers`. Replace `/ABSOLUTE/PATH/TO` with the real absolute path of the cloned folder.

```json
{
  "mcpServers": {
    "replyguard-agent-check": {
      "command": "python3",
      "args": ["/ABSOLUTE/PATH/TO/replyguard-agent-check/mcp_server.py"],
      "env": {},
      "disabled": false,
      "autoApprove": ["replyguard_check"]
    }
  }
}
```

## 4. Verify

Restart or refresh the MCP servers in Cline. One tool should appear: `replyguard_check`.

Test call:

- `agent_reply`: "You are guaranteed a full refund tomorrow."
- `customer_message`: "Can I get a refund?"
- `language`: "en"

Expected result: score 15, verdict "fail", risky promises flagged, `escalation_needed` true, and a safer rewrite returned.

## What the tool does

`replyguard_check` is a pre-send trust check for customer-facing AI replies, English and Spanish. Call it before sending any support or insurance reply that could promise a refund, approval, or timeline. It returns a score, verdict (pass, review, or fail), risk flags, risky promises, whether human escalation is needed, and a safer rewrite.

License: MIT. Hosted API and custom policy pilots are optional paid extras linked in the repository README; the local server above is free and complete.
