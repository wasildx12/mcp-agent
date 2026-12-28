import os
import pathlib
import sys
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

HERE = pathlib.Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
load_dotenv(HERE.parent / ".env")

from agent import run_agent

app = FastAPI(title="Fieldnotes MCP Agent")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")


class ConversationMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    history: list[ConversationMessage] = Field(default_factory=list, max_length=12)


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(HERE / "static" / "index.html")


@app.get("/api/health")
async def health() -> dict[str, object]:
    return {
        "status": "ok",
        "api_key_configured": bool(os.environ.get("GEMINI_API_KEY")),
    }


@app.post("/api/chat")
async def chat(request: ChatRequest) -> dict[str, object]:
    if not os.environ.get("GEMINI_API_KEY"):
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY is not set. Add it to the repository-root .env file.",
        )
    answer, tools_used = await run_agent(
        request.question,
        [message.model_dump() for message in request.history],
    )
    return {"answer": answer, "tools_used": tools_used}
