from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    priority: int  # 1 = alta, 2 = media, 3 = baja
    due: Optional[datetime] = None
    done: bool = False

    def __str__(self):
        due_str = self.due.strftime("%Y-%m-%d") if self.due else "sin fecha"
        status = "✓" if self.done else "✗"
        return f"[{self.id}] {self.title} | prioridad:{self.priority} | venc:{due_str} | hecho:{status}"
