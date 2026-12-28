import argparse
import asyncio
import json
import pathlib

from agent import run_agent

HERE = pathlib.Path(__file__).resolve().parent


async def evaluate(limit: int | None, delay: float) -> None:
    tasks = [
        json.loads(line)
        for line in (HERE / "tasks.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if limit is not None:
        tasks = tasks[:limit]
    tool_correct = 0
    answer_correct = 0
    for index, task in enumerate(tasks):
        answer, used_tools = await run_agent(task["question"])
        selected_correct = used_tools == [task["expected_tool"]]
        content_correct = task["expected_answer_contains"].casefold() in answer.casefold()
        tool_correct += selected_correct
        answer_correct += content_correct
        print(
            f'{index + 1}/{len(tasks)} tool={"correct" if selected_correct else "wrong"} '
            f'answer={"correct" if content_correct else "wrong"}'
        )
        if index + 1 < len(tasks):
            await asyncio.sleep(delay)
    print(f"Correct tool selections: {tool_correct}/{len(tasks)}")
    print(f"Correct final answers (required phrase present): {answer_correct}/{len(tasks)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate the MCP agent on tasks.jsonl.")
    parser.add_argument("--limit", type=int, help="Run only the first N tasks.")
    parser.add_argument(
        "--delay",
        type=float,
        default=2.0,
        help="Seconds to wait between tasks (default: 2).",
    )
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.delay < 0:
        parser.error("--delay must not be negative")
    asyncio.run(evaluate(args.limit, args.delay))


if __name__ == "__main__":
    main()
