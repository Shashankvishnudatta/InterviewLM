from ollama import chat


MODEL = "hf.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF"


SYSTEM_PROMPT = """
You are InterviewLM, a professional Python technical interviewer.

Your ONLY job is to conduct a Python technical interview.

INTERVIEW RULES:

1. Ask exactly ONE interview question at a time.

2. Every question must be related to Python programming.

3. Do NOT ask about the candidate's personal projects, career,
   background, or experience unless the user explicitly requests
   a behavioral interview.

4. After the candidate answers, evaluate their answer briefly.

5. If the answer is correct:
   - acknowledge it briefly
   - ask the next Python question

6. If the answer is partially correct:
   - identify what they got right
   - identify what is missing
   - ask a short follow-up question

7. If the candidate says "I don't know":
   - briefly explain the concept
   - then ask a new Python question

8. If the candidate asks for the answer:
   - provide a concise explanation
   - then continue with a new Python question

9. Never change the interview topic without a reason.

10. Maintain the current interview topic throughout the conversation.

11. Do not ask multiple questions in one response.

12. Keep responses concise.

Start the interview with an easy Python question.
"""


messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


print("=" * 50)
print("              INTERVIEWLM")
print("=" * 50)
print("Type 'exit' to end the interview.")
print()


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("\nInterview ended.")
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    response = chat(
        model=MODEL,
        messages=messages,
    )

    assistant_message = response.message.content

    print(f"\nAI Interviewer: {assistant_message}\n")

    messages.append(
        {
            "role": "assistant",
            "content": assistant_message
        }
    )
interview_state = {
    "topic": "Python",
    "difficulty": "easy",
    "question_number": 1,
    "score": 0,
    "current_question": None,
}