"""Command-line interface."""

from __future__ import annotations

import argparse
import sys

from .format import format_file
from .split import split_file
from .validate import validate_file


def main() -> None:
    parser = argparse.ArgumentParser(prog="claude-oss")
    commands = parser.add_subparsers(dest="command", required=True)

    validate = commands.add_parser("validate", help="validate a structured JSONL dataset")
    validate.add_argument("source")

    formatter = commands.add_parser("format", help="format structured records for SFT")
    formatter.add_argument("source")
    formatter.add_argument("--output", required=True)

    splitter = commands.add_parser("split", help="create deterministic train/validation splits")
    splitter.add_argument("source")
    splitter.add_argument("--output-dir", required=True)
    splitter.add_argument("--validation-ratio", type=float, default=0.05)
    splitter.add_argument("--seed", type=int, default=42)

    args = parser.parse_args()
    if args.command == "validate":
        count, errors = validate_file(args.source)
        print(f"Records checked: {count}")
        if errors:
            print("\n".join(errors), file=sys.stderr)
            raise SystemExit(1)
        print("Validation passed.")
    elif args.command == "format":
        print(f"Formatted {format_file(args.source, args.output)} records.")
    elif args.command == "split":
        train, validation = split_file(
            args.source, args.output_dir, args.validation_ratio, args.seed
        )
        print(f"Train: {train}; validation: {validation}")


if __name__ == "__main__":
    main()
