"""Command-line interface."""
import argparse
import json
from pathlib import Path
import sys
from .format import format_file
from .split import split_file
from .validate import validate_file
from .ingest import ingest_huggingface
from .deduplicate import deduplicate_file
from .quality import score_records
from .analyze import analyze_file
from .train import train_sft
from .evaluate import evaluate_predictions
from .format import read_jsonl

def main() -> None:
    parser = argparse.ArgumentParser(prog="claude-oss")
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("validate"); p.add_argument("source")
    p = commands.add_parser("format"); p.add_argument("source"); p.add_argument("--output", required=True)
    p = commands.add_parser("split"); p.add_argument("source"); p.add_argument("--output-dir", required=True); p.add_argument("--validation-ratio", type=float, default=.05); p.add_argument("--seed", type=int, default=42)
    p = commands.add_parser("ingest-hf"); p.add_argument("dataset_id"); p.add_argument("--split", default="train"); p.add_argument("--config"); p.add_argument("--limit", type=int); p.add_argument("--output", required=True)
    p = commands.add_parser("deduplicate"); p.add_argument("source"); p.add_argument("--output", required=True)
    p = commands.add_parser("quality"); p.add_argument("source"); p.add_argument("--output", required=True)
    p = commands.add_parser("analyze"); p.add_argument("source"); p.add_argument("--tokenizer")
    p = commands.add_parser("train"); p.add_argument("source"); p.add_argument("--model", required=True); p.add_argument("--output-dir", required=True); p.add_argument("--max-length", type=int, default=8192); p.add_argument("--epochs", type=float, default=1); p.add_argument("--learning-rate", type=float, default=2e-5); p.add_argument("--batch-size", type=int, default=1); p.add_argument("--gradient-accumulation-steps", type=int, default=8); p.add_argument("--no-lora", action="store_true"); p.add_argument("--trust-remote-code", action="store_true")
    p = commands.add_parser("evaluate"); p.add_argument("source")
    args = parser.parse_args()
    if args.command == "validate":
        count, errors = validate_file(args.source); print(f"Records checked: {count}")
        if errors: print("\n".join(errors), file=sys.stderr); raise SystemExit(1)
        print("Validation passed.")
    elif args.command == "format": print(f"Formatted {format_file(args.source, args.output)} records.")
    elif args.command == "split":
        train_count, val_count = split_file(args.source, args.output_dir, args.validation_ratio, args.seed)
        print(f"Train: {train_count}; validation: {val_count}")
    elif args.command == "ingest-hf": print(f"Ingested {ingest_huggingface(args.dataset_id, args.output, args.split, args.config, args.limit)} records.")
    elif args.command == "deduplicate":
        total, unique = deduplicate_file(args.source, args.output); print(f"Unique: {unique}; removed: {total-unique}")
    elif args.command == "quality":
        report = score_records(list(read_jsonl(args.source))); Path(args.output).parent.mkdir(parents=True, exist_ok=True); Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8"); print(f"Scored {report['records']} records; flagged {report['flagged']}.")
    elif args.command == "analyze": print(json.dumps(analyze_file(args.source, args.tokenizer), ensure_ascii=False, indent=2))
    elif args.command == "train":
        print(f"Saved model to {train_sft(args.source, args.model, args.output_dir, args.max_length, args.epochs, args.learning_rate, args.batch_size, args.gradient_accumulation_steps, not args.no_lora, args.trust_remote_code)}")
    elif args.command == "evaluate": print(json.dumps(evaluate_predictions(args.source), indent=2))

if __name__ == "__main__":
    main()
