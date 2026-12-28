# LLM Router

A small model-routing project built on the shared client in [`common/llm.py`](../common/llm.py). `SMALL` and `BIG` centralize the model IDs used across projects.

Confirm both model IDs are available on your AI Studio free tier and note their current requests-per-day limits before running tests. If needed, choose the closest free-tier model and update the constants in `common/llm.py`.
