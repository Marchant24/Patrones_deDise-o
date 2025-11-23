from typing import List, Protocol
from models import Task

class SortStrategy(Protocol):
    def sort(self, tasks: List[Task]) -> List[Task]:
        ...

class SortByPriority:
    def sort(self, tasks: List[Task]) -> List[Task]:
        return sorted(tasks, key=lambda t: t.priority)

class SortByDueDate:
    def sort(self, tasks: List[Task]) -> List[Task]:
        return sorted(tasks, key=lambda t: (t.due is None, t.due or 0))
