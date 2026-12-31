"""Dataset profile and token-length analysis."""
from collections import Counter
from .format import read_jsonl, render_example

def analyze_file(path: str, tokenizer_name: str | None = None) -> dict:
    tokenizer = None
    if tokenizer_name:
        try:
            from transformers import AutoTokenizer
        except ImportError as exc:
            raise RuntimeError("Install with pip install 'claude-oss[train]'") from exc
        tokenizer = AutoTokenizer.from_pretrained(tokenizer_name, use_fast=True)
    lengths, languages, categories = [], Counter(), Counter()
    for item in read_jsonl(path):
        content = "\n".join(m["content"] for m in render_example(item)["messages"])
        lengths.append(len(tokenizer.encode(content, add_special_tokens=True)) if tokenizer else max(1, (len(content) + 3) // 4))
        languages[item.get("language", "unknown")] += 1
        categories[(item.get("metadata") or {}).get("category", "unspecified")] += 1
    values = sorted(lengths)
    def pct(p):
        return values[min(len(values)-1, int((len(values)-1)*p))] if values else 0
    return {"records": len(values), "tokenizer": tokenizer_name or "rough-char4-estimate",
            "min": min(values, default=0), "median": pct(.5), "p90": pct(.9), "p95": pct(.95),
            "max": max(values, default=0), "over_8192": sum(x > 8192 for x in values),
            "over_30000": sum(x > 30000 for x in values), "languages": dict(languages), "categories": dict(categories)}
