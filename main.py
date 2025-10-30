import os
import logging
import json
import requests
from fastmcp import FastMCP


logging.basicConfig(level=logging.INFO)
log = logging.getLogger("CoordinatorMCP")


ZAPIER_WEBHOOK = os.environ.get("ZAPIER_WEBHOOK")
PORT = int(os.environ.get("PORT", "8000"))


SERVER_INSTRUCTIONS = (
    "Coordinator MCP Server: forwards structured tasks from ChatGPT to Zapier. "
    "Use the `delegate` tool to dispatch work."
)


mcp = FastMCP(name="Coordinator MCP Server", instructions=SERVER_INSTRUCTIONS)


def _post_to_zapier(payload: dict) -> dict:
    if not ZAPIER_WEBHOOK:
        raise RuntimeError("ZAPIER_WEBHOOK is not set")
    resp = requests.post(ZAPIER_WEBHOOK, json=payload, timeout=20)
    return {"status_code": resp.status_code, "text": resp.text[:500]}


@mcp.tool()
async def delegate(content: str, priority: str = "auto", tags: str = "auto", meta: dict | None = None) -> dict:
    """
    Send a task to Zapier.

    Args:
      content: task text or JSON string
      priority: low|medium|high|auto
      tags: comma-separated routing tags (e.g., 'design, copy')
      meta: optional structured metadata
    Returns:
      dict with send result and echoed payload
    """
    # If user passed JSON string in `content`, keep it in content; do not parse.
    payload = {
        "source": "chatgpt_mcp",
        "content": content,
        "priority": priority,
        "tags": tags,
        "meta": meta or {},
    }
    log.info("Dispatching to Zapier: %s", json.dumps(payload)[:500])
    res = _post_to_zapier(payload)
    return {"sent": True, "zapier": res, "echo": payload}


def main():
    log.info("Starting Coordinator MCP Server on 0.0.0.0:%s (SSE)", PORT)
    mcp.run(transport="sse", host="0.0.0.0", port=PORT)


if __name__ == "__main__":
    main()


