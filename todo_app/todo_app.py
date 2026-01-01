from tkinter import *
from tkinter import messagebox
import os

TASK_FILE = "tasks.txt"

# ---------------- Load Tasks ----------------
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            for line in file:
                task_list.insert(END, line.strip())

# ---------------- Save Tasks ----------------
def save_tasks():
    with open(TASK_FILE, "w") as file:
        for task in task_list.get(0, END):
            file.write(task + "\n")

# ---------------- Add Task ----------------
def add_task():
    task = task_entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        task_list.insert(END, task)
        task_entry.delete(0, END)
        save_tasks()

# ---------------- Delete Task ----------------
def delete_task():
    try:
        selected = task_list.curselection()[0]
        task_list.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Please select a task!")

# ---------------- Mark Completed ----------------
def mark_completed():
    try:
        selected = task_list.curselection()[0]
        task = task_list.get(selected)
        task_list.delete(selected)
        task_list.insert(END, "✔ " + task)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Please select a task!")

# ---------------- GUI ----------------
root = Tk()
root.title("Simple To-Do List App")
root.geometry("400x450")
root.resizable(False, False)

Label(root, text="To-Do List", font=("Arial", 18, "bold")).pack(pady=10)

task_entry = Entry(root, font=("Arial", 14), width=28)
task_entry.pack(pady=10)

Button(root, text="Add Task", width=15, command=add_task).pack(pady=5)
Button(root, text="Mark Completed", width=15, command=mark_completed).pack(pady=5)
Button(root, text="Delete Task", width=15, command=delete_task).pack(pady=5)

task_list = Listbox(root, font=("Arial", 12), width=40, height=10)
task_list.pack(pady=10)

load_tasks()
root.mainloop()
