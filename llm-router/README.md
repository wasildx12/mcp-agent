# LLM Router

A small model-routing project built on the shared client in [`common/llm.py`](../common/llm.py). `SMALL` and `BIG` centralize the model IDs used across projects.

The AI Studio `Default Gemini Project` showed both models on its Free tier on December 28, 2026: `gemini-3.5-flash-lite` at 500 requests/day and `gemini-3.8-flash` at 20 requests/day. Quotas can change; verify them again before running tests. If a model is no longer available on the free tier, choose the closest free-tier model and update the constants in `common/llm.py`.
