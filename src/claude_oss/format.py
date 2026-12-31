"""Convert structured examples into chat-style SFT records."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable


def render_example(example: dict[str, Any]) -> dict[str, Any]:
    """Render one structured example as a user/assistant conversation.

    The assistant message contains a concise, inspectable rationale and
    evidence—not a request for hidden chain-of-thought.
    """
    sections: list[str] = []
    if example.get("plan"):
        sections.append("Plan:\n" + "\n".join(f"- {item}" for item in example["plan"]))
    if example.get("actions"):
        rendered = []
        for action in example["actions"]:
            kind = action.get("type", "action")
            detail = action.get("content", "")
            rendered.append(f"- [{kind}] {detail}".rstrip())
        sections.append("Actions:\n" + "\n".join(rendered))
    if example.get("observations"):
        sections.append("Observations:\n" + "\n".join(f"- {item}" for item in example["observations"]))
    if example.get("verification"):
        sections.append("Verification:\n" + "\n".join(f"- {item}" for item in example["verification"]))
    sections.append("Answer:\n" + example["answer"])

    return {
        "id": example["id"],
        "language": example["language"],
        "messages": [
            {"role": "user", "content": example["task"]},
            {"role": "assistant", "content": "\n\n".join(sections)},
        ],
    }


def read_jsonl(path: str | Path) -> Iterable[dict[str, Any]]:
    with Path(path).open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc


def write_jsonl(records: Iterable[dict[str, Any]], path: str | Path) -> int:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
    return count


def format_file(source: str | Path, output: str | Path) -> int:
    return write_jsonl((render_example(item) for item in read_jsonl(source)), output)
