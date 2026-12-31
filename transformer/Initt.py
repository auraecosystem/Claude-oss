from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

tokenizer = AutoTokenizer.from_pretrained(
    "deepseek-ai/DeepSeek-R1-0528-Qwen3-8B",
    trust_remote_code=True
)

model = AutoModelForCausalLM.from_pretrained(
    "YOUR_USERNAME/Helio1-Ray-8B",
    dtype=torch.bfloat16,
    device_map="auto",
    trust_remote_code=True,
)

# Агентский подход: модель решает задачу через код
messages = [
    {"role": "user", "content": "Найди все простые числа до 1000, сумма цифр которых тоже простое число"}
]

text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
inputs = tokenizer([text], return_tensors="pt").to(model.device)

with torch.no_grad():
    output = model.generate(
        **inputs,
        max_new_tokens=8192,
        temperature=0.6,
        top_p=0.95,
        do_sample=True,
    )

print(tokenizer.decode(output[0][inputs["input_ids"].shape[-1]:], skip_special_tokens=True))
