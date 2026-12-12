
from database import connect_db
from datetime import date

def add_task():
    title = input("Enter task name: ").strip()

    if title == "":
        print("Task name cannot be empty.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, date, status) VALUES (?, ?, ?)",
        (title, str(date.today()), "Pending")
    )

    conn.commit()
    conn.close()

    print("Task added successfully.")

def view_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    records = cursor.fetchall()

    if not records:
        print("No tasks found.")

    for row in records:
        print(row)

    conn.close()

def update_task():
    view_tasks()

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        ("Completed", task_id)
    )

    if cursor.rowcount == 0:
        print("Task not found.")
    else:
        print("Task updated successfully.")

    conn.commit()
    conn.close()

def delete_task():
    view_tasks()

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    if cursor.rowcount == 0:
        print("Task not found.")
    else:
        print("Task deleted successfully.")

    conn.commit()
    conn.close()
