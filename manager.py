from repository import InMemoryRepository
from strategy import SortStrategy, SortByPriority
from models import Task
from typing import Optional

class TaskManager:
    _instance = None

    def __new__(cls, repo: Optional[InMemoryRepository] = None, sorter: Optional[SortStrategy] = None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.repo = repo or InMemoryRepository()
            cls._instance.sorter = sorter or SortByPriority()
        return cls._instance

    def set_repository(self, repo):
        self.repo = repo

    def set_sorter(self, sorter: SortStrategy):
        self.sorter = sorter

    def add_task(self, task: Task):
        self.repo.add(task)

    def list_tasks(self):
        tasks = self.repo.list_all()
        return self.sorter.sort(tasks)

    def mark_done(self, id: int):
        self.repo.mark_done(id)
