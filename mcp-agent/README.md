# MCP Notes and GitHub Agent

One MCP server, two tools, and two clients: a Python agent using the shared Gemini client and Claude Desktop. The server stays the same for both clients.

## Web interface

Run the local web app from the repository root:

```powershell
.\.venv\Scripts\python.exe -m uvicorn web:app --app-dir mcp-agent --reload
```

Open `http://127.0.0.1:8000`. The responsive UI includes example prompts, chat history, tool-call indicators, and setup status. If the Gemini key is unset, the interface still loads and explains how to configure it; add the key to the root `.env` file and restart the app. The web service is intended for local use.

## Setup

From the repository root, install the shared dependencies (including `httpx`) and set `GEMINI_API_KEY` in the ignored root `.env` file. The MCP SDK is pinned to `mcp[cli]>=1.27,<2`, which uses `FastMCP`.

## Tools and notes

- `search_notes` searches the seven Markdown files in `notes/`.
- `read_github_file` reads a file from a public GitHub repository.

Both tools are read-only. The GitHub tool validates repository and path inputs and returns at most 6,000 characters.
Note searches run locally, but matching note lines are sent to Gemini as tool output. Use public or synthetic notes only; do not send private or company data.

## Test with MCP Inspector

Install `uv` into the shared virtual environment, then run this from `mcp-agent/` in PowerShell:

```powershell
..\.venv\Scripts\python.exe -m pip install uv
$env:PATH = (Resolve-Path ..\.venv\Scripts).Path + ';' + $env:PATH
mcp dev --with "mcp[cli]>=1.27,<2" server.py
```

The Inspector connects to the server and lists both tools. Call `search_notes` with `query=chunk size` and `read_github_file` with `repo=rasbt/LLMs-from-scratch`, `path=README.md`. The expected results contain the RAG chunk guidance and the public project's README.

## Run the agent

From `mcp-agent/`:

```powershell
..\.venv\Scripts\python.exe agent.py "What does my note on RAG say about chunk size?"
..\.venv\Scripts\python.exe agent.py "Summarise the README of rasbt/LLMs-from-scratch"
```

The agent connects over stdio, exposes the server's MCP tools to the model, and stops after at most five tool-call rounds.

## Claude Desktop

Add the same server to Claude Desktop's `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "notes-and-github": {
      "command": "C:\\Users\\Wasil\\Desktop\\mcp-aen\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\Users\\Wasil\\Desktop\\mcp-aen\\mcp-agent\\server.py"
      ]
    }
  }
}
```

This path is specific to the current workspace; replace it if the repo is elsewhere. Save the config and restart Claude Desktop. Ask it the same two questions as above. The config starts the exact same `server.py`; no client-specific server changes are needed. Claude Desktop is not installed in this environment, so this client setup and its requested screen capture remain unverified.

## Evaluation

`tasks.jsonl` has 15 questions with an expected tool and an expected answer phrase. Run from this directory after configuring the API key:

```powershell
..\.venv\Scripts\python.exe evaluate.py --delay 2
```

The evaluator reports tool-selection accuracy and final-answer accuracy separately. A tool selection counts only when the expected tool is the sole tool called; an answer counts when the required phrase is present. These are reproducible automatic checks, not a human quality rating. Use `--limit N` for smaller batches. **Benchmark not run yet:** `GEMINI_API_KEY` is not configured in this environment, so no accuracy figures are reported.
