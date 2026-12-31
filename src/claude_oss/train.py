"""Optional causal-LM supervised fine-tuning using Transformers and PEFT."""
from pathlib import Path
from .format import read_jsonl, render_example

def train_sft(source: str, model_name: str, output_dir: str, max_length: int = 8192,
              epochs: float = 1, learning_rate: float = 2e-5, batch_size: int = 1,
              gradient_accumulation_steps: int = 8, lora: bool = True,
              trust_remote_code: bool = False) -> str:
    if max_length < 2 or epochs <= 0 or learning_rate <= 0 or batch_size < 1 or gradient_accumulation_steps < 1:
        raise ValueError("Training limits must be positive and max_length must be at least 2")
    try:
        from datasets import Dataset
        from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments
        if lora:
            from peft import LoraConfig, get_peft_model, TaskType
    except ImportError as exc:
        raise RuntimeError("Install with pip install 'claude-oss[train]'") from exc
    examples = list(read_jsonl(source))
    if not examples:
        raise ValueError("Training dataset is empty")
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=trust_remote_code)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    if tokenizer.pad_token_id is None:
        raise ValueError("Selected tokenizer must define a pad token or EOS token")
    model = AutoModelForCausalLM.from_pretrained(model_name, trust_remote_code=trust_remote_code)
    if lora:
        model = get_peft_model(model, LoraConfig(task_type=TaskType.CAUSAL_LM, r=16,
            lora_alpha=32, lora_dropout=0.05, target_modules="all-linear"))
    rows = []
    for example in examples:
        messages = render_example(example)["messages"]
        prompt = tokenizer("USER:\n" + messages[0]["content"] + "\n\nASSISTANT:\n",
                           add_special_tokens=True, truncation=True, max_length=max_length - 1)
        answer = tokenizer(messages[1]["content"] + (tokenizer.eos_token or ""),
                           add_special_tokens=False, truncation=True,
                           max_length=max(1, max_length - len(prompt["input_ids"])))
        input_ids = prompt["input_ids"] + answer["input_ids"]
        labels = [-100] * len(prompt["input_ids"]) + answer["input_ids"]
        rows.append({"input_ids": input_ids, "attention_mask": [1] * len(input_ids), "labels": labels})
    dataset = Dataset.from_list(rows)
    class CausalCollator:
        def __init__(self, pad_id): self.pad_id = pad_id
        def __call__(self, features):
            import torch
            width = max(len(row["input_ids"]) for row in features)
            ids, masks, labels = [], [], []
            for row in features:
                pad = width - len(row["input_ids"])
                ids.append(row["input_ids"] + [self.pad_id] * pad)
                masks.append(row["attention_mask"] + [0] * pad)
                labels.append(row["labels"] + [-100] * pad)
            return {"input_ids": torch.tensor(ids), "attention_mask": torch.tensor(masks),
                    "labels": torch.tensor(labels)}
    args = TrainingArguments(output_dir=output_dir, num_train_epochs=epochs, learning_rate=learning_rate,
        per_device_train_batch_size=batch_size, gradient_accumulation_steps=gradient_accumulation_steps,
        gradient_checkpointing=True, logging_steps=10, save_strategy="epoch", report_to="none")
    trainer = Trainer(model=model, args=args, train_dataset=dataset,
        data_collator=CausalCollator(tokenizer.pad_token_id))
    trainer.train()
    trainer.save_model(output_dir)
    tokenizer.save_pretrained(output_dir)
    return str(Path(output_dir))
