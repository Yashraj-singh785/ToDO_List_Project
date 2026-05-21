from dataclasses import dataclass


@dataclass
class Task:
    description: str
    completed: bool = False
    priority: str = "Medium"

    def mark_complete(self) -> None:
        self.completed = True

    def to_dict(self) -> dict:
        return {
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            description=data["description"],
            completed=data["completed"],
            priority=data.get("priority", "Medium")
        )
    
    def __str__(self) -> str:
        status = "Completed" if self.completed else "Pending"
        return f"{self.description} | {status} | Priority: {self.priority}"