import json
from typing import List
from task import Task

FILE_NAME = "todo_list.json"


def load_tasks() -> List[Task]:
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return [Task.from_dict(task) for task in data]

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("JSON file corrupted. Starting fresh.")
        return []


def save_tasks(tasks: List[Task]) -> None:
    try:
        with open(FILE_NAME, "w") as file:
            json.dump([task.to_dict() for task in tasks], file, indent=4)
    except IOError:
        print("Failed to save tasks.")