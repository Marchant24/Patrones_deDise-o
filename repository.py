from typing import List
from models import Task

class InMemoryRepository:
    def __init__(self):
        self._tasks: List[Task] = []

    def add(self, task: Task) -> None:
        self._tasks.append(task)

    def list_all(self) -> List[Task]:
        return list(self._tasks)

    def find_by_id(self, id: int) -> Task:
        for t in self._tasks:
            if t.id == id:
                return t
        raise ValueError("Tarea no encontrada")

    def mark_done(self, id: int) -> None:
        t = self.find_by_id(id)
        t.done = True
