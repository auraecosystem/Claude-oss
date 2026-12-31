# Claude OSS — Reasoning Dataset & Training Framework

An open, reproducible framework for curating, validating, formatting, and training on long-form reasoning examples. The initial profile targets Russian-language, code-assisted reasoning inspired by the Helio Reasoning 50K dataset concept.

> **Dataset status:** framework scaffold. This repository does not currently contain 50,000 examples, verified Claude-generated data, or benchmark results. Add only data for which you have the rights to use and redistribute it.

## Goals

- Define a consistent, auditable conversation schema.
- Preserve task, plan, actions, code, observations, verification, and final answer as separate fields.
- Validate JSONL datasets before training.
- Create deterministic train/validation splits.
- Format examples for supervised fine-tuning (SFT).
- Keep provenance, licensing, and evaluation claims explicit.

## Reasoning representation

This project intentionally does not require hidden chain-of-thought disclosure. Use concise explanations and observable evidence:

1. **Task** — the user request and constraints.
2. **Plan** — a short, high-level approach.
3. **Actions** — tool calls, code, or concrete steps.
4. **Observations** — outputs and evidence returned by those actions.
5. **Verification** — tests, calculations, checks, and their results.
6. **Answer** — the user-facing conclusion.

## Repository layout

```text
.
├── configs/
│   └── reasoning.yaml
├── data/
│   ├── README.md
│   ├── raw/.gitkeep
│   └── processed/.gitkeep
├── examples/
│   └── sample.ru.jsonl
├── schemas/
│   └── example.schema.json
├── src/claude_oss/
│   ├── __init__.py
│   ├── format.py
│   ├── split.py
│   └── validate.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
└── pyproject.toml
```

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Validate a JSONL file:

```bash
claude-oss validate examples/sample.ru.jsonl
```

Format it for SFT:

```bash
claude-oss format examples/sample.ru.jsonl --output data/processed/train.jsonl
```

Create deterministic splits:

```bash
claude-oss split data/processed/train.jsonl --output-dir data/processed/splits --validation-ratio 0.05 --seed 42
```

Run tests:

```bash
pytest
```

## Data format

Each JSONL line is one example. See [schemas/example.schema.json](schemas/example.schema.json) and [examples/sample.ru.jsonl](examples/sample.ru.jsonl).

Required fields: `id`, `language`, `task`, `answer`.

Optional structured fields: `plan`, `actions`, `observations`, `verification`, `metadata`.

Example:

```json
{
  "id": "ru-math-0001",
  "language": "ru",
  "task": "Сравните числа 9.11 и 9.9.",
  "plan": ["Привести числа к одинаковому количеству десятичных знаков."],
  "actions": [],
  "observations": ["9.11 = 9.11; 9.9 = 9.90."],
  "verification": ["90 сотых больше 11 сотых."],
  "answer": "Число 9.9 больше, чем 9.11.",
  "metadata": {"category": "mathematics", "source": "authored-example"}
}
```

## Dataset governance

- Do not claim a source model, dataset size, benchmark score, or verification status without evidence.
- Record source, license, and transformation history in metadata or a dataset card.
- Exclude secrets, personal data, and copyrighted material without redistribution rights.
- Deduplicate before splitting to prevent train/validation leakage.
- Keep validation and test sets out of training.
- Evaluate on held-out tasks and publish reproducible commands and environment details.

## Training

This repository provides data preparation first. Model-specific SFT integrations should be added as optional modules and pinned to tested versions. Do not assume a model's context window supports 30K-token samples; configure and validate sequence length against the actual model.

## License

Code: MIT. Dataset files retain their own licenses; see [data/README.md](data/README.md). A repository code license does not automatically license contributed datasets.
