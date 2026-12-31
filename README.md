# Claude OSS — Reasoning Dataset & Training Framework

An open framework for curating, validating, formatting, and training on long-form reasoning examples. The initial profile targets Russian-language, code-assisted reasoning inspired by the Helio Reasoning 50K concept.

> **Dataset status:** scaffold only. This repository does not contain 50,000 examples, verified Claude-generated data, or benchmark results.

## Capabilities

- Schema validation and SFT formatting.
- Optional Hugging Face dataset ingestion.
- Deterministic content deduplication and train/validation splitting.
- Explainable quality triage and tokenizer-based length profiling.
- Optional Transformers + PEFT LoRA supervised fine-tuning.
- Evaluation of supplied held-out predictions.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
claude-oss validate examples/sample.ru.jsonl
claude-oss format examples/sample.ru.jsonl --output data/processed/formatted.jsonl
pytest
```

## Full pipeline

```bash
pip install -e '.[ingest,dev]'
claude-oss ingest-hf ORGANIZATION/DATASET --split train --output data/raw/import.jsonl
claude-oss validate data/raw/import.jsonl
claude-oss deduplicate data/raw/import.jsonl --output data/processed/unique.jsonl
claude-oss split data/processed/unique.jsonl --output-dir data/processed/splits --validation-ratio 0.05 --seed 42
claude-oss quality data/processed/unique.jsonl --output data/processed/quality.json
claude-oss analyze data/processed/unique.jsonl --tokenizer MODEL_ID
```

Training and evaluation:

```bash
pip install -e '.[train,dev]'
claude-oss train data/processed/splits/train.jsonl --model MODEL_ID --output-dir artifacts/run-001
claude-oss evaluate data/processed/predictions.jsonl
```

See [docs/TRAINING.md](docs/TRAINING.md) for details and limitations.

## Governance

Check source rights and privacy before ingestion or redistribution. Deduplicate before splitting.
Keep validation/test data out of training. Do not commit secrets, private records, or model
weights. Record dataset/model revisions, package versions, hardware, seed, and evaluation
identity. The format stores concise plans and observable evidence; it does not require hidden
chain-of-thought disclosure.

## License

Code: MIT. Dataset files retain their own licenses; see [data/README.md](data/README.md).
