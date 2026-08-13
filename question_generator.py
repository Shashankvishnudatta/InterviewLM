from ollama import chat


MODEL = "hf.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF"


def generate_question(topic, difficulty):

    prompt = f"""
Generate ONE technical interview question.

Topic: {topic}
Difficulty: {difficulty}

Rules:
- Ask exactly one question.
- Do not provide the answer.
- Do not provide hints.
- Do not ask multiple questions.
- Stay strictly within the requested topic.

Return only the question.
"""

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.2
        }
    )

    return response.message.content.strip()