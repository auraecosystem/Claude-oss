import json

import pytest

from claude_oss.format import render_example, write_jsonl
from claude_oss.split import split_file
from claude_oss.validate import validate_example, validate_file


VALID = {
    "id": "ex-1",
    "language": "ru",
    "task": "Решите задачу.",
    "plan": ["Проверить условие."],
    "actions": [{"type": "note", "content": "Выполнить проверку."}],
    "observations": ["Получен результат."],
    "verification": ["Результат соответствует условию."],
    "answer": "Ответ.",
    "metadata": {"category": "test"},
}


def test_valid_example_passes():
    assert validate_example(VALID) == []


def test_missing_answer_fails():
    item = dict(VALID)
    del item["answer"]
    assert any("answer" in error for error in validate_example(item))


def test_invalid_action_fails():
    item = dict(VALID)
    item["actions"] = [{"type": "unknown", "content": "x"}]
    assert any("actions[0].type" in error for error in validate_example(item))


def test_render_creates_user_and_assistant_messages():
    rendered = render_example(VALID)
    assert [message["role"] for message in rendered["messages"]] == ["user", "assistant"]
    assert "Verification:" in rendered["messages"][1]["content"]
    assert rendered["messages"][1]["content"].endswith("Ответ.")


def test_validate_file_detects_duplicate_ids(tmp_path):
    path = tmp_path / "data.jsonl"
    path.write_text(json.dumps(VALID) + "\n" + json.dumps(VALID) + "\n", encoding="utf-8")
    count, errors = validate_file(path)
    assert count == 2
    assert any("duplicate id" in error for error in errors)


def test_split_is_deterministic(tmp_path):
    source = tmp_path / "data.jsonl"
    rows = [dict(VALID, id=f"ex-{i}") for i in range(20)]
    write_jsonl(rows, source)
    first = tmp_path / "first"
    second = tmp_path / "second"
    split_file(source, first, 0.2, 42)
    split_file(source, second, 0.2, 42)
    assert (first / "train.jsonl").read_text() == (second / "train.jsonl").read_text()
    assert (first / "validation.jsonl").read_text() == (second / "validation.jsonl").read_text()


def test_split_rejects_invalid_ratio(tmp_path):
    source = tmp_path / "data.jsonl"
    write_jsonl([VALID, dict(VALID, id="ex-2")], source)
    with pytest.raises(ValueError):
        split_file(source, tmp_path / "out", 1.0)
