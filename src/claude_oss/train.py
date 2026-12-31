"""Optional causal-LM supervised fine-tuning using Transformers and PEFT."""
from pathlib import Path
from .format import read_jsonl, render_example

def train_sft(source: str, model_name: str, output_dir: str, max_length: int = 8192,
              epochs: float = 1, learning_rate: float = 2e-5, batch_size: int = 1,
              gradient_accumulation_steps: int = 8, lora: bool = True,
              trust_remote_code: bool = False) -> str:
    try:
        from datasets import Dataset
        from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments, DataCollatorForLanguageModeling
        if lora:
            from peft import LoraConfig, get_peft_model, TaskType
    except ImportError as exc:
        raise RuntimeError("Install with pip install 'claude-oss[train]'") from exc
    rows = []
    for item in read_jsonl(source):
        messages = render_example(item)["messages"]
        rows.append({"text": "\n\n".join(f"{m['role'].upper()}:\n{m['content']}" for m in messages)})
    if not rows:
        raise ValueError("Training dataset is empty")
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=trust_remote_code)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(model_name, trust_remote_code=trust_remote_code)
    if lora:
        model = get_peft_model(model, LoraConfig(task_type=TaskType.CAUSAL_LM, r=16, lora_alpha=32,
                                                  lora_dropout=0.05, target_modules="all-linear"))
    dataset = Dataset.from_list(rows)
    def tokenize(batch):
        result = tokenizer(batch["text"], truncation=True, max_length=max_length)
        result["labels"] = [list(ids) for ids in result["input_ids"]]
        return result
    tokenized = dataset.map(tokenize, batched=True, remove_columns=["text"])
    args = TrainingArguments(output_dir=output_dir, num_train_epochs=epochs, learning_rate=learning_rate,
        per_device_train_batch_size=batch_size, gradient_accumulation_steps=gradient_accumulation_steps,
        gradient_checkpointing=True, logging_steps=10, save_strategy="epoch", report_to="none")
    trainer = Trainer(model=model, args=args, train_dataset=tokenized,
        data_collator=DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False))
    trainer.train()
    trainer.save_model(output_dir)
    tokenizer.save_pretrained(output_dir)
    return str(Path(output_dir))
