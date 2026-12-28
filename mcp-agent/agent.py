import asyncio
import json
import pathlib
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = pathlib.Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
from common.llm import BIG, chat


async def run_agent(question: str) -> tuple[str, list[str]]:
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(HERE / "server.py")],
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema,
                    },
                }
                for tool in (await session.list_tools()).tools
            ]
            messages = [
                {
                    "role": "system",
                    "content": "Use the tools when they help. Answer briefly.",
                },
                {"role": "user", "content": question},
            ]
            used_tools = []
            for _ in range(5):
                message = chat(BIG, messages, tools=tools).choices[0].message
                if not message.tool_calls:
                    return message.content or "", used_tools
                messages.append(message.model_dump(exclude_none=True))
                for call in message.tool_calls:
                    used_tools.append(call.function.name)
                    result = await session.call_tool(
                        call.function.name,
                        json.loads(call.function.arguments),
                    )
                    content = "\n".join(
                        item.text
                        for item in result.content
                        if hasattr(item, "text")
                    )
                    messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": call.id,
                            "content": content,
                        }
                    )
            return "Stopped after 5 steps.", used_tools


async def ask(question: str) -> str:
    answer, _ = await run_agent(question)
    return answer


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python agent.py "your question"')
    print(asyncio.run(ask(sys.argv[1])))
