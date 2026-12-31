# Claude OSS — Helio Reasoning 50K RU Dataset and Training Framework

> English-language project documentation based on the supplied Russian dataset description.
>
> **Important provenance note:** Dataset size, source-model attribution, training results, benchmark scores, and related model claims below are reported by the original dataset description. They have not been independently verified by this repository. This repository is a tooling scaffold and does not currently contain the 50,000-example dataset.

<div align="center">

### High-Quality Russian Reasoning Dataset

**50,000 reported examples · Native Russian · 8K–30K tokens · Agentic, programmatic problem solving**

</div>

## Overview

Helio-Reasoning-50K-RU is described by its publisher as a synthetic reasoning dataset distilled from advanced Claude model families: Claude 4.5 Sonnet, Claude 4.5 Opus, and Claude 4.6 Opus.

According to the source description, each example contains a long-form solution of approximately 8,000–30,000 tokens and follows an agentic, programmatic approach to problem solving.

The dataset is presented as more than a collection of question-and-answer pairs. Its intended structure covers problem identification, planning, implementation, and verification. The goal is to teach models reusable problem-solving procedures rather than only answer patterns.

## Dataset summary

| Attribute | Reported value |
|---|---|
| Dataset name | Helio-Reasoning-50K-RU |
| Number of examples | 50,000 |
| Primary language | Russian |
| Example length | 8,000–30,000 tokens |
| Average example length | Approximately 15,000 tokens |
| Reported source models | Claude 4.5 Sonnet, Claude 4.5 Opus, Claude 4.6 Opus |
| Reasoning style | Step-by-step, agentic, programmatic |
| Data format | Multi-turn conversations |
| Dataset license | CC BY 4.0 (as stated in the source description) |
| Hugging Face dataset | [HelioAI/Helio-Reasoning-50K-RU](https://huggingface.co/datasets/HelioAI/Helio-Reasoning-50K-RU) |

## Reported model results

The original description says the dataset was used to train models in the Helio family:

- [Helio1-Ray-8B-Preview](https://huggingface.co/HelioAI/Helio1-Ray-8B-Preview) — agentic reasoning and code model.
- [Helio1-Spark-4B-Preview](https://huggingface.co/HelioAI/Helio1-Spark-4B-Preview) — compact reasoning model.

The following figures are reproduced from the supplied description. They are publisher-reported results, not independently reproduced benchmarks.

### Code and programmatic problem solving

| Benchmark | Base 8B | After training | Reported change |
|---|---:|---:|---:|
| LiveCodeBench 2408–2505 (Pass@1) | 73.3 | **79.4** | +8.3% |
| Aider-Polyglot (accuracy) | 71.6 | **78.2** | +9.2% |
| SWE Verified (resolved) | 57.6 | **63.1** | +9.5% |

### Mathematics using agentic programmatic solving

| Benchmark | Base 8B | After training | Reported change |
|---|---:|---:|---:|
| AIME 2024 (Pass@1) | 91.4 | **94.2** | +3.1% |
| AIME 2025 (Pass@1) | 87.5 | **91.8** | +4.9% |
| HMMT 2025 (Pass@1) | 79.4 | **85.1** | +7.2% |
| CNMO 2024 (Pass@1) | 86.9 | **90.3** | +3.9% |

### General benchmarks

| Benchmark | Base 8B | After training |
|---|---:|---:|
| MMLU-Pro (exact match) | 85.0 | 84.7 |
| GPQA-Diamond (Pass@1) | 81.0 | 80.4 |

The source describes these general benchmark results as showing no material degradation. The small decreases shown above should nevertheless be considered when evaluating the trade-offs.

## Reasoning format

The source describes a structured representation using `<reasoning>` and `<answer>` sections, with internal markers such as `[wrong]` and `[think]`.

A simplified illustration:

```text
<reasoning>
[wrong]
Identify a likely trap, ambiguity, or common mistake in the task.
[/wrong]

[think]
1. Parse the requirements.
2. Select an appropriate method.
3. Implement the solution.
4. Test the implementation against examples and edge cases.
5. Record the verification result.
[/think]
</reasoning>

<answer>
Provide the final answer, including an explanation or code where appropriate.
</answer>
```

This is a description of the dataset's published format, not a requirement to expose private model reasoning. For new data created in this repository, prefer concise, auditable plans, tool actions, observations, verification evidence, and final answers. Do not require hidden chain-of-thought traces.

### Example

**Task:** Compare 9.11 and 9.9.

```text
<reasoning>
[think]
The task is to compare two decimal numbers.

1. Align the decimal places: 9.11 and 9.90.
2. Compare the fractional parts: 90 hundredths is greater than 11 hundredths.
3. Therefore, 9.90 is greater than 9.11.
[/think]
</reasoning>

<answer>9.9 is greater than 9.11.</answer>
```

### Stages described by the publisher

1. **Error and trap identification (`[wrong]`):** identify likely misunderstandings, traps, or defects in the task.
2. **Structured problem solving (`[think]`):**
   - Analyze the task and extract requirements.
   - Select an approach, algorithm, and tools.
   - Implement clean, working code where appropriate.
   - Verify the result using tests and edge cases.
3. **Final response (`<answer>`):** provide a clear, structured answer.

## Example categories

The source description reports the following approximate distribution:

| Category | Reported share | Description |
|---|---:|---|
| Programmatic problem solving | ~35% | Problems ranging from arithmetic to olympiad-level tasks solved with code |
| Visual coding | ~20% | SVG graphics, HTML/CSS pages, interactive elements, and dashboards |
| Reasoning + code | ~25% | Logical problem solving supported by executable code |
| Architecture and design | ~10% | System design, patterns, trade-offs, and API design |
| Debugging and refactoring | ~10% | Bug finding, performance optimization, and production-code improvements |

## Programming languages and formats

The source description lists these technologies:

| Language or format | Reported representation | Typical tasks |
|---|---|---|
| Python | Very high | Algorithms, machine learning, APIs, asyncio, mathematics, and data analysis |
| HTML/CSS | Very high | Full pages, responsive layouts, animations, and modern CSS |
| SVG | Very high | Icons, diagrams, infographics, and visual compositions |
| JavaScript | Very high | DOM manipulation, Canvas, Web APIs, and interactive components |
| SQL | High | Complex queries, window functions, and query optimization |
| Bash/Shell | High | Automation, pipelines, and DevOps |
| TypeScript | High | Strict typing, generics, React, and Next.js |

## Reported sequence-length distribution

| Length | Reported share |
|---|---:|
| 8K–12K tokens | ~30% |
| 12K–18K tokens | ~40% |
| 18K–24K tokens | ~20% |
| 24K–30K tokens | ~10% |

These percentages are transcribed from the source description and have not been validated against the dataset files.

## Getting the dataset

The original dataset is listed on Hugging Face:

[HelioAI/Helio-Reasoning-50K-RU](https://huggingface.co/datasets/HelioAI/Helio-Reasoning-50K-RU)

Install the Datasets library:

```bash
pip install datasets
```

Load the dataset:

```python
from datasets import load_dataset

dataset = load_dataset("HelioAI/Helio-Reasoning-50K-RU")

# Inspect the first training example.
example = dataset["train"][0]
print(example)

# Print the number of training examples.
print(f"Training examples: {len(dataset['train'])}")
```

Check the dataset card and license on Hugging Face before using or redistributing its contents.

## Training example with Unsloth

The source description provides the following illustrative Unsloth and TRL workflow. Model availability, architecture compatibility, package APIs, hardware requirements, and license terms must be checked before running it.

Install the relevant packages in an appropriately configured environment:

```bash
pip install datasets unsloth trl
```

Example:

```python
from datasets import load_dataset
from unsloth import FastLanguageModel
from trl import SFTTrainer

dataset = load_dataset(
    "HelioAI/Helio-Reasoning-50K-RU",
    split="train",
)

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="deepseek-ai/DeepSeek-R1-0528-Qwen3-8B",
    max_seq_length=16384,
    load_in_4bit=True,
)

model = FastLanguageModel.get_peft_model(
    model,
    r=64,
    lora_alpha=128,
    target_modules=[
        "q_proj",
        "k_proj",
        "v_proj",
        "o_proj",
        "gate_proj",
        "up_proj",
        "down_proj",
    ],
    use_rslora=True,
)

trainer = SFTTrainer(
    model=model,
    train_dataset=dataset,
    max_seq_length=16384,
)

trainer.train()
```

This example is reproduced as a starting point, not a guaranteed drop-in training recipe. In particular, verify the installed TRL version's expected trainer arguments and the selected model's supported LoRA target modules.

## Curriculum strategy

The publisher describes a curriculum-learning arrangement:

- **First 25,000 examples:** reportedly selected for high reasoning quality and more complete, structured problem-solving traces.
- **Remaining 25,000 examples:** reportedly add diversity in tasks, methods, and solution styles.

The stated intention is to introduce strong problem-solving patterns earlier in training, then broaden the training distribution.

### Reported quality criteria

The original description lists these selection criteria:

- A complete structured solution cycle.
- Working code without syntax errors, where code is required.
- A correct final answer supported by verification.
- Natural Russian language and professional terminology.
- A minimum length of 8,000 tokens.

These are reported selection criteria; this repository has not audited the original records to establish that every example satisfies them.

## Comparison with typical open reasoning datasets

The following comparison reflects the claims in the supplied dataset description:

| Characteristic | Typical open reasoning datasets | Helio-Reasoning-50K-RU (as described) |
|---|---|---|
| Language | Predominantly English | Native Russian |
| Problem-solving approach | Often text-based reasoning | Agentic, programmatic problem solving |
| Reasoning length | Often 1K–5K tokens | 8K–30K tokens |
| Structure | Often a simple `<think>` section | `[wrong]`, `[think]`, and `<answer>` |
| Verification | Varies | Publisher reports code-based verification |
| Reported source models | Varies | Claude 4.5 Sonnet, 4.5 Opus, and 4.6 Opus |
| Curriculum ordering | Varies | Higher-quality examples reportedly placed first |

## Limitations

The source description identifies several limitations:

- The dataset emphasizes programmatic problem solving and may be less suitable for purely humanities-oriented tasks.
- Its primary language is Russian. Multilingual training may require complementary datasets.
- Synthetic data can reproduce stylistic patterns or biases from its source models.
- Combining it with other datasets may help create a more balanced training distribution.
- Long examples require a model and training configuration that support the selected sequence length.

Additional practical considerations:

- Long-context training can require substantial GPU memory and compute.
- Truncation can remove important context or the final answer.
- Deduplication and contamination checks should be performed before splitting.
- Benchmark improvements must be reproduced using documented evaluation settings and uncontaminated test sets.
- Dataset license statements and source-model provenance should be independently reviewed.

## This repository's implementation

This repository provides tooling to curate and prepare reasoning datasets. It does **not** currently include the original 50,000 examples, independently verified Claude-generated data, or reproduced benchmark results.

### Current capabilities

- JSONL schema validation and conversation formatting.
- Optional Hugging Face dataset ingestion.
- Deterministic content deduplication and train/validation splitting.
- Explainable quality triage.
- Token-length analysis using a selected tokenizer, with a clearly labelled approximate fallback.
- Optional Transformers and PEFT LoRA supervised fine-tuning.
- Evaluation of externally generated predictions.
- Automated tests and continuous integration configuration.

### Quick start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'

claude-oss validate examples/sample.ru.jsonl
claude-oss format examples/sample.ru.jsonl   --output data/processed/formatted.jsonl

pytest
```

### Full data-preparation workflow

```bash
pip install -e '.[ingest,dev]'

# Import a dataset you are authorized to use.
claude-oss ingest-hf web4app/DATASET   --split train   --output data/raw/import.jsonl

# Validate and deduplicate.
claude-oss validate data/raw/import.jsonl
claude-oss deduplicate data/raw/import.jsonl   --output data/processed/unique.jsonl

# Create reproducible splits.
claude-oss split data/processed/unique.jsonl   --output-dir data/processed/splits   --validation-ratio 0.05   --seed 42

# Review quality and sequence lengths.
claude-oss quality data/processed/unique.jsonl   --output data/processed/quality.json

claude-oss analyze data/processed/unique.jsonl   --tokenizer MODEL_ID
```

### Optional training

```bash
pip install -e '.[train,dev]'

claude-oss train data/processed/splits/train.jsonl   --model MODEL_ID   --output-dir artifacts/run-001
```

Choose a model explicitly after reviewing its license, architecture, context length, remote-code requirements, and hardware fit. The training command downloads the selected model only when explicitly invoked.

See [docs/TRAINING.md](docs/TRAINING.md) for training and evaluation details.

## License and attribution

The original dataset description states that the dataset is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

- [CC BY 4.0 license text](https://creativecommons.org/licenses/by/4.0/)
- [Original dataset page](https://huggingface.co/datasets/HelioAI/Helio-Reasoning-50K-RU)

Verify the current dataset card and any source-specific terms before redistributing dataset content. The dataset's license does not automatically determine the license of this repository's code.

## Citation

The supplied source description provides this citation:

```bibtex
@dataset{helio_reasoning_50k_ru_2025,
  title     = {Helio-Reasoning-50K-RU: High-Quality Russian Reasoning Dataset},
  author    = {HelioAI},
  year      = {2025},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/HelioAI/Helio-Reasoning-50K-RU},
  note      = {50,000 synthetic reasoning examples; source-model attribution as stated by the publisher}
}
```

## Related models and resources

The source description lists these related resources:

| Resource | Type | Size | Reported relationship |
|---|---|---:|---|
| [Helio1-Ray-8B-Preview](https://huggingface.co/HelioAI/Helio1-Ray-8B-Preview) | Agentic reasoning and code | 8B | Reported as trained on this dataset |
| [Helio1-Spark-4B-Preview](https://huggingface.co/HelioAI/Helio1-Spark-4B-Preview) | Compact reasoning | 4B | Reported as trained on this dataset |
| [Helio-Z-Image-Turbo-LoRA](https://huggingface.co/HelioAI/Helio-Z-Image-Turbo-LoRA) | Text-to-image | LoRA | Related resource; no dataset-training relationship stated |
| [Helio1-Image-Preview](https://huggingface.co/HelioAI/Helio1-Image-Preview) | Text-to-image | — | Related resource; no dataset-training relationship stated |

---

<div align="center">

**Claude OSS — Dataset curation, reasoning-data preparation, and model training tools**

*Build solutions that can be inspected, tested, and verified.*

</div>

![](https://creativecommons.org/licenses/by/4.0/)
