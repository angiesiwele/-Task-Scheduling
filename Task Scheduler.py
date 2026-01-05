import heapq
import json
from datetime import datetime

class Task:
    def __init__(self, description, due_date, priority, estimated_time):
        self.description = description
        self.due_date = due_date
        self.priority = priority  # Lower number = higher priority
        self.estimated_time = estimated_time

    def __lt__(self, other):
        return self.priority < other.priority

    def __str__(self):
        return (f"Task: {self.description}\n"
                f"Due Date: {self.due_date}\n"
                f"Priority: {self.priority}\n"
                f"Estimated Time: {self.estimated_time} hrs\n")


class Scheduler:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        heapq.heappush(self.tasks, task)
        print(f"✅ Task '{task.description}' added successfully!")

    def get_next_task(self):
        if self.tasks:
            next_task = heapq.heappop(self.tasks)
            print("\nNext Task to Execute:")
            print(next_task)
        else:
            print("⚠️ No tasks available!")

    def print_tasks(self):
        if not self.tasks:
            print("⚠️ No tasks to display.")
            return
        print("\n📋 Current Task List (by Priority):")
        for task in sorted(self.tasks, key=lambda x: x.priority):
            print(task)

    def save_to_file(self, filename="tasks.json"):
        with open(filename, "w") as f:
            json.dump([task.__dict__ for task in self.tasks], f, indent=4)
        print(f"💾 Tasks saved to {filename}")

    def read_from_file(self, filename="tasks.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.tasks = [Task(**item) for item in data]
            print(f"📂 Tasks loaded from {filename}")
        except FileNotFoundError:
            print("⚠️ No saved task file found.")


def main():
    scheduler = Scheduler()
    while True:
        print("\n=== TASK SCHEDULER MENU ===")
        print("1. Add Task")
        print("2. Get Next Task")
        print("3. View All Tasks")
        print("4. Save Tasks to File")
        print("5. Load Tasks from File")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            desc = input("Enter task description: ")
            due = input("Enter due date (YYYY-MM-DD): ")
            priority = int(input("Enter priority (1 = high, 10 = low): "))
            time_est = float(input("Enter estimated time (hours): "))
            scheduler.add_task(Task(desc, due, priority, time_est))

        elif choice == '2':
            scheduler.get_next_task()

        elif choice == '3':
            scheduler.print_tasks()

        elif choice == '4':
            scheduler.save_to_file()

        elif choice == '5':
            scheduler.read_from_file()

        elif choice == '6':
            print("👋 Exiting Task Scheduler...")
            break

        else:
            print("⚠️ Invalid choice, try again.")


if __name__ == "__main__":
    main()
