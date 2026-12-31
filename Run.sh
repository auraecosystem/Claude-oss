pip install datasets
pip install -e '.[ingest,dev]'
claude-oss ingest-hf qubuhub
/DATASET --split train --output data/raw/import.jsonl
claude-oss validate data/raw/import.jsonl
claude-oss deduplicate data/raw/import.jsonl --output data/processed/unique.jsonl
claude-oss split data/processed/unique.jsonl --output-dir data/processed/splits
claude-oss quality data/processed/unique.jsonl --output data/processed/quality.json
claude-oss analyze data/processed/unique.jsonl --tokenizer MODEL_ID
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
claude-oss validate examples/sample.ru.jsonl
claude-oss format examples/sample.ru.jsonl   --output data/processed/formatted.jsonl
pytest
pip install -e '.[ingest,dev]'
pip install datasets
# Import a dataset you are authorized to use.
claude-oss ingest-hf ORGANIZATION/DATASET   --split train   --output data/raw/import.jsonl

# Validate and deduplicate.
claude-oss validate data/raw/import.jsonl
claude-oss deduplicate data/raw/import.jsonl   --output data/processed/unique.jsonl

# Create reproducible splits.
claude-oss split data/processed/unique.jsonl   --output-dir data/processed/splits   --validation-ratio 0.05   --seed 42

# Review quality and sequence lengths.
claude-oss quality data/processed/unique.jsonl   --output data/processed/quality.json

claude-oss analyze data/processed/unique.jsonl   --tokenizer MODEL_ID
