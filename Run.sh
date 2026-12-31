python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'

claude-oss validate examples/sample.ru.jsonl
claude-oss format examples/sample.ru.jsonl   --output data/processed/formatted.jsonl

pytest
