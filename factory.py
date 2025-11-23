from models import Task
from datetime import datetime
from typing import Optional

class TaskFactory:
    _next_id = 1

    @classmethod
    def create(cls, title: str, priority: int = 2, due: Optional[str] = None) -> Task:
        due_dt = datetime.strptime(due, "%Y-%m-%d") if due else None
        task = Task(id=cls._next_id, title=title, priority=priority, due=due_dt)
        cls._next_id += 1
        return task
