from interview_state import InterviewState
from question_generator import generate_question
from evaluator import evaluate_answer
from difficulty_manager import update_difficulty

def run_interview():

    state = InterviewState()

    print("=" * 60)
    print("                 INTERVIEWLM")
    print("=" * 60)

    print("\nTopic:", state.topic)
    print("Difficulty:", state.difficulty)

    while state.question_number < 5:

        # Generate question
        question = generate_question(
            state.topic,
            state.difficulty
        )

        state.question_number += 1
        state.current_question = question

        print(f"\nQuestion {state.question_number}:")
        print(question)

        # Get candidate answer
        answer = input("\nYour answer: ")

        if answer.lower() == "exit":
            break

        # Evaluate answer
        result = evaluate_answer(
            state.current_question,
            answer
        )

        # Update state
        state.questions_answered += 1
        state.score += result["score"]

        if result["classification"] == "correct":
            state.correct_answers += 1

        elif result["classification"] in [
            "incorrect",
            "off_topic"
        ]:
            state.incorrect_answers += 1

        # Show evaluation
        print("\n--- Evaluation ---")

        print("Classification:",
              result["classification"])

        print("Score:",
              result["score"])

        print("Reason:",
              result["reason"])

        print("Feedback:",
              result["feedback"])

        state.display()

    print("\nInterview finished.")

    state.display()


if __name__ == "__main__":
    run_interview()