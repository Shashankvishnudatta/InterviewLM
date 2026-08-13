class InterviewState:

    def __init__(self):
        self.topic = "Python"
        self.difficulty = "easy"
        self.question_number = 0
        self.score = 0
        self.current_question = None
        self.questions_answered = 0
        self.correct_answers = 0
        self.incorrect_answers = 0

    def display(self):
        print("\n" + "=" * 50)
        print("INTERVIEW STATE")
        print("=" * 50)

        print(f"Topic:              {self.topic}")
        print(f"Difficulty:         {self.difficulty}")
        print(f"Question:           {self.question_number}")
        print(f"Score:              {self.score}")
        print(f"Questions answered: {self.questions_answered}")
        print(f"Correct answers:    {self.correct_answers}")
        print(f"Incorrect answers:  {self.incorrect_answers}")

        print("=" * 50)