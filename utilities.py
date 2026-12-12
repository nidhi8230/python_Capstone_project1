
import pandas as pd
from database import connect_db
import os

def export_data():
    conn = connect_db()

    tasks = pd.read_sql_query("SELECT * FROM tasks", conn)
    activities = pd.read_sql_query("SELECT * FROM activities", conn)

    conn.close()

    os.makedirs("data", exist_ok=True)

    tasks.to_csv("data/tasks.csv", index=False)
    activities.to_csv("data/activities.csv", index=False)

    print("Data exported successfully.")
    print("Files saved in data folder.")

def view_csv_data():
    try:
        tasks = pd.read_csv("data/tasks.csv")
        activities = pd.read_csv("data/activities.csv")

        print("\n===== TASK CSV DATA =====")
        print(tasks)

        print("\n===== ACTIVITY CSV DATA =====")
        print(activities)

    except FileNotFoundError:
        print("CSV files not found. Export data first.")

    except pd.errors.EmptyDataError:
        print("CSV file is empty.")

    except pd.errors.ParserError:
        print("CSV file format is incorrect.")
