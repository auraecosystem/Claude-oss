"""Optional Hugging Face Datasets ingestion."""
from typing import Any
from .format import write_jsonl
from .validate import validate_example

def ingest_huggingface(dataset_id: str, output: str, split: str = "train", config: str | None = None, limit: int | None = None) -> int:
    try:
        from datasets import load_dataset
    except ImportError as exc:
        raise RuntimeError("Install with pip install 'claude-oss[ingest]'") from exc
    dataset = load_dataset(dataset_id, config, split=split) if config else load_dataset(dataset_id, split=split)
    rows = []
    for index, row in enumerate(dataset):
        if limit is not None and index >= limit:
            break
        item = dict(row)
        errors = validate_example(item)
        if errors:
            raise ValueError(f"Dataset row {index} is not schema-compatible: {'; '.join(errors)}")
        item.setdefault("metadata", {})
        item["metadata"].setdefault("source_dataset", dataset_id)
        item["metadata"].setdefault("source_split", split)
        rows.append(item)
    if not rows:
        raise ValueError("No records were ingested")
    return write_jsonl(rows, output)
