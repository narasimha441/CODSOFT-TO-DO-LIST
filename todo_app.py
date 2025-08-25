import tkinter as tk
from tkinter import messagebox, simpledialog
import os

TASKS_FILE = "tasks.txt"

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 To-Do List")
        self.root.geometry("400x450")
        self.root.configure(bg="#f5f5f5")

        self.tasks = []

        self.title = tk.Label(root, text="My To-Do List", font=("Helvetica", 18, "bold"), bg="#f5f5f5")
        self.title.pack(pady=10)

        self.task_entry = tk.Entry(root, width=30, font=("Helvetica", 14))
        self.task_entry.pack(pady=10)

        self.add_button = tk.Button(root, text="Add Task", command=self.add_task, width=15, bg="#4CAF50", fg="white")
        self.add_button.pack(pady=5)

        self.task_listbox = tk.Listbox(root, width=40, height=10, font=("Helvetica", 12))
        self.task_listbox.pack(pady=10)

        self.done_button = tk.Button(root, text="Mark as Done", command=self.mark_done, width=15, bg="#2196F3", fg="white")
        self.done_button.pack(pady=5)

        self.delete_button = tk.Button(root, text="Delete Task", command=self.delete_task, width=15, bg="#f44336", fg="white")
        self.delete_button.pack(pady=5)

        self.save_button = tk.Button(root, text="Save Tasks", command=self.save_tasks, width=15, bg="#FF9800", fg="white")
        self.save_button.pack(pady=5)

        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.tasks.append(task)
            self.update_listbox()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def mark_done(self):
        selected = self.task_listbox.curselection()
        if selected:
            index = selected[0]
            self.tasks[index] = self.tasks[index] + " ✔️"
            self.update_listbox()
        else:
            messagebox.showwarning("Select Task", "Please select a task to mark as done.")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            del self.tasks[selected[0]]
            self.update_listbox()
        else:
            messagebox.showwarning("Select Task", "Please select a task to delete.")

    def update_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)

    def save_tasks(self):
        with open(TASKS_FILE, "w") as f:
            for task in self.tasks:
                f.write(task + "\n")
        messagebox.showinfo("Saved", "Tasks saved successfully!")

    def load_tasks(self):
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, "r") as f:
                self.tasks = [line.strip() for line in f.readlines()]
                self.update_listbox()


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
