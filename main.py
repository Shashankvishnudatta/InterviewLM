from pyexpat.errors import messages

from ollama import chat

response = chat(
    model="hf.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF",
    messages=messages,
    options={
        "temperature": 0.1,
        "top_k": 50,
        "repeat_penalty": 1.05
    },
)

print(response.message.content)