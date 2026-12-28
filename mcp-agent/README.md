# MCP Agent

A Python agent project built around the Model Context Protocol. It shares the Gemini-compatible LLM client from [`common/llm.py`](../common/llm.py).

The shared dependencies pin the MCP Python SDK to `mcp[cli]>=1.27,<2`, which uses `FastMCP`. If upgrading to SDK v2, update code for the renamed server API.

Use synthetic or public sample data only. Free-tier usage may be subject to daily request limits.
