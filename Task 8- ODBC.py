import pyodbc

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=DESKTOP-O2OBT5K\\SQLEXPRESS;'
    'Trusted_Connection=yes;'
)
cursor=conn.cursor()
print("Connected to SQL Server Successfully!")

cursor.execute("""
IF OBJECT_ID('students', 'U') IS NULL
BEGIN
    CREATE TABLE students(
        id INT IDENTITY (1,1) PRIMARY KEY,
        name NVARCHAR(50),
        age INT,
        grade NVARCHAR(10)
    );
END
""")

conn.commit()
print("Table 'students' checked/created successfully!")


cursor.execute("INSERT INTO students (name, age, grade) VALUES ('Alice', 20, 'A')")
cursor.execute("INSERT INTO students (name, age, grade) VALUES ('Bob', 22, 'B')")


conn.commit()
print("Student records inserted successfully!")


import tkinter as tk
from tkinter import messagebox

students = []

def add_student():
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()

    if name == "" or age == "" or grade == "":
        messagebox.showerror("Error", "All fields are required")
        return

    students.append({"name": name, "age": age, "grade": grade})
    messagebox.showinfo("Success", "Student added successfully")
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)


def view_students():
    if not students:
        messagebox.showinfo("Students", "No students available")
        return

    data = ""
    for s in students:
        data += f"Name: {s['name']}, Age: {s['age']}, Grade: {s['grade']}\n"

    messagebox.showinfo("Students List", data)


def update_student():
    name = name_entry.get()

    for s in students:
        if s["name"] == name:
            s["age"] = age_entry.get()
            s["grade"] = grade_entry.get()
            messagebox.showinfo("Success", "Student updated successfully")
            return

    messagebox.showerror("Error", "Student not found")


def delete_student():
    name = name_entry.get()

    for s in students:
        if s["name"] == name:
            students.remove(s)
            messagebox.showinfo("Success", "Student deleted successfully")
            return

    messagebox.showerror("Error", "Student not found")



root = tk.Tk()
root.title("Student Management System")
root.geometry("400x400")


tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Age").pack()
age_entry = tk.Entry(root)
age_entry.pack()

tk.Label(root, text="Grade").pack()
grade_entry = tk.Entry(root)
grade_entry.pack()


tk.Button(root, text="Add Student", command=add_student).pack(pady=5)
tk.Button(root, text="View Students", command=view_students).pack(pady=5)
tk.Button(root, text="Update Student", command=update_student).pack(pady=5)
tk.Button(root, text="Delete Student", command=delete_student).pack(pady=5)

root.mainloop()