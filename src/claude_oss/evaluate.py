"""Evaluate externally supplied predictions; this module does not run inference."""
import json
import re
from pathlib import Path

def _norm(value: str) -> str:
    return re.sub(r"\\s+", " ", value.casefold()).strip()

def evaluate_predictions(path: str) -> dict:
    total = correct = verified = 0
    with Path(path).open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            if not isinstance(row.get("answer"), str) or not isinstance(row.get("prediction"), str):
                raise ValueError(f"line {number}: answer and prediction must be strings")
            total += 1
            correct += _norm(row["answer"]) == _norm(row["prediction"])
            verified += row.get("verification_pass") is True
    return {"examples": total, "exact_match": correct / total if total else 0.0,
            "verification_pass_rate": verified / total if total else 0.0,
            "metric_note": "Exact match is a strict baseline, not semantic accuracy."}
