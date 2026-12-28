# AI Engineering Portfolio

A compact portfolio repo with three projects: an MCP agent, text-to-SQL, and an LLM router. Each project has its own README and shares the Gemini/OpenAI-compatible client in [`common/llm.py`](common/llm.py).

## Projects

- [MCP-powered notes and GitHub agent](mcp-agent/README.md)
- [Text-to-SQL](text-to-sql/README.md)
- [LLM router](llm-router/README.md)

## Setup

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Set `GEMINI_API_KEY` in the ignored local `.env` file. Never commit `.env` or use real company data with a free-tier key; use sample datasets such as Chinook.

## Free-tier usage

For the `Default Gemini Project` (Free tier), AI Studio showed these limits on December 28, 2026:

| Model | Requests per day |
| --- | ---: |
| `gemini-3.5-flash-lite` | 500 |
| `gemini-3.8-flash` | 20 |

Quotas can change, so recheck AI Studio before running experiments. Keep test batches small and add a short delay between API requests.
