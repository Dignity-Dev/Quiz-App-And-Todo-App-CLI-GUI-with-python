import tkinter as tk
from tkinter import messagebox
import os

FILE_NAME = "tasks.txt"

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do APP")

        self.tasks = []

        self.frame = tk.Frame(root)
        self.frame.pack(pady=10)

        self.task_entry = tk.Entry(self.frame, width=30)
        self.task_entry.grid(row=0, column=0, padx=5)

        self.add_btn = tk.Button(self.frame, text="Add Task", width=10, command=self.add_task)
        self.add_btn.grid(row=0, column=1)

        self.listbox = tk.Listbox(root, width=45, selectmode=tk.SINGLE)
        self.listbox.pack(pady=10)

        self.complete_btn = tk.Button(root, text="Mark as Completed", command=self.mark_completed)
        self.complete_btn.pack(pady=2)

        self.remove_btn = tk.Button(root, text="Remove Task", command=self.remove_task)
        self.remove_btn.pack(pady=2)

        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.tasks.append({'title': task, 'done': False})
            self.update_listbox()
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def mark_completed(self):
        selected = self.listbox.curselection()
        if selected:
            index = selected[0]
            self.tasks[index]['done'] = True
            self.update_listbox()
            self.save_tasks()
        else:
            messagebox.showinfo("Select Task", "Select a task to mark as completed.")

    def remove_task(self):
        selected = self.listbox.curselection()
        if selected:
            index = selected[0]
            del self.tasks[index]
            self.update_listbox()
            self.save_tasks()
        else:
            messagebox.showinfo("Select Task", "Select a task to remove.")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            status = "✔️" if task['done'] else "❌"
            self.listbox.insert(tk.END, f"{task['title']} [{status}]")

    def save_tasks(self):
        with open(FILE_NAME, "w") as f:
            for task in self.tasks:
                f.write(f"{task['title']}|{int(task['done'])}\n")

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                for line in f:
                    title, done = line.strip().split("|")
                    self.tasks.append({'title': title, 'done': bool(int(done))})
            self.update_listbox()

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
