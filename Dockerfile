FROM python:3.12-slim
WORKDIR /app
COPY replyguard.py support_qa_eval.py mcp_server.py ./
# stdio MCP server: run with  docker run -i replyguard-agent-check
CMD ["python3", "mcp_server.py"]
