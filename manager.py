from typing import Generator
from task import Task
from utils import load_tasks, save_tasks
from decorators import logger


class TodoManager:

    def __init__(self):
        self.tasks = load_tasks()

    @logger
    def add_task(self, description: str, priority: str) -> None:
        task = Task(description, False, priority)
        self.tasks.append(task)
        save_tasks(self.tasks)
        print("Task added successfully.")

    @logger
    def view_tasks(self) -> None:

        if not self.tasks:
            print("No tasks available.")
            return
        print("\nYour Tasks:\n")

        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")

    @logger
    def complete_task(self, task_number: int) -> None:

        if 1 <= task_number <= len(self.tasks):
            self.tasks[task_number - 1].mark_complete()
            save_tasks(self.tasks)
            print("Task marked as complete.")

        else:
            print("Invalid task number.")

    @logger
    def delete_task(self, task_number: int) -> None:

        if 1 <= task_number <= len(self.tasks):
            removed = self.tasks.pop(task_number - 1)
            save_tasks(self.tasks)
            print(f"Deleted: {removed.description}")
        else:
            print("Invalid task number.")

    def pending_tasks(self) -> Generator:

        for task in self.tasks:
            if not task.completed:
                yield task

    @logger
    def show_pending_tasks(self) -> None:

        pending = list(self.pending_tasks())

        if not pending:
            print("No pending tasks.")
            return

        print("\nPending Tasks:\n")

        for task in pending:
            print(task)