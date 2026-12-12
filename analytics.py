import pandas as pd
import matplotlib.pyplot as plt
from database import connect_db

def show_analytics():
    conn = connect_db()

    tasks = pd.read_sql_query("SELECT * FROM tasks", conn)
    activities = pd.read_sql_query("SELECT * FROM activities", conn)

    conn.close()

    print("\n===== PRODUCTIVITY ANALYSIS =====")

    total_tasks = len(tasks)

    if total_tasks > 0:
        completed = len(tasks[tasks["status"] == "Completed"])
        pending = len(tasks[tasks["status"] == "Pending"])

        print("Total Tasks:", total_tasks)
        print("Completed Tasks:", completed)
        print("Pending Tasks:", pending)
        print("Completion Percentage:", round(completed / total_tasks * 100, 2), "%")
    else:
        print("No task data available.")

    if len(activities) > 0:
        print("Total Working Hours:", activities["hours"].sum())
        print("Average Working Hours:", activities["hours"].mean())
    else:
        print("No activity data available.")

def show_charts():
    import os
    os.makedirs("reports", exist_ok=True)
    conn = connect_db()

    tasks = pd.read_sql_query("SELECT * FROM tasks", conn)
    activities = pd.read_sql_query("SELECT * FROM activities", conn)

    conn.close()

    if len(tasks) == 0 and len(activities) == 0:
        print("No data available for charts.")
        return

    if len(tasks) > 0:
        counts = tasks["status"].value_counts()

        counts.plot(kind="bar", title="Task Status")
        plt.xlabel("Status")
        plt.ylabel("Number of Tasks")
        plt.tight_layout()
        plt.savefig("reports/task_chart.png")
        plt.show()
        plt.close()

    if len(activities) > 0:
        activities.groupby("date")["hours"].sum().plot(
            kind="bar",
            title="Daily Working Hours"
        )

        plt.xlabel("Date")
        plt.ylabel("Working Hours")
        plt.tight_layout()
        plt.savefig("reports/activity_chart.png")
        plt.show()
        plt.close()

    print("Charts generated successfully.")
