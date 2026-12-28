# AI Engineering Portfolio

A compact portfolio repo with three projects: an MCP agent, text-to-SQL, and an LLM router. Each project has its own README and shares the Gemini/OpenAI-compatible client in [`common/llm.py`](common/llm.py).

## Setup

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Set `GEMINI_API_KEY` in the ignored local `.env` file. Never commit `.env` or use real company data with a free-tier key; use sample datasets such as Chinook.

## Free-tier usage

Check the current AI Studio rate limits for the models in `common/llm.py` before running experiments. Quotas can vary by model and account. Keep test batches small and add a short delay between API requests.
