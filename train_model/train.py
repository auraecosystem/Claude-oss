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
