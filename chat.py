from ollama import chat

messages = [
    {
        "role": "system",
        "content": "You are a helpful Python tutor."
    }
]

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    print("\n--- MESSAGE HISTORY ---")

    for message in messages:
        print(message)

    print("-----------------------\n")

    response = chat(
        model="hf.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF",
        messages=messages
    )

    assistant_message = response.message.content

    print("AI:", assistant_message)

    messages.append(
        {
            "role": "assistant",
            "content": assistant_message
        }
    )