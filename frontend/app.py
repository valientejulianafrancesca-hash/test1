
import tkinter as tk
from tkinter import messagebox

from backend.tasks import add_task, get_tasks


class STSMSApp:

    def __init__(self, root):
        self.root = root
        self.root.title("STSMS - Teacher Dashboard")
        self.root.geometry("650x500")
        self.root.configure(bg="#edf3f8")

        # Header
        tk.Label(
            root,
            text="TEACHER DASHBOARD",
            font=("Arial", 22, "bold"),
            bg="#123456",
            fg="white",
            pady=20
        ).pack(fill="x")

        # Welcome message
        tk.Label(
            root,
            text="Manage Student Activities",
            font=("Arial", 15),
            bg="#edf3f8"
        ).pack(pady=15)

        # Task input
        tk.Label(
            root,
            text="Task Title:",
            font=("Arial", 11, "bold"),
            bg="#edf3f8"
        ).pack()

        self.task_entry = tk.Entry(
            root,
            font=("Arial", 12),
            width=40
        )
        self.task_entry.pack(pady=8)

        # Add task button
        tk.Button(
            root,
            text="Add Task",
            font=("Arial", 11, "bold"),
            bg="#168aad",
            fg="white",
            width=20,
            command=self.add_new_task
        ).pack(pady=10)

        # Activity list
        tk.Label(
            root,
            text="Activity List",
            font=("Arial", 14, "bold"),
            bg="#edf3f8"
        ).pack(pady=10)

        self.task_list = tk.Listbox(
            root,
            font=("Arial", 12),
            width=55,
            height=10
        )
        self.task_list.pack(pady=5)

        self.load_tasks()

    def add_new_task(self):
        title = self.task_entry.get().strip()

        if not title:
            messagebox.showwarning(
                "Warning",
                "Please enter a task title."
            )
            return

        add_task(title)

        self.task_entry.delete(0, tk.END)
        self.load_tasks()

        messagebox.showinfo(
            "Success",
            "Task added successfully!"
        )

    def load_tasks(self):
        self.task_list.delete(0, tk.END)

        tasks = get_tasks()

        for task in tasks:
            display = (
                f"{task['id']}. {task['title']} "
                f"- {task['status']}"
            )
            self.task_list.insert(tk.END, display)
