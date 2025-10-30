# Coordinator MCP в†’ Zapier (Railway)

Remote MCP server that forwards tasks to a Zapier webhook.

## Env
- ZAPIER_WEBHOOK (required)
- PORT (optional, defaults to 8000; Railway sets $PORT)

## Local run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ZAPIER_WEBHOOK="https://hooks.zapier.com/hooks/catch/..."
python main.py
```

MCP connector URL on Railway ends with `/sse/`.

Example ChatGPT config:
- server_label: Coordinator
- server_url: https://<railway-domain>/sse/
- allowed_tools: ["delegate"]
- require_approval: "never"

Example payload via tool:
```json
{
  "content": "СЃРґРµР»Р°С‚СЊ Р°С„РёС€Сѓ РЅР° РїСЏС‚РЅРёС†Сѓ Рё РѕР±РЅРѕРІРёС‚СЊ РјРµРЅСЋ Р±СѓСЂРіРµСЂРѕРІ",
  "priority": "high",
  "tags": "design, marketing",
  "meta": {"deadline": "2025-10-31"}
}
```
