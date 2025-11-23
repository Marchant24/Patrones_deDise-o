from factory import TaskFactory
from manager import TaskManager
from strategy import SortByDueDate

def demo():
    manager = TaskManager()

    t1 = TaskFactory.create("Estudiar patrones", priority=1, due="2025-12-01")
    t2 = TaskFactory.create("Hacer ejercicio", priority=2)
    t3 = TaskFactory.create("Entregar tarea", priority=1, due="2025-11-25")

    manager.add_task(t1)
    manager.add_task(t2)
    manager.add_task(t3)

    print("== Tareas (por prioridad por defecto) ==")
    for t in manager.list_tasks():
        print(t)

    manager.set_sorter(SortByDueDate())
    print("
== Tareas (ordenadas por fecha) ==")
    for t in manager.list_tasks():
        print(t)

    manager.mark_done(2)
    print("
== Después de marcar id=2 como hecho ==")
    for t in manager.list_tasks():
        print(t)

if __name__ == "__main__":
    demo()
