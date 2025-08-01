import json
import os
import tkinter as tk
from tkinter import messagebox

QUESTION_FILE = "questions.json"
SCORE_FILE = "quiz_scores.json"

def load_questions():
    with open(QUESTION_FILE, "r") as f:
        return json.load(f)

questions = load_questions()

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Game")
        self.username = ""
        self.score = 0
        self.current_q = 0

        self.name_frame = tk.Frame(root)
        self.name_label = tk.Label(self.name_frame, text="Enter your name:")
        self.name_entry = tk.Entry(self.name_frame)
        self.start_btn = tk.Button(self.name_frame, text="Start Quiz", command=self.start_quiz)

        self.name_label.pack()
        self.name_entry.pack()
        self.start_btn.pack()
        self.name_frame.pack(pady=20)

    def start_quiz(self):
        name = self.name_entry.get().strip()
        if name == "":
            messagebox.showwarning("Input Error", "Please enter your name.")
            return
        self.username = name
        self.name_frame.pack_forget()
        self.load_question()

    def load_question(self):
        if self.current_q >= len(questions):
            self.end_quiz()
            return

        self.q_frame = tk.Frame(self.root)
        q_data = questions[self.current_q]

        self.q_label = tk.Label(self.q_frame, text=q_data["question"], wraplength=400)
        self.q_label.pack()

        self.opt_vars = []
        for option in q_data["options"]:
            var = tk.StringVar(value=option)
            btn = tk.Radiobutton(self.q_frame, text=option, variable=var, value=option,
                                 indicatoron=False, width=20, command=lambda v=var: self.check_answer(v.get()))
            btn.pack(pady=2)
            self.opt_vars.append(var)

        self.q_frame.pack(pady=20)

    def check_answer(self, selected):
        q_data = questions[self.current_q]
        if selected == q_data["answer"]:
            self.score += 1
        self.q_frame.pack_forget()
        self.current_q += 1
        self.load_question()

    def end_quiz(self):
        self.save_score()
        messagebox.showinfo("Quiz Complete", f"{self.username}, your score: {self.score}/{len(questions)}")
        self.root.destroy()

    def save_score(self):
        scores = {}
        if os.path.exists(SCORE_FILE):
            with open(SCORE_FILE, "r") as f:
                scores = json.load(f)
        scores[self.username] = self.score
        with open(SCORE_FILE, "w") as f:
            json.dump(scores, f)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
