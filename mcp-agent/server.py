import pathlib
import re
from urllib.parse import quote

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notes-and-github")
NOTES = pathlib.Path(__file__).parent / "notes"


@mcp.tool()
def search_notes(query: str) -> str:
    """Search my markdown notes for a keyword. Returns matching lines with file names."""
    if not query.strip():
        return "Query must not be empty."
    hits = [
        f"{file.name}: {line.strip()}"
        for file in sorted(NOTES.glob("*.md"))
        for line in file.read_text(encoding="utf-8").splitlines()
        if query.casefold() in line.casefold()
    ]
    return "\n".join(hits[:15]) or "No matches."


@mcp.tool()
def read_github_file(repo: str, path: str = "README.md") -> str:
    """Read a file from a public GitHub repo, for example repo='rasbt/LLMs-from-scratch'."""
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        return "Invalid repository; expected owner/repository."
    path_parts = path.split("/")
    if (
        not path
        or path.startswith("/")
        or "\\" in path
        or any(part in {"", ".", ".."} for part in path_parts)
        or any(not re.fullmatch(r"[A-Za-z0-9_.-]+", part) for part in path_parts)
    ):
        return "Invalid file path."

    encoded_path = "/".join(quote(part, safe="") for part in path_parts)
    url = f"https://raw.githubusercontent.com/{repo}/HEAD/{encoded_path}"
    response = httpx.get(url, timeout=15, follow_redirects=True)
    if response.status_code != 200:
        return f"Error {response.status_code}"
    return response.text[:6000]


if __name__ == "__main__":
    mcp.run(transport="stdio")
