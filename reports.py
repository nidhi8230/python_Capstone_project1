
import pandas as pd
from database import connect_db
from datetime import date, timedelta
import os

def generate_daily_report():
    conn = connect_db()

    tasks = pd.read_sql_query("SELECT * FROM tasks", conn)
    activities = pd.read_sql_query("SELECT * FROM activities", conn)

    conn.close()

    today = str(date.today())

    today_tasks = tasks[tasks["date"] == today]
    today_activities = activities[activities["date"] == today]

    completed = len(today_tasks[today_tasks["status"] == "Completed"])
    pending = len(today_tasks[today_tasks["status"] == "Pending"])
    hours = today_activities["hours"].sum()

    os.makedirs("reports", exist_ok=True)

    with open("reports/daily_report.txt", "w") as file:
        file.write("DAILY PRODUCTIVITY REPORT\n")
        file.write("Date: " + today + "\n")
        file.write("Total Tasks: " + str(len(today_tasks)) + "\n")
        file.write("Completed Tasks: " + str(completed) + "\n")
        file.write("Pending Tasks: " + str(pending) + "\n")
        file.write("Working Hours: " + str(hours) + "\n")

    print("Daily report generated successfully.")

def generate_weekly_report():
    conn = connect_db()

    tasks = pd.read_sql_query("SELECT * FROM tasks", conn)
    activities = pd.read_sql_query("SELECT * FROM activities", conn)

    conn.close()

    today = date.today()
    start_date = str(today - timedelta(days=6))
    end_date = str(today)

    weekly_tasks = tasks[
        (tasks["date"] >= start_date) &
        (tasks["date"] <= end_date)
    ]

    weekly_activities = activities[
        (activities["date"] >= start_date) &
        (activities["date"] <= end_date)
    ]

    completed = len(weekly_tasks[weekly_tasks["status"] == "Completed"])
    pending = len(weekly_tasks[weekly_tasks["status"] == "Pending"])
    hours = weekly_activities["hours"].sum()

    os.makedirs("reports", exist_ok=True)

    with open("reports/weekly_report.txt", "w") as file:
        file.write("WEEKLY PRODUCTIVITY REPORT\n")
        file.write("From: " + start_date + "\n")
        file.write("To: " + end_date + "\n")
        file.write("Total Tasks: " + str(len(weekly_tasks)) + "\n")
        file.write("Completed Tasks: " + str(completed) + "\n")
        file.write("Pending Tasks: " + str(pending) + "\n")
        file.write("Total Working Hours: " + str(hours) + "\n")

    print("Weekly report generated successfully.")
