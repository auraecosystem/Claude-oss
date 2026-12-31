"""Deterministic JSONL splitting."""

from __future__ import annotations

import random
from pathlib import Path

from .format import read_jsonl, write_jsonl


def split_file(
    source: str | Path,
    output_dir: str | Path,
    validation_ratio: float = 0.05,
    seed: int = 42,
) -> tuple[int, int]:
    if not 0 < validation_ratio < 1:
        raise ValueError("validation_ratio must be between 0 and 1")
    records = list(read_jsonl(source))
    if len(records) < 2:
        raise ValueError("at least two records are required to create splits")
    random.Random(seed).shuffle(records)
    validation_count = max(1, round(len(records) * validation_ratio))
    validation = records[:validation_count]
    train = records[validation_count:]
    output = Path(output_dir)
    write_jsonl(train, output / "train.jsonl")
    write_jsonl(validation, output / "validation.jsonl")
    return len(train), len(validation)
