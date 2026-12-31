# Install
pip install -e '.[ingest,dev]'

# Import
claude-oss ingest-hf web4app/DATASET \
  --split train \
  --output data/raw/import.jsonl

# Validate and clean
claude-oss validate data/raw/import.jsonl

claude-oss deduplicate data/raw/import.jsonl \
  --output data/processed/unique.jsonl

# Split
claude-oss split data/processed/unique.jsonl \
  --output-dir data/processed/splits

# Analyze
claude-oss quality data/processed/unique.jsonl \
  --output data/processed/quality.json

claude-oss analyze data/processed/unique.jsonl \
  --tokenizer MODEL_ID

# Train
pip install -e '.[train,dev]'

claude-oss train data/processed/splits/train.jsonl \
  --model MODEL_ID \
  --output-dir artifacts/run-001

# Evaluate
claude-oss evaluate data/processed/predictions.jsonl
