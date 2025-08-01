import json
import os

QUESTION_FILE = "questions.json"

def load_questions():
    if os.path.exists(QUESTION_FILE):
        with open(QUESTION_FILE, 'r') as f:
            return json.load(f)
    return []

def save_questions(questions):
    with open(QUESTION_FILE, 'w') as f:
        json.dump(questions, f, indent=2)

def list_questions(questions):
    for idx, q in enumerate(questions):
        print(f"\n[{idx + 1}] {q['question']}")
        for i, opt in enumerate(q['options'], start=1):
            print(f"   {i}. {opt}")
        print(f"   Answer: {q['answer']}")

def add_question(questions):
    question = input("Enter the question: ")
    options = [input(f"Option {i+1}: ") for i in range(4)]
    answer = input("Enter the correct answer: ")

    questions.append({
        "question": question,
        "options": options,
        "answer": answer
    })
    print("Question added!")

def edit_question(questions):
    list_questions(questions)
    index = int(input("\nEnter the question number to edit: ")) - 1
    if 0 <= index < len(questions):
        q = questions[index]
        print(f"Editing: {q['question']}")
        q['question'] = input("New question (leave empty to keep current): ") or q['question']
        for i in range(4):
            new_opt = input(f"Option {i+1} (leave empty to keep '{q['options'][i]}'): ")
            if new_opt:
                q['options'][i] = new_opt
        q['answer'] = input(f"New answer (leave empty to keep '{q['answer']}'): ") or q['answer']
        print("Question updated!")
    else:
        print("Invalid number!")

def delete_question(questions):
    list_questions(questions)
    index = int(input("\nEnter the question number to delete: ")) - 1
    if 0 <= index < len(questions):
        del questions[index]
        print("Question deleted!")
    else:
        print("Invalid number!")

def main():
    while True:
        questions = load_questions()
        print("\n--- Question Manager ---")
        print("1. View all questions")
        print("2. Add a question")
        print("3. Edit a question")
        print("4. Delete a question")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            list_questions(questions)
        elif choice == '2':
            add_question(questions)
            save_questions(questions)
        elif choice == '3':
            edit_question(questions)
            save_questions(questions)
        elif choice == '4':
            delete_question(questions)
            save_questions(questions)
        elif choice == '5':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
