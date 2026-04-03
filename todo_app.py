import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"

# Pastel Color Palette
COLORS = {
    "bg": "#F8F9FA",         # Soft White
    "sidebar": "#FAD2E1",    # Soft Pink
    "accent": "#BEE1E6",     # Soft Blue
    "button_add": "#CDB4DB", # Soft Purple
    "button_del": "#FFC8DD", # Bubblegum
    "button_done": "#A2D2FF",# Sky Blue
    "text": "#495057"        # Dark Grey for readability
}

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pastel Planner ✨")
        self.root.geometry("450x650")
        self.root.configure(bg=COLORS["bg"])

        self.tasks = []
        self.load_tasks()

        # --- Header ---
        self.header_frame = tk.Frame(root, bg=COLORS["sidebar"], height=80)
        self.header_frame.pack(fill="x")
        
        self.title_label = tk.Label(
            self.header_frame, text="My Daily Tasks",
            font=("Segoe UI", 18, "bold"),
            bg=COLORS["sidebar"], fg=COLORS["text"]
        )
        self.title_label.pack(pady=20)

        # --- Input Section ---
        self.input_frame = tk.Frame(root, bg=COLORS["bg"], pady=15)
        self.input_frame.pack(fill="x", padx=20)

        self.task_entry = tk.Entry(
            self.input_frame, font=("Segoe UI", 12),
            relief="flat", highlightthickness=1, highlightbackground="#dee2e6"
        )
        self.task_entry.pack(side="left", fill="x", expand=True, padx=(0, 10), ipady=5)
        self.task_entry.bind("<Return>", lambda event: self.add_task()) # Add on Enter key

        self.priority_var = tk.StringVar(value="Medium")
        self.priority_menu = tk.OptionMenu(self.input_frame, self.priority_var, "High", "Medium", "Low")
        self.priority_menu.config(bg="white", relief="flat", highlightthickness=0)
        self.priority_menu.pack(side="right")

        # --- Action Buttons ---
        self.btn_frame = tk.Frame(root, bg=COLORS["bg"])
        self.btn_frame.pack(fill="x", padx=20, pady=5)

        self.create_button(self.btn_frame, "Add Task", COLORS["button_add"], self.add_task).grid(row=0, column=0, sticky="nsew", padx=2)
        self.create_button(self.btn_frame, "Done", COLORS["button_done"], self.mark_complete).grid(row=0, column=1, sticky="nsew", padx=2)
        self.create_button(self.btn_frame, "Delete", COLORS["button_del"], self.delete_task).grid(row=0, column=2, sticky="nsew", padx=2)
        
        self.btn_frame.columnconfigure((0, 1, 2), weight=1)

        # --- List Display ---
        self.list_frame = tk.Frame(root, bg=COLORS["bg"])
        self.list_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.scrollbar = tk.Scrollbar(self.list_frame)
        self.scrollbar.pack(side="right", fill="y")

        self.task_listbox = tk.Listbox(
            self.list_frame, font=("Segoe UI", 11),
            relief="flat", borderwidth=0,
            selectbackground=COLORS["accent"],
            selectforeground=COLORS["text"],
            yscrollcommand=self.scrollbar.set
        )
        self.task_listbox.pack(side="left", fill="both", expand=True)
        self.scrollbar.config(command=self.task_listbox.yview)

        # Bottom Clear Button
        self.clear_btn = tk.Button(
            root, text="Clear Finished Tasks", font=("Segoe UI", 9),
            bg=COLORS["bg"], fg="#adb5bd", relief="flat", command=self.clear_completed
        )
        self.clear_btn.pack(pady=10)

        self.update_listbox()

    def create_button(self, parent, text, color, command):
        return tk.Button(
            parent, text=text, bg=color, fg=COLORS["text"],
            font=("Segoe UI", 10, "bold"), relief="flat",
            activebackground=color, cursor="hand2",
            command=command, pady=8
        )

    def add_task(self):
        task = self.task_entry.get().strip()
        priority = self.priority_var.get()
        if task:
            self.tasks.append({"task": task, "priority": priority, "done": False})
            self.save_tasks()
            self.update_listbox()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Empty Task", "Please write something to do!")

    def mark_complete(self):
        try:
            index = self.task_listbox.curselection()[0]
            self.tasks[index]["done"] = True
            self.save_tasks()
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Selection", "Select a task to mark as done.")

    def delete_task(self):
        try:
            index = self.task_listbox.curselection()[0]
            self.tasks.pop(index)
            self.save_tasks()
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Selection", "Select a task to delete.")

    def clear_completed(self):
        # Keeps only tasks that are NOT done
        self.tasks = [t for t in self.tasks if not t["done"]]
        self.save_tasks()
        self.update_listbox()

    def update_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for t in self.tasks:
            status = " ● " if t["done"] else " ○ "
            display = f"{status} [{t['priority']}] {t['task']}"
            self.task_listbox.insert(tk.END, display)
            if t["done"]:
                self.task_listbox.itemconfig(tk.END, fg="#ced4da") # Fade out completed tasks

    def save_tasks(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.tasks, f)

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as f:
                    self.tasks = json.load(f)
            except:
                self.tasks = []

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()