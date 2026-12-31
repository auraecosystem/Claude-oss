import json
from claude_oss.deduplicate import deduplicate_file
from claude_oss.quality import score_example, score_records
from claude_oss.analyze import analyze_file
from claude_oss.evaluate import evaluate_predictions

def row(identifier="a", task="Question", answer="Answer"):
    return {"id": identifier, "language": "en", "task": task, "answer": answer,
            "plan": ["Compare"], "verification": ["Checked"]}

def test_deduplicate_normalizes_content(tmp_path):
    source, output = tmp_path / "in.jsonl", tmp_path / "out.jsonl"
    source.write_text("\n".join(json.dumps(x) for x in [row(), row("b", " question ", " answer ")]) + "\n")
    assert deduplicate_file(source, output) == (2, 1)

def test_quality_is_explainable():
    result = score_example(row())
    assert result["score"] == 1.0 and result["checks"]["has_verification"]

def test_quality_empty_summary():
    assert score_records([])["records"] == 0

def test_analyzer_labels_approximation(tmp_path):
    source = tmp_path / "data.jsonl"
    source.write_text(json.dumps(row()) + "\n")
    result = analyze_file(str(source))
    assert result["records"] == 1 and result["tokenizer"] == "rough-char4-estimate"

def test_evaluation_exact_match(tmp_path):
    source = tmp_path / "predictions.jsonl"
    source.write_text(json.dumps({"answer":"Yes","prediction":" yes ","verification_pass":True}) + "\n")
    result = evaluate_predictions(str(source))
    assert result["exact_match"] == 1.0 and result["verification_pass_rate"] == 1.0
