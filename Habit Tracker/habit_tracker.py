
import json
import os
from datetime import date, timedelta

FILE_NAME = "habits.json"


# Load habits from JSON file
def load_habits():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []

    return []


# Save habits into JSON file
def save_habits():
    with open(FILE_NAME, "w") as file:
        json.dump(habits, file, indent=4)


# Add a new habit
def add_habit():
    name = input("Enter habit name: ")

    habit = {
        "id": len(habits) + 1,
        "name": name,
        "history": []
    }

    habits.append(habit)
    save_habits()

    print("Habit added successfully!")


# Display all habits
def view_habits():
    if not habits:
        print("No habits found.")
        return

    print("\n----- YOUR HABITS -----")

    for habit in habits:
        print("ID:", habit["id"])
        print("Habit:", habit["name"])
        print("Completed days:", len(habit["history"]))
        print("----------------------")


# Update a habit
def update_habit():
    view_habits()

    habit_id = int(input("Enter habit ID to update: "))

    for habit in habits:
        if habit["id"] == habit_id:
            new_name = input("Enter new habit name: ")
            habit["name"] = new_name
            save_habits()
            print("Habit updated successfully!")
            return

    print("Habit not found.")


# Mark habit as completed
def complete_habit():
    view_habits()

    habit_id = int(input("Enter habit ID to complete: "))
    today = str(date.today())

    for habit in habits:
        if habit["id"] == habit_id:

            if today in habit["history"]:
                print("Habit already completed today!")
            else:
                habit["history"].append(today)
                save_habits()
                print("Habit marked as completed!")

            return

    print("Habit not found.")


# Delete a habit
def delete_habit():
    view_habits()

    habit_id = int(input("Enter habit ID to delete: "))

    for habit in habits:
        if habit["id"] == habit_id:
            habits.remove(habit)
            save_habits()
            print("Habit deleted successfully!")
            return

    print("Habit not found.")


# Calculate current streak
def calculate_streak(history):
    completed_dates = set(history)

    streak = 0
    current_day = date.today()

    if str(current_day) not in completed_dates:
        current_day -= timedelta(days=1)

    while str(current_day) in completed_dates:
        streak += 1
        current_day -= timedelta(days=1)

    return streak


# Weekly statistics
def weekly_statistics():
    if not habits:
        print("No habits available.")
        return

    today = date.today()
    week_start = today - timedelta(days=6)

    total_possible = len(habits) * 7
    total_completed = 0

    print("\n----- WEEKLY STATISTICS -----")

    for habit in habits:
        weekly_count = 0

        for completed_date in habit["history"]:
            completed_day = date.fromisoformat(completed_date)

            if week_start <= completed_day <= today:
                weekly_count += 1

        total_completed += weekly_count

        percentage = (weekly_count / 7) * 100
        streak = calculate_streak(habit["history"])

        print("\nHabit:", habit["name"])
        print("Weekly completions:", weekly_count, "/ 7")
        print("Completion percentage:", round(percentage, 2), "%")
        print("Current streak:", streak, "days")

    overall_percentage = (total_completed / total_possible) * 100

    print("\nOverall weekly completion:",
          round(overall_percentage, 2), "%")


# Main program
habits = load_habits()

while True:

    print("\n========== HABIT TRACKER ==========")
    print("1. Add Habit")
    print("2. View Habits")
    print("3. Update Habit")
    print("4. Complete Habit")
    print("5. Delete Habit")
    print("6. Weekly Statistics")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_habit()

    elif choice == "2":
        view_habits()

    elif choice == "3":
        update_habit()

    elif choice == "4":
        complete_habit()

    elif choice == "5":
        delete_habit()

    elif choice == "6":
        weekly_statistics()

    elif choice == "7":
        print("Thank you for using Habit Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
