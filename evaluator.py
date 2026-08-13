from ollama import chat
import json


MODEL = "hf.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF"


SYSTEM_PROMPT = """
You are a strict technical interview evaluator.

Your job is to evaluate ONLY whether the candidate actually
answered the given interview question.

Classification rules:

- "correct":
  The candidate directly answers the question and the answer
  is substantially correct.

- "mostly_correct":
  The candidate directly addresses the question but the answer
  is incomplete or missing important details.

- "incorrect":
  The candidate attempts to answer the question but the answer
  contains significant factual errors.

- "off_topic":
  The candidate discusses a different subject and does not
  actually answer the question.

Scoring rules:

0-2 = incorrect or off-topic
3-6 = mostly_correct
7-10 = correct

IMPORTANT:

The classification MUST agree with the score.

"correct" MUST be true ONLY when classification is "correct".

For "mostly_correct", "incorrect", and "off_topic",
"correct" MUST be false.

Do not mark an answer correct simply because something
in the answer is factually true.

The candidate must actually answer the question.
"""


SCHEMA = {
    "type": "object",
    "properties": {
        "correct": {
            "type": "boolean"
        },
        "score": {
            "type": "integer",
            "minimum": 0,
            "maximum": 10
        },
        "classification": {
            "type": "string",
            "enum": [
                "correct",
                "mostly_correct",
                "incorrect",
                "off_topic"
            ]
        },
        "reason": {
            "type": "string"
        },
        "feedback": {
            "type": "string"
        }
    },
    "required": [
        "correct",
        "score",
        "classification",
        "reason",
        "feedback"
    ]
}


def evaluate_answer(question, answer):

    prompt = f"""
Question:
{question}

Candidate answer:
{answer}

Evaluate the candidate's answer.
"""

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        format=SCHEMA,
        options={
            "temperature": 0.1
        }
    )

    result = json.loads(response.message.content)

    return result