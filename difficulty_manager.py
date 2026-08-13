def update_difficulty(state, score):

    if score >= 8:

        if state.difficulty == "easy":
            state.difficulty = "medium"

        elif state.difficulty == "medium":
            state.difficulty = "hard"

    elif score <= 3:

        if state.difficulty == "hard":
            state.difficulty = "medium"

        elif state.difficulty == "medium":
            state.difficulty = "easy"