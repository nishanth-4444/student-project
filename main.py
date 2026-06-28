from tkinter import *
from tkinter import messagebox
import json
import os

student = []
FILE_NAME = "students.json"

# ---------------- LOAD DATA ----------------
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            student.extend(data)
            show_students()

# ---------------- SAVE DATA ----------------
def save_students():
    with open(FILE_NAME, "w") as f:
        json.dump(student, f)

# ---------------- ADD STUDENT ----------------
def add_student():
    name = entry.get().strip()

    if name == "":
        result.set("Enter a valid name")
        return

    if name in student:
        result.set("Student already exists")
        return

    student.append(name)
    save_students()
    show_students()
    entry.delete(0, END)
    result.set("Student added successfully")

# ---------------- REMOVE STUDENT ----------------
def remove_student():
    name = entry.get().strip()

    if name in student:
        student.remove(name)
        save_students()
        show_students()
        entry.delete(0, END)
        result.set("Student removed successfully")
    else:
        result.set("Student not found")

# ---------------- UPDATE STUDENT (NEW 🔥) ----------------
def update_student():
    selected = listbox.curselection()

    if not selected:
        result.set("Select a student to update")
        return

    index = selected[0]
    new_name = entry.get().strip()

    if new_name == "":
        result.set("Enter a valid name")
        return

    student[index] = new_name
    save_students()
    show_students()
    entry.delete(0, END)
    result.set("Student updated successfully")

# ---------------- SEARCH STUDENT ----------------
def search_student():
    name = entry.get().strip()

    listbox.selection_clear(0, END)

    if name in student:
        index = student.index(name)
        listbox.selection_set(index)
        listbox.activate(index)
        listbox.see(index)
        result.set("Student found")
    else:
        result.set("Student not found")

# ---------------- SHOW ALL ----------------
def show_students():
    listbox.delete(0, END)
    for s in student:
        listbox.insert(END, s)

# ---------------- EXIT ----------------
def exit_app():
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.destroy()

# ---------------- SELECT FROM LIST ----------------
def select_student(event):
    if listbox.curselection():
        index = listbox.curselection()[0]
        entry.delete(0, END)
        entry.insert(0, listbox.get(index))

# ---------------- UI ----------------
root = Tk()
root.title("Student Management System")
root.geometry("550x650")
root.configure(bg="#f2f2f2")

# Title
Label(root, text="STUDENT MANAGEMENT SYSTEM",
      font=("Arial", 16, "bold"),
      bg="#f2f2f2",
      fg="#333").pack(pady=10)

# Entry Frame
frame1 = Frame(root, bg="#f2f2f2")
frame1.pack()

entry = Entry(frame1, font=("Arial", 14), width=30)
entry.pack(pady=10)

# Button Frame
frame2 = Frame(root, bg="#f2f2f2")
frame2.pack()

Button(frame2, text="Add", command=add_student, bg="green", fg="white", width=12).grid(row=0, column=0, padx=5, pady=5)
Button(frame2, text="Remove", command=remove_student, bg="red", fg="white", width=12).grid(row=0, column=1, padx=5, pady=5)
Button(frame2, text="Update", command=update_student, bg="orange", fg="white", width=12).grid(row=0, column=2, padx=5, pady=5)

Button(frame2, text="Search", command=search_student, bg="blue", fg="white", width=12).grid(row=1, column=0, padx=5, pady=5)
Button(frame2, text="Show All", command=show_students, bg="purple", fg="white", width=12).grid(row=1, column=1, padx=5, pady=5)
Button(frame2, text="Exit", command=exit_app, bg="black", fg="white", width=12).grid(row=1, column=2, padx=5, pady=5)

# List Frame with Scrollbar
frame3 = Frame(root)
frame3.pack(pady=10)

scrollbar = Scrollbar(frame3)
scrollbar.pack(side=RIGHT, fill=Y)

listbox = Listbox(frame3, font=("Arial", 12), width=35, height=12, yscrollcommand=scrollbar.set)
listbox.pack()

scrollbar.config(command=listbox.yview)

listbox.bind("<<ListboxSelect>>", select_student)

# Result Label
result = StringVar()
Label(root, textvariable=result, fg="blue", bg="#f2f2f2", font=("Arial", 12)).pack(pady=10)

# Load data
load_students()

root.mainloop()