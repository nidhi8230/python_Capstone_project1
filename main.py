
from database import create_tables
from tasks import add_task, view_tasks, update_task, delete_task
from activities import add_activity, view_activities
from api_data import get_api_data
from analytics import show_analytics, show_charts
from reports import generate_daily_report, generate_weekly_report
from utilities import export_data, view_csv_data

def main():
    create_tables()

    while True:
        print("\n======================================")
        print(" SMART PRODUCTIVITY & ANALYTICS PLATFORM")
        print("======================================")

        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Add Daily Activity")
        print("6. View Activities")
        print("7. Get API Information")
        print("8. View Productivity Analytics")
        print("9. Generate Charts")
        print("10. Generate Daily Report")
        print("11. Generate Weekly Report")
        print("12. Export Data to CSV")
        print("13. View CSV Data")
        print("14. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            add_activity()

        elif choice == "6":
            view_activities()

        elif choice == "7":
            get_api_data()

        elif choice == "8":
            show_analytics()

        elif choice == "9":
            show_charts()

        elif choice == "10":
            generate_daily_report()

        elif choice == "11":
            generate_weekly_report()

        elif choice == "12":
            export_data()

        elif choice == "13":
            view_csv_data()

        elif choice == "14":
            print("Thank you for using the platform!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()