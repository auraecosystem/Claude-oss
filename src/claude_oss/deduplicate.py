"""Content-aware deterministic JSONL deduplication."""
import hashlib
import re
from pathlib import Path
from .format import read_jsonl, write_jsonl

def _normalise(value: str) -> str:
    return re.sub(r"\\s+", " ", value.casefold()).strip()

def fingerprint(record: dict) -> str:
    payload = "\n".join(_normalise(str(record.get(k, ""))) for k in ("language", "task", "answer"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

def deduplicate_file(source: str | Path, output: str | Path) -> tuple[int, int]:
    seen, unique, total = set(), [], 0
    for record in read_jsonl(source):
        total += 1
        key = fingerprint(record)
        if key not in seen:
            seen.add(key)
            unique.append(record)
    write_jsonl(unique, output)
    return total, len(unique)
