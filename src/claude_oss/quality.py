"""Transparent quality heuristics; expert review remains necessary."""
def score_example(item: dict) -> dict:
    checks = {
        "task_present": bool(str(item.get("task", "")).strip()),
        "answer_present": bool(str(item.get("answer", "")).strip()),
        "answer_not_copy_of_task": bool(item.get("answer")) and str(item.get("answer", "")).strip().casefold() != str(item.get("task", "")).strip().casefold(),
        "has_evidence_or_explanation": bool(item.get("plan") or item.get("observations") or item.get("verification")),
        "has_verification": bool(item.get("verification")),
    }
    passed = sum(checks.values())
    return {"id": item.get("id"), "score": round(passed / len(checks), 3), "checks": checks, "needs_review": passed < 4}

def score_records(records: list[dict]) -> dict:
    items = [score_example(row) for row in records]
    return {"records": len(items), "mean_score": round(sum(x["score"] for x in items) / len(items), 3) if items else 0.0,
            "flagged": sum(x["needs_review"] for x in items), "items": items}
