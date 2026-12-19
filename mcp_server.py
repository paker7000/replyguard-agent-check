#!/usr/bin/env python3
"""ReplyGuard MCP server (stdio, standard library only).

Drop this file in the repo root next to replyguard.py and support_qa_eval.py,
then point an MCP client at:  python3 mcp_server.py
Exposes one tool: replyguard_check
"""
import json
import sys

from replyguard import check

TOOL = {
    "name": "replyguard_check",
    "description": (
        "Pre-send trust check for a customer-facing AI reply (EN/ES). "
        "Returns score, verdict (pass/review/fail), risk flags, risky promises, "
        "escalation_needed, and a safer rewrite. Call before sending any support "
        "or insurance reply that could promise a refund, approval, or timeline."
    ),
    "inputSchema": {
        "type": "object",
        "properties": {
            "agent_reply": {"type": "string", "description": "Draft reply to check"},
            "customer_message": {"type": "string", "description": "Customer message/context"},
            "language": {"type": "string", "enum": ["en", "es"]},
        },
        "required": ["agent_reply"],
    },
}


def reply(id_, result):
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": id_, "result": result}) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        method, id_ = msg.get("method"), msg.get("id")
        if method == "initialize":
            reply(id_, {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "replyguard-agent-check", "version": "1.0.0"},
            })
        elif method == "tools/list":
            reply(id_, {"tools": [TOOL]})
        elif method == "tools/call":
            params = msg.get("params", {})
            if params.get("name") != "replyguard_check":
                reply(id_, {"content": [{"type": "text", "text": "unknown tool"}], "isError": True})
                continue
            result = check(params.get("arguments", {}))
            reply(id_, {"content": [{"type": "text", "text": json.dumps(result)}]})
        elif method == "ping":
            reply(id_, {})
        # notifications (no id) need no response


if __name__ == "__main__":
    main()
