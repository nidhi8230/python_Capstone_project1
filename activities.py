
from database import connect_db
from datetime import date

def add_activity():
    activity = input("Enter activity name: ").strip()

    if activity == "":
        print("Activity name cannot be empty.")
        return

    try:
        hours = float(input("Enter working hours: "))

        if hours <= 0 or hours > 24:
            print("Enter hours between 0 and 24.")
            return

    except ValueError:
        print("Please enter valid hours.")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO activities (activity, hours, date) VALUES (?, ?, ?)",
        (activity, hours, str(date.today()))
    )

    conn.commit()
    conn.close()

    print("Activity saved successfully.")

def view_activities():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM activities")
    records = cursor.fetchall()

    if not records:
        print("No activities found.")

    for row in records:
        print(row)

    conn.close()
