# Training and evaluation

## Pipeline

1. Check source license, terms, provenance, and privacy.
2. Ingest schema-compatible data (optional Hugging Face integration).
3. Validate, deduplicate, then split.
4. Review heuristic quality scores and token-length percentiles.
5. Train only on the train split; preserve validation/test holdouts.
6. Evaluate held-out predictions and record reproducibility metadata.

## Commands

Install ingestion extras:

```bash
pip install -e '.[ingest,dev]'
claude-oss ingest-hf ORGANIZATION/DATASET --split train --output data/raw/import.jsonl
claude-oss validate data/raw/import.jsonl
claude-oss deduplicate data/raw/import.jsonl --output data/processed/unique.jsonl
claude-oss split data/processed/unique.jsonl --output-dir data/processed/splits
claude-oss quality data/processed/unique.jsonl --output data/processed/quality.json
claude-oss analyze data/processed/unique.jsonl --tokenizer MODEL_ID
```

Install training extras and explicitly select a compatible, licensed model:

```bash
pip install -e '.[train,dev]'
claude-oss train data/processed/splits/train.jsonl --model MODEL_ID --output-dir artifacts/run-001
claude-oss evaluate data/processed/predictions.jsonl
```

The trainer uses Transformers Trainer with optional PEFT LoRA. Model architecture and LoRA
target-module compatibility vary. Review the model license, revision, context limit, remote-code
requirements, and hardware fit. trust_remote_code is disabled by default.

Exact-match evaluation is a strict baseline, not semantic accuracy. Quality scoring is a
transparent triage heuristic, not a truth detector. Tokenizer-free length estimates are rough;
use the selected model tokenizer for context-window analysis.

Record model/tokenizer revisions, package versions, dataset revision, split seed, hardware,
training arguments, and evaluation-set identity. Never publish private data, credentials,
unlicensed corpora, or held-out answers.
