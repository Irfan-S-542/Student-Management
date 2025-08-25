import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll_no TEXT,
    dept TEXT
)
""")

def add_student(name, roll_no, dept):
    cursor.execute("INSERT INTO students (name, roll_no, dept) VALUES (?, ?, ?)", (name, roll_no, dept))
    conn.commit()
    print("✅ Student added successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

def delete_student(roll_no):
    cursor.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
    conn.commit()
    print("🗑️ Student deleted!")

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        roll_no = input("Enter roll number: ")
        dept = input("Enter department: ")
        add_student(name, roll_no, dept)
    elif choice == "2":
        view_students()
    elif choice == "3":
        roll_no = input("Enter roll number to delete: ")
        delete_student(roll_no)
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("❌ Invalid choice, try again.")