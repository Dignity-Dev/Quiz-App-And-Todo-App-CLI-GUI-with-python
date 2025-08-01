import json
import os

QUESTION_FILE = "questions.json"
SCORE_FILE = "quiz_scores.json"

def load_questions():
    with open(QUESTION_FILE, "r") as f:
        return json.load(f)

def load_scores():
    if os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_scores(scores):
    with open(SCORE_FILE, 'w') as f:
        json.dump(scores, f)

def quiz():
    username = input("Enter your name: ")
    questions = load_questions()
    score = 0

    print("\nWelcome to the Quiz Game!\n")
    for idx, q in enumerate(questions, start=1):
        print(f"Q{idx}: {q['question']}")
        for i, opt in enumerate(q['options'], start=1):
            print(f"   {i}. {opt}")
        try:
            choice = int(input("Your answer (1-4): "))
            if q['options'][choice - 1] == q['answer']:
                print("Correct!\n")
                score += 1
            else:
                print(f"Wrong! Correct answer was {q['answer']}\n")
        except:
            print("Invalid input, skipping question.\n")

    print(f"Your final score: {score}/{len(questions)}")

    scores = load_scores()
    scores[username] = score
    save_scores(scores)
    print("Your score has been saved!")

if __name__ == "__main__":
    quiz()
