
import pandas as pd
import os

FILE_NAME = "tasks.csv"

def load_tasks():
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME)
    return pd.DataFrame(columns=["description", "priority"])

tasks = load_tasks()

def save_tasks():
    tasks.to_csv(FILE_NAME, index=False)

def add_task(description, priority):
    global tasks
    tasks.loc[len(tasks)] = [description, priority]
    save_tasks()

def remove_task(description):
    global tasks
    tasks = tasks[tasks["description"] != description]
    save_tasks()

def list_tasks():
    if tasks.empty:
        print("No tasks available.")
    else:
        print(tasks.sort_values(by="priority"))

def recommend_task():
    if tasks.empty:
        print("No tasks available.")
        return

    keywords = {
        "High": ["urgent", "exam", "project", "report", "deadline", "bill"],
        "Medium": ["meeting", "presentation", "assignment"],
    }

    best_task = None
    best_score = -1

    for _, row in tasks.iterrows():
        score = 0
        text = str(row["description"]).lower()

        for level, words in keywords.items():
            for word in words:
                if word in text:
                    score += 3 if level == "High" else 2

        if row["priority"] == "High":
            score += 5
        elif row["priority"] == "Medium":
            score += 3
        else:
            score += 1

        if score > best_score:
            best_score = score
            best_task = row

    print(f"Recommended Task: {best_task['description']} | Priority: {best_task['priority']}")

while True:
    print("\\nTask Management App")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. List Tasks")
    print("4. Recommend Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_task(
            input("Task description: "),
            input("Priority (Low/Medium/High): ").capitalize()
        )
        print("Task added.")
    elif choice == "2":
        remove_task(input("Task description to remove: "))
        print("Task removed.")
    elif choice == "3":
        list_tasks()
    elif choice == "4":
        recommend_task()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
