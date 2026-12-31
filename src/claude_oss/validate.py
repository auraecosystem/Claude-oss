"""Validation for structured reasoning JSONL datasets."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REQUIRED = {"id", "language", "task", "answer"}
OPTIONAL = {"plan", "actions", "observations", "verification", "metadata"}
SUPPORTED_ACTION_TYPES = {"tool", "code", "command", "note"}


def validate_example(item: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(item, dict):
        return ["record must be a JSON object"]
    missing = REQUIRED - item.keys()
    if missing:
        errors.append("missing required fields: " + ", ".join(sorted(missing)))
    unknown = item.keys() - REQUIRED - OPTIONAL
    if unknown:
        errors.append("unknown fields: " + ", ".join(sorted(unknown)))
    for field in ("id", "language", "task", "answer"):
        if field in item and (not isinstance(item[field], str) or not item[field].strip()):
            errors.append(f"{field} must be a non-empty string")
    for field in ("plan", "observations", "verification"):
        if field in item and (
            not isinstance(item[field], list)
            or any(not isinstance(value, str) or not value.strip() for value in item[field])
        ):
            errors.append(f"{field} must be an array of non-empty strings")
    if "actions" in item:
        if not isinstance(item["actions"], list):
            errors.append("actions must be an array")
        else:
            for index, action in enumerate(item["actions"]):
                if not isinstance(action, dict):
                    errors.append(f"actions[{index}] must be an object")
                    continue
                if action.get("type") not in SUPPORTED_ACTION_TYPES:
                    errors.append(f"actions[{index}].type must be one of {sorted(SUPPORTED_ACTION_TYPES)}")
                if not isinstance(action.get("content"), str) or not action["content"].strip():
                    errors.append(f"actions[{index}].content must be a non-empty string")
    if "metadata" in item and not isinstance(item["metadata"], dict):
        errors.append("metadata must be an object")
    return errors


def validate_file(path: str | Path) -> tuple[int, list[str]]:
    count = 0
    errors: list[str] = []
    seen_ids: set[str] = set()
    with Path(path).open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            count += 1
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_number}: invalid JSON: {exc.msg}")
                continue
            for error in validate_example(item):
                errors.append(f"line {line_number}: {error}")
            if isinstance(item, dict) and isinstance(item.get("id"), str):
                if item["id"] in seen_ids:
                    errors.append(f"line {line_number}: duplicate id {item['id']!r}")
                seen_ids.add(item["id"])
    if count == 0:
        errors.append("dataset contains no records")
    return count, errors
